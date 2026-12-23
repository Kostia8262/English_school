# -*- coding: utf-8 -*-
"""Блок «Корисні статті» на посадковій — свої три статті під тему сторінки.

Навіщо. До 30.11.2026 блок брався з головної як є, і всі посадкові показували
ті самі три статті (онлайн, НМТ, мотивація). Нові статті блогу мали вхідні
посилання тільки з блогу, а сам блог зв'язаний із сайтом одним пунктом меню.
Замір 30.11 (URL Inspection по карті сайту): чотири статті, виложені після
27.10, Google не знав зовсім, ще три — «знайдено / проскановано, не в індексі».
Тут посадкова отримує статті своєї теми, і передусім ті, що ще поза індексом.

Розмітка карток — та сама, що на головній (`home_blocks.ARTICLES`): міняються
лише адреса, іконка, рубрика, назва, анонс і дата. Тексти беруться з
`tools/blog/listing.json`, тож у картці те саме, що в листингу блогу.

Сторінка, якої немає в `TOPICS`, показує блок головної без змін.
"""
from __future__ import unicode_literals

import io
import json
import os
import re
from html import escape

from icons_map import icon_name

_HERE = os.path.dirname(os.path.abspath(__file__))
_LISTING = os.path.join(_HERE, "..", "blog", "listing.json")

ABROAD_A = ["dytyna-povertaietsia-z-kordonu-shcho-z-rivnem-anhliyskoyi",
            "try-movy-vodnochas-dytyna-za-kordonom",
            "yak-vpysaty-anhliysku-v-rozklad-za-kordonom"]
ABROAD_B = ["yak-vpysaty-anhliysku-v-rozklad-za-kordonom",
            "anhliyska-u-shkoli-za-kordonom",
            "dytyna-povertaietsia-z-kordonu-shcho-z-rivnem-anhliyskoyi"]
CHOICE = ["oznaky-shcho-shkola-anhliyskoyi-ne-pratsiuie",
          "repetytor-chy-onlain-shkola-anhliiskoi-riznytsia",
          "yak-obraty-onlayn-shkolu-anhliyskoyi"]

TOPICS = {
    "anhliyska-dlya-ditey-za-kordonom": ABROAD_A,
    "anhliyska-dlya-ditey-u-polshchi": ABROAD_A,
    "anhliyska-dlya-ditey-u-nimechchyni": ABROAD_A,
    "anhliyska-dlya-ditey-u-chekhiyi": ABROAD_B,
    "anhliyska-dlya-ditey-v-italiyi": ABROAD_B,
    "anhliyska-dlya-ditey-v-ispaniyi": ABROAD_B,
    "kursy-anhliyskoyi-dlya-ditey": CHOICE,
    "pro-shkolu": CHOICE,
    "vidhuky": CHOICE,
    "repetytor-z-anhliyskoyi": ["anhliyska-dlya-dytyny-z-sduh",
                                "repetytor-chy-onlain-shkola-anhliiskoi-riznytsia",
                                "hrupovi-chy-indyvidualni-zanyattya"],
    "test": ["rivni-anhliyskoyi-u-dytyny",
             "pohani-otsinky-z-anhliyskoyi",
             "z-yakoho-viku-pochynaty-anhliyskoyu"],
    "probnyi-urok": ["yak-vyhliadaie-urok-anhliyskoyi-u-zoom",
                     "oznaky-shcho-shkola-anhliyskoyi-ne-pratsiuie",
                     "repetytor-chy-onlain-shkola-anhliiskoi-riznytsia"],
    "tsiny": ["hrupovi-chy-indyvidualni-zanyattya",
              "oznaky-shcho-shkola-anhliyskoyi-ne-pratsiuie",
              "yak-obraty-onlayn-shkolu-anhliyskoyi"],
    "anhliyska-onlayn-dlya-ditey": ["yak-vyhliadaie-urok-anhliyskoyi-u-zoom",
                                    "onlayn-chy-ochni-zanyattya-anhliyskoyu",
                                    "yak-navchyty-dytynu-anhliyskoyi-onlayn"],
    "rozmovna-anhliyska-dlya-ditey": ["rozmovna-praktyka-anhliyskoyi-dlya-ditey-onlayn",
                                      "dytyna-boyitsya-hovoryty-anhliyskoyu",
                                      "horoshi-otsinky-z-anhliyskoyi-dytyna-ne-hovoryt"],
    "anhliyska-6-8-rokiv": ["anhliyska-6-8-rokiv-pershyi-rik-navchannia",
                            "anhliyskyi-alfavit-litery-i-vymova",
                            "yak-navchyty-dytynu-chytaty-anhliyskoyu"],
    "anhliyska-9-12-rokiv": ["horoshi-otsinky-z-anhliyskoyi-dytyna-ne-hovoryt",
                             "pohani-otsinky-z-anhliyskoyi",
                             "cambridge-starters-movers-flyers-pidhotovka"],
    "anhliyska-13-18-rokiv": ["anhliyska-dlya-pidlitka-13-18-rokiv-shcho-zminyuietsya",
                              "pohani-otsinky-z-anhliyskoyi",
                              "chasy-v-anhliyskiy-tablytsia-usikh-12"],
    "anhliyska-z-nulya-dlya-ditey": ["anhliyskyi-alfavit-litery-i-vymova",
                                     "artykli-a-an-the-koly-yakyi",
                                     "z-yakoho-viku-pochynaty-anhliyskoyu"],
    "pidhotovka-do-nmt": ["pidhotovka-do-nmt-anhliyskoyi-2025",
                          "cambridge-chy-nmt-yakyi-ispyt-potriben-dytyni",
                          "rivni-anhliyskoyi-u-dytyny"],
    "cambridge": ["cambridge-starters-movers-flyers-pidhotovka",
                  "cambridge-yle-ket-pet-navischo-dytyni",
                  "rivni-anhliyskoyi-u-dytyny"],
    "dnipro": ["onlayn-chy-ochni-zanyattya-anhliyskoyu",
               "hrupovi-chy-indyvidualni-zanyattya",
               "yak-obraty-onlayn-shkolu-anhliyskoyi"],
}

