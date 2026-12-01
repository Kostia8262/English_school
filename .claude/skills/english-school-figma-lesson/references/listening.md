# Аудіювання: рецепт голосу і код клону секції

Зібрано з двох наборів для 12 років: 26.11.2026 (сесія 1d01a4de, записи 1–3, секція `428:357`) і
01.12.2026 (сесія 2b97f62f, записи 4–6, секція `441:2`). Стан і ID наборів — у пам'яті
`course_12_14_lessons_figma.md`; тут лише порядок, який не змінюється.

## 1. Голос (Magnific → ElevenLabs)

| Параметр | Значення | Чому |
|---|---|---|
| `voiceId` | **294** (Alexander Davis, чоловічий) | власник 26.11: «мужским не очень быстрым голосом» |
| `model` | **`eleven_turbo_v2_5`** | `eleven_v3` ігнорує `speed`: 26.11 перша проба вийшла ~165 сл/хв, власник — «правильной скорости» |
| `speed` / `stability` | **0.8 / 0.6** | ~125–130 сл/хв, рівна подача |
| паузи | `(pause 1.5s)` між реченнями, `(pause 1s)` у переліках | Magnific сам перетворює на `<break time="1.500s" />`; **будь-яка інша дужка в turbo читається вголос** — `[calm]`, `(laughs)` не писати |

- Три записи запускати разом (`audio_tts` ×3), потім один `creations_wait` на всі id.
- Ціна: 114–170 кредитів на запис 60–95 с.
- Перевірка темпу: `afinfo <файл>.mp3 | grep "estimated duration"` → слова / хвилини. Ціль 120–135 сл/хв.
  `whisper` і `ffmpeg` на Mac нема — не шукати.
- Числа, дати, телефони, спелінг вписувати так, як їх треба почути: «the twenty-first of March»,
  «a quarter past three», телефон — з драматичного діапазону Ofcom (`0161 496 0xxx`), прізвище для спелінгу
  повторити й продиктувати по літерах.

## 2. Файли

- mp3 качати `curl -s -o` з посилання результату на **робочий стіл**, назва `N · <Назва запису>.mp3`.
  26.11 власник попросив класти саме на робочий стіл («Рабочий стол мне их положи») — у звіті назвати повний шлях.
- Посилання Magnific протухають і відкриваються тільки під акаунтом власника — у Figma на них не покладатися.
- **Тексти скриптів беруться з аркуша А5 секції у Figma**, не з робочого столу: 01.12 папки 26.11 на Mac
  уже не було (власник переносить файли).
- Видалення генерацій у Magnific (просьба власника 01.12): спершу локальна копія mp3 кожної генерації, потім
  `creations_trash` поіменно за id цих записів. Акаунт Magnific спільний з іншими проєктами — чуже не чіпати
  (те саме правило — C-155, BANNERS-PLAYBOOK §4 Spinaconda).

## 3. Аркуші у Figma

Набір = секція з 5 аркушів A4 794×1123 у стилі ⑦ уроку 1 (кремовий `#FFFDF9`, смуга 10 px, Inter, текст темний):
А1 True/False, А2 Gap fill (формат A2 Key Part 2), А3 A/B/C + відкриті питання, А4 «Для педагога · як проводити
і ключі», А5 «Для педагога · скрипти записів». До кожного запису — розминка «Before you listen» і усне завдання.

- **Секція лежить на сторінці `16:314` окремо, не в авто-верстці `50:2`**: вставка в неї зсуває картинки і
  векторні помітки власника, що лежать абсолютно.
- Місце — **праворуч від ряду картинок власника на тему набору** (01.12: Second Conditional → x=20560, y=20870).
  Ряд знайти read-only скриптом: `page.children.filter(n => n.y > <низ рамки> && n.type === 'RECTANGLE')`.
- Новий набір — **клон останньої секції** одним викликом (код нижче). Спершу read-only дамп текстів **по одному-два
  аркуші за виклик** рядками `id|текст` — 01.12 дамп усіх п'яти аркушів одним викликом дав 86 КБ і впав
  «Return value exceeds the 48000-byte limit … Canvas edits from this run were not committed».
- Після — скріни 5 аркушів (`screenshot({scale:0.9})`, один виклик) і `over` має бути порожнім.

```js
// Клон секції аудіювання + заміна текстів за старими id (01.12: 105 текстів за один виклик, ~11 тис. символів)
const page = await figma.getNodeByIdAsync('16:314');
await figma.setCurrentPageAsync(page);
const src = await figma.getNodeByIdAsync('441:2');            // остання секція аудіювання
const sec = src.clone(); page.appendChild(sec);
sec.x = 0; sec.y = 0;                                          // праворуч від ряду картинок теми
sec.name = '12 років · Аудіювання N · <тема> · 3 записи (Magnific) + ключі';
const map = {};                                                // старий id → вузол клону (паралельний обхід)
const walk = (a, b) => { map[a.id] = b; if ('children' in a) a.children.forEach((c, i) => walk(c, b.children[i])); };
walk(src, sec);
const fonts = new Set();
for (const t of sec.findAllWithCriteria({types: ['TEXT']}))
  for (const s of t.getStyledTextSegments(['fontName'])) fonts.add(JSON.stringify(s.fontName));
for (const f of fonts) await figma.loadFontAsync(JSON.parse(f));
const T = { /* 'старий id': 'новий текст', … — з дампу аркушів src */ };
const missing = []; let n = 0;
for (const [k, v] of Object.entries(T)) { const node = map[k]; if (!node || node.type !== 'TEXT') { missing.push(k); continue; } node.characters = v; n++; }
const names = ['А1 · Аудіювання … · True/False · A4', 'А2 · … · Gap fill · A4', 'А3 · … · A/B/C + питання · A4',
               'А4 · Для педагога · як проводити і ключі · A4', 'А5 · Для педагога · скрипти записів · A4'];
sec.children.forEach((c, i) => { if (names[i]) c.name = names[i]; });
const over = [];                                               // текст нижче краю аркуша
for (const sheet of sec.children) for (const t of sheet.findAllWithCriteria({types: ['TEXT']})) {
  const bb = t.absoluteBoundingBox, sb = sheet.absoluteBoundingBox;
  if (bb.y + bb.height > sb.y + sb.height - 20) over.push(`${sheet.name.slice(0, 3)} ${t.characters.slice(0, 30)}`);
}
return {secId: sec.id, sheets: sec.children.map(c => c.id), n, missing, over};
```

Аркуш вийшов вищим за A4 (26.11 А3 +23 px) — ужати `itemSpacing`/падінги, не кегль тексту завдань.
