#!/bin/bash
# Викатка рекламного лендінга lp.fluent-fox.site на VPS мережі.
#
# Навіщо окремий скрипт. Лендінг живе не на Hostinger (там CDN 22.10.2026
# увімкнув «Checking your browser»), а на VPS: pm2 `ff-landing`,
# /var/www/ff-landing, порт 3030. deploy.yml його не чіпає. До 20.11.2026
# файли туди носили руками, і копія відстала від репозиторію на місяць:
# стара знижка «15% на другу дитину», старий підвал, без блоку «Дякуємо!» і
# без css/fonts.css, на який посилаються юридичні сторінки.
#
# Що робить:
#   1. збирає лендінг (python3 tools/adlanding/build.py) і зупиняється, якщо
#      після збірки lp/probnyi-urok/index.html відрізняється від закоміченого —
#      викочувати треба те, що лежить у git;
#   2. бере index.html лендінга + юридичні сторінки (LEGAL нижче) і ВСІ
#      локальні файли, на які вони посилаються (src/href="/..."), без ?v=;
#   3. rsync у public/ (без --delete: .well-known для certbot живе там же),
#      server.js поруч, `node --check`, перезапуск pm2 ff-landing;
#   4. перевіряє, що GET /api/lead.php відповідає canary:true.
#
# Працює і на macOS, і у Windows (Git Bash): там немає ні python3, ні rsync,
# тож скрипт бере python, а файли передає через tar поверх ssh. У Windows git
# може розгорнути тексти з CRLF, тому на сервер ідуть байти з git, а не з диска.
#
# Запуск з кореня репозиторію:  bash tools/adlanding/deploy-vps.sh
set -eu

HOST=root@62.72.21.71
DIR=/var/www/ff-landing
cd "$(git rev-parse --show-toplevel)"

# У Windows python3 або нема, або це заглушка Microsoft Store — тому не
# command -v, а пробний запуск. PYTHONUTF8: консоль там не в UTF-8.
export PYTHONUTF8=1
PY=
for c in python3 python; do
  if "$c" -c 'import sys; sys.exit(sys.version_info[0] != 3)' >/dev/null 2>&1; then PY=$c; break; fi
done
[ -n "$PY" ] || { echo "не знайдено Python 3" >&2; exit 1; }

"$PY" tools/adlanding/build.py >/dev/null
if ! git diff --quiet -- lp/probnyi-urok/index.html; then
  echo "lp/probnyi-urok/index.html після збірки відрізняється від git — спершу закомітьте збірку" >&2
  exit 1
fi

STAGE=$(mktemp -d)
trap 'rm -rf "$STAGE"' EXIT
mkdir -p "$STAGE/public"
put() { git cat-file blob "HEAD:$1" > "$STAGE/$2"; }   # файл із git → у стейдж
put lp/probnyi-urok/index.html public/index.html
# Юридичні сторінки посилаються одна на одну відносно (href="returns.html"),
# тож тут мають бути всі п'ять: до 29.12.2026 returns.html у списку не було, і
# «Правила повернення коштів» з оферти й умов на лендінгу давали Not found.
LEGAL="offer.html privacy.html terms.html cookies.html returns.html"
PAGES="lp/probnyi-urok/index.html $LEGAL"
for p in $LEGAL; do put "$p" "public/$p"; done

# Локальні посилання сторінок: /css/…, /js/…, /icons/…, /fonts/…, /logo.svg.
# Шрифти тягне ще й css (url(/fonts/…)), тож дивимось і в css-файли.
refs=$(grep -ohE '(src|href)="/[^"/][^"]*"' $PAGES | sed -E 's/^(src|href)="\///; s/[?#].*//; s/"$//' | sort -u)
css=$(echo "$refs" | grep -E '\.css$' || true)
refs="$refs
$(for c in $css; do [ -f "$c" ] && grep -ohE 'url\(/?[^)]+\)' "$c" | sed -E 's/^url\(\/?//; s/\)$//; s/["'\'']//g; s/[?#].*//'; done)
favicon.ico"
for f in $(echo "$refs" | sort -u); do
  [ -f "$f" ] || continue                     # сторінки сайту (/tsiny…) — не файли лендінга
  mkdir -p "$STAGE/public/$(dirname "$f")"
  put "$f" "public/$f"
done
put tools/adlanding/server/server.js server.js
put tools/adlanding/server/meta-capi.js meta-capi.js
put tools/adlanding/server/setup-vhost.sh setup-vhost.sh

echo "файли лендінга:"; (cd "$STAGE" && find . -type f | sort | sed 's/^/  /')

# .env лендінга (META_CAPI_TOKEN тощо) живе в $DIR/.env і сюди не потрапляє.
if command -v rsync >/dev/null 2>&1; then
  # Без --chmod: rsync у macOS (openrsync) його не знає. Права ставимо на сервері.
  rsync -rlz "$STAGE/public/" "$HOST:$DIR/public/"
  rsync -rlz "$STAGE/server.js" "$STAGE/meta-capi.js" "$STAGE/setup-vhost.sh" "$HOST:$DIR/"
else
  # Те саме без rsync: tar лише додає й замінює файли, зайвого не видаляє.
  (
    set -o pipefail
    tar -C "$STAGE/public" -czf - . | ssh $HOST "tar -C $DIR/public -xzf - --no-same-owner --no-overwrite-dir"
    tar -C "$STAGE" -czf - server.js meta-capi.js setup-vhost.sh | ssh $HOST "tar -C $DIR -xzf - --no-same-owner"
  )
fi
ssh $HOST "find $DIR/public -type d -exec chmod 755 {} + ; find $DIR/public -type f -exec chmod 644 {} + ; chmod 644 $DIR/server.js $DIR/meta-capi.js; node --check $DIR/server.js && node --check $DIR/meta-capi.js && pm2 restart ff-landing --update-env >/dev/null && sleep 1 && curl -s http://127.0.0.1:3030/api/lead.php"
echo
probe=$(curl -s https://lp.fluent-fox.site/api/lead.php)
echo "проба: $probe"
echo "$probe" | grep -q '"canary":true' || { echo "лендінг не відповідає canary:true — сторож його не перевірить" >&2; exit 1; }