_MON_UK = ["січ", "лют", "бер", "кві", "тра", "чер", "лип", "сер", "вер", "жов", "лис", "гру"]
_MON_RU = ["янв", "фев", "мар", "апр", "мая", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"]


def _listing():
    with io.open(_LISTING, encoding="utf-8") as f:
        return {a["slug"]: a for a in json.load(f)}


def _date(iso, months):
    y, m, d = iso.split("-")
    return "%d %s %s" % (int(d), months[int(m) - 1], y)


def _swap(tag_re, card, uk, ru):
    """Текст і data-ru першого елемента, що збігся з tag_re."""
    def repl(m):
        return '%sdata-ru="%s">%s</%s>' % (m.group(1), escape(ru), escape(uk, quote=False), m.group(3))
    new, n = re.subn(tag_re, repl, card, count=1)
    if n != 1:
        raise SystemExit("page_articles: у картці не знайдено %s" % tag_re)
    return new


_CARD = re.compile(r'<a [^>]*href="blog/([^"]+)"[^>]*>.*?</a>', re.S)


# Емодзі статті, для якого іконку не намальовано (🦊 у двох статтях), — іконка рубрики.
_CAT_EMOJI = {"methods": "📚", "choice": "🔍", "reference": "📖", "exams": "📝",
              "format": "💻", "age": "🎂", "motivation": "🚀"}


def _icon(a):
    try:
        return icon_name(a["emoji"])
    except KeyError:
        return icon_name(_CAT_EMOJI[a.get("catKey", "methods")])


def _card(card, a):
    card = re.sub(r'href="blog/[^"]+"', 'href="blog/%s"' % a["slug"], card, count=1)
    card = re.sub(r'src="/icons/[^"]+\.webp"', 'src="/icons/%s.webp"' % _icon(a), card, count=1)
    card = _swap(r'(<span class="bg-fox-50[^"]*" )(data-ru="[^"]*">)[^<]*</(span)>',
                 card, a["category"], a["categoryRu"])
    card = _swap(r'(<h3 [^>]*?)(data-ru="[^"]*">)[^<]*</(h3)>', card, a["title"], a["titleRu"])
    card = _swap(r'(<p class="hidden[^"]*" )(data-ru="[^"]*">)[^<]*</(p)>',
                 card, a["excerpt"], a["excerptRu"])
    card = _swap(r'(<span class="text-xs text-gray-400" )(data-ru="[^"]*">)[^<]*</(span)>',
                 card, _date(a["published"], _MON_UK), _date(a["published"], _MON_RU))
    return card


def articles_for(slug, block):
    """Блок `block` (з головної) з картками під сторінку `slug`."""
    chosen = TOPICS.get(slug)
    if not chosen:
        return block
    lst = _listing()
    missing = [s for s in chosen if s not in lst]
    if missing:
        raise SystemExit("page_articles: статей немає в listing.json: %s" % ", ".join(missing))
    arts = [lst[s] for s in chosen]
    cards = _CARD.findall(block)
    if len(cards) % len(arts):
        raise SystemExit("page_articles: у блоці %d карток, очікувалось кратне %d"
                         % (len(cards), len(arts)))
    i = [0]

    def repl(m):
        a = arts[i[0] % len(arts)]
        i[0] += 1
        return _card(m.group(0), a)
    return _CARD.sub(repl, block)
