# -*- coding: utf-8 -*-
"""/test — тест рівня англійської для дитини, три вікові набори питань.

Навіщо. Сайт обіцяв «вступний тест» (FAQ /kursy-anhliyskoyi-dlya-ditey), а
адреса /test віддавала 404. План на жовтень (docs/plan-2026-10.md, розділ 6)
називав тест рівня найсильнішим активом конкурентів за часом на сторінці.

Як влаштовано. Уся розмітка тесту — питання, варіанти, описи результатів —
складається тут і лежить у HTML, як і решта сторінки: українська текстом,
російська в data-ru, тож .ru.html збирає звичайний ru_pages без жодного
перекладу в браузері. js/test.js лише показує по одному питанню, рахує
правильні відповіді (позначені `data-ok`) і вибирає вже готовий опис рівня.

Результат іде в заявку полем `format`: js/lead.js шле його, якщо у формі є
поле з таким іменем, а api/lead.php кладе в нотатки CRM рядком
«формат: …». Інших полів, які доходять до нотаток, приймач не має, і
контракт ми не чіпаємо. Обмеження приймача — 40 символів, рядок
«Тест 13–18: B1 (15/20)» укладається з запасом.

Тест — орієнтир, а не оцінка: він не чує, як дитина говорить і розуміє на
слух. Це сказано на сторінці прямо, і рівень остаточно визначає викладач на
пробному уроці.
"""
from __future__ import unicode_literals

import random

from content import PAGES


def _esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def _ru(uk, ru):
    """Кінець відкривального тега з data-ru і текст — як attr_ru у build.py."""
    if ru and ru != uk:
        return ' data-ru="%s">%s' % (_esc(ru), _esc(uk))
    return ">" + _esc(uk)


# ── Питання ─────────────────────────────────────────────────────────────────
# Запис: (картинка, підказка uk, підказка ru, питання, [правильна, хибні...]).
# Правильну відповідь пишемо першою, на сторінці порядок перемішується
# (з фіксованим зерном, щоб складання було відтворюваним).
# Питання — від простого до складного; межі рівнів — у LEVELS.

ASK_PIC = ("Що на картинці?", "Что на картинке?")
ASK_PICK = ("Оберіть правильний варіант", "Выберите правильный вариант")
ASK_ANSWER = ("Оберіть відповідь", "Выберите ответ")
ASK_READ = ("Прочитайте й дайте відповідь", "Прочитайте и ответьте")

SETS = [
    {
        "key": "6-8",
        "range": ("6–8 років", "6–8 лет"),
        "emoji": "\U0001F423",
        "note": ("15 питань · з картинками", "15 вопросов · с картинками"),
        "course": "/anhliyska-6-8-rokiv",
        "course_t": ("Програма для 6–8 років", "Программа для 6–8 лет"),
        "levels": [("A0", 0), ("Pre-A1", 6), ("A1", 11)],
        "questions": [
            ("\U0001F431", ASK_PIC, None, ["cat", "dog", "fish"]),
            ("\U0001F34E", ASK_PIC, None, ["apple", "banana", "egg"]),
            ("\U0001F534", ("Який це колір?", "Какой это цвет?"), None,
             ["red", "blue", "green"]),
            ("\U0001F41F\U0001F41F\U0001F41F", ("Скільки рибок?", "Сколько рыбок?"), None,
             ["three", "two", "five"]),
            ("\u2600\uFE0F", ASK_PIC, None, ["sun", "moon", "star"]),
            ("\U0001F44B", ("Як привітатися англійською?", "Как поздороваться по-английски?"),
             None, ["Hello!", "Goodbye!", "Thank you!"]),
            ("\U0001F3E0", ASK_PIC, None, ["house", "car", "tree"]),
            ("\U0001F418", ASK_PICK, "The elephant is ___.", ["big", "small", "short"]),
            ("", ASK_PICK, "I ___ seven.", ["am", "is", "are"]),
            ("", ASK_ANSWER, "What's your name?",
             ["My name is Anna.", "I'm fine.", "Yes, it is."]),
            ("", ASK_ANSWER, "How old are you?",
             ["I'm eight.", "I'm happy.", "It's red."]),
            ("\U0001F440", ASK_PICK, "I have got two ___.", ["eyes", "eye", "an eye"]),
            ("\U0001F986", ASK_ANSWER, "Can a duck swim?",
             ["Yes, it can.", "No, it isn't.", "Yes, I am."]),
            ("", ASK_PICK, "She ___ a little sister.", ["has got", "have got", "am"]),
            ("\U0001F415", ASK_READ, "Tom has got a dog. The dog is brown. "
             "What colour is the dog?", ["brown", "black", "white"]),
        ],
    },
    {
        "key": "9-12",
        "range": ("9–12 років", "9–12 лет"),
        "emoji": "\U0001F680",
        "note": ("18 питань · слова й граматика", "18 вопросов · слова и грамматика"),
        "course": "/anhliyska-9-12-rokiv",
        "course_t": ("Програма для 9–12 років", "Программа для 9–12 лет"),
        "levels": [("A0", 0), ("A1", 5), ("A2", 10), ("B1", 15)],
        "questions": [
            ("", ASK_PICK, "I ___ a student.", ["am", "is", "are"]),
            ("", ASK_PICK, "They ___ from Ukraine.", ["are", "is", "am"]),
            ("\U0001F34C", ASK_PICK, "I like ___.", ["bananas", "banana's", "a bananas"]),
            ("", ASK_PICK, "There ___ two cats in the garden.", ["are", "is", "be"]),
            ("\U0001F552", ASK_ANSWER, "What time is it?",
             ["It's three o'clock.", "It's three hours.", "It's at three."]),
            ("", ASK_PICK, "My sister ___ TV every evening.", ["watches", "watch", "watching"]),
            ("", ASK_PICK, "___ you like pizza?", ["Do", "Does", "Are"]),
            ("", ASK_PICK, "He can't ___.", ["swim", "swims", "swimming"]),
            ("", ASK_PICK, "Yesterday we ___ to the park.", ["went", "go", "goed"]),
            ("", ASK_PICK, "This book is ___ than that one.",
             ["more interesting", "interestinger", "most interesting"]),
            ("", ASK_PICK, "Look! The children ___ football.",
             ["are playing", "play", "plays"]),
            ("", ASK_ANSWER, "Did you see the film? — Yes, I ___.", ["did", "saw", "do"]),
            ("", ASK_PICK, "How ___ apples do you need?", ["many", "much", "lot"]),
            ("", ASK_PICK, "I have never ___ to London.", ["been", "went", "go"]),
            ("", ASK_PICK, "If it rains tomorrow, we ___ at home.",
             ["will stay", "stayed", "staying"]),
            ("", ASK_READ, "Max usually walks to school, but today it is raining, so his "
             "mum is driving him. How does Max get to school today?",
             ["by car", "on foot", "by bus"]),
            ("", ASK_PICK, "She has lived here ___ 2020.", ["since", "for", "from"]),
            ("", ASK_PICK, "The homework ___ by Friday.",
             ["must be done", "must do", "must doing"]),
        ],
    },
    {
        "key": "13-18",
        "range": ("13–18 років", "13–18 лет"),
        "emoji": "\U0001F3AF",
        "note": ("20 питань · граматика й читання", "20 вопросов · грамматика и чтение"),
        "course": "/anhliyska-13-18-rokiv",
        "course_t": ("Програма для 13–18 років", "Программа для 13–18 лет"),
        "levels": [("A0", 0), ("A1", 4), ("A2", 9), ("B1", 14), ("B2", 18)],
        "questions": [
            ("", ASK_PICK, "Where ___ your parents work?", ["do", "does", "are"]),
            ("", ASK_PICK, "I ___ to the cinema last weekend.",
             ["went", "have gone", "go"]),
            ("", ASK_PICK, "She is ___ person I know.",
             ["the kindest", "kinder", "the more kind"]),
            ("", ASK_PICK, "We ___ dinner when the phone rang.",
             ["were having", "have had", "are having"]),
            ("", ASK_PICK, "You ___ wear a uniform at our school — it's the rule.",
             ["have to", "might", "needn't"]),
            ("", ASK_PICK, "I have known her ___ five years.", ["for", "since", "during"]),
            ("", ASK_PICK, "If I ___ more free time, I would learn Japanese.",
             ["had", "have", "will have"]),
            ("", ASK_PICK, "This bridge ___ in 1890.",
             ["was built", "built", "has built"]),
            ("", ASK_PICK, "He asked me where I ___.", ["lived", "did live", "do live"]),
            ("", ASK_PICK, "I'm looking forward ___ you.",
             ["to seeing", "to see", "see"]),
            ("", ASK_PICK, "By the time we arrived, the film ___.",
             ["had already started", "already starts", "has already started"]),
            ("", ASK_PICK, "She is used to ___ up early.", ["getting", "get", "got"]),
            ("", ASK_PICK, "I can't ___ this noise any longer.",
             ["stand", "support", "hold"]),
            ("", ASK_PICK, "If she had studied harder, she ___ the exam.",
             ["would have passed", "would pass", "will pass"]),
            ("", ASK_PICK, "I wish I ___ so rude to him yesterday.",
             ["hadn't been", "wasn't", "won't be"]),
            ("", ASK_READ, "Although the museum is free, visitors are asked to book a "
             "time slot online, as numbers are limited. What should visitors do?",
             ["book a time in advance", "buy a ticket at the door",
              "come in a large group"]),
            ("", ASK_PICK, "It's high time we ___ a decision.", ["made", "make", "will make"]),
            ("", ASK_PICK, "The match was ___ because of the storm.",
             ["called off", "called up", "called back"]),
            ("", ASK_PICK, "Hardly ___ the house when it started to rain.",
             ["had we left", "we had left", "we left"]),
            ("", ASK_PICK, "Not only ___ the exam, but she also got the top score.",
             ["did she pass", "she passed", "she did pass"]),
        ],
    },
]

# Описи рівнів: (рівень, що вже вміє, з чого почнемо) обома мовами.
DESC = {
    "6-8": {
        "A0": (
            "Англійська ще попереду — для 6–8 років це звичайний старт.",
            "Английский ещё впереди — для 6–8 лет это обычный старт.",
            "Почнемо з нуля: привітання, кольори, числа, тварини — через гру, пісні й "
            "картки. Спершу дитина вчиться розуміти на слух і відповідати, читання "
            "приходить слідом.",
            "Начнём с нуля: приветствия, цвета, числа, животные — через игру, песни и "
            "карточки. Сначала ребёнок учится понимать на слух и отвечать, чтение "
            "приходит следом."),
        "Pre-A1": (
            "Дитина впізнає знайомі слова й розуміє найпростіші фрази.",
            "Ребёнок узнаёт знакомые слова и понимает простейшие фразы.",
            "Наступний крок — говорити самій: відповідати на «What's your name?» і «How "
            "old are you?», складати короткі речення про себе. Група — та, де вже не "
            "починають з алфавіту.",
            "Следующий шаг — говорить самому: отвечать на «What's your name?» и «How old "
            "are you?», составлять короткие предложения о себе. Группа — та, где уже не "
            "начинают с алфавита."),
        "A1": (
            "Дитина розуміє короткі речення й відповідає на прості запитання — для 6–8 "
            "років це впевнений результат.",
            "Ребёнок понимает короткие предложения и отвечает на простые вопросы — для "
            "6–8 лет это уверенный результат.",
            "Далі — довші відповіді, читання коротких історій і перші діалоги в парах. "
            "Група — з дітьми такого ж рівня, щоб не повторювати вже знайоме.",
            "Дальше — более длинные ответы, чтение коротких историй и первые диалоги в "
            "парах. Группа — с детьми такого же уровня, чтобы не повторять уже "
            "знакомое."),
    },
    "9-12": {
        "A0": (
            "Англійська поки на самому початку — це не страшно.",
            "Английский пока в самом начале — это не страшно.",
            "У 9–12 років з нуля рухаються швидше, ніж у шість: почнемо з базових слів і "
            "фраз, щоб дитина якнайшвидше могла розповісти про себе й зрозуміти прості "
            "запитання.",
            "В 9–12 лет с нуля продвигаются быстрее, чем в шесть: начнём с базовых слов и "
            "фраз, чтобы ребёнок как можно скорее мог рассказать о себе и понять простые "
            "вопросы."),
        "A1": (
            "Базу закладено: дитина знає теперішній час і найуживаніші слова.",
            "База заложена: ребёнок знает настоящее время и самые употребительные "
            "слова.",
            "Наступний крок — минулий час, запитання й заперечення, щоб відповідати не "
            "одним словом, а цілим реченням.",
            "Следующий шаг — прошедшее время, вопросы и отрицания, чтобы отвечать не "
            "одним словом, а целым предложением."),
        "A2": (
            "Дитина впевнено будує речення в теперішньому й минулому часі та розуміє "
            "короткі тексти.",
            "Ребёнок уверенно строит предложения в настоящем и прошедшем времени и "
            "понимает короткие тексты.",
            "Далі — порівняння, плани на майбутнє, Present Perfect і розмова без "
            "підготовки: це дорога до B1.",
            "Дальше — сравнения, планы на будущее, Present Perfect и разговор без "
            "подготовки: это дорога к B1."),
        "B1": (
            "Сильний результат для 9–12 років: дитина розуміє зв'язні тексти й "
            "складніші часи.",
            "Сильный результат для 9–12 лет: ребёнок понимает связные тексты и более "
            "сложные времена.",
            "Далі — вільне мовлення й письмо, а за бажанням — підготовка до іспитів "
            "Cambridge.",
            "Дальше — свободная речь и письмо, а по желанию — подготовка к экзаменам "
            "Cambridge."),
    },
    "13-18": {
        "A0": (
            "Англійська поки на старті.",
            "Английский пока на старте.",
            "Підлітки засвоюють граматику свідомо, тож надолужують швидше, ніж малюки. "
            "Почнемо з базових конструкцій і словника — і з першого ж уроку з розмови.",
            "Подростки усваивают грамматику осознанно, поэтому навёрстывают быстрее, чем "
            "малыши. Начнём с базовых конструкций и словаря — и с первого же урока с "
            "разговора."),
        "A1": (
            "Є фундамент: прості речення в теперішньому й минулому часі.",
            "Есть фундамент: простые предложения в настоящем и прошедшем времени.",
            "Наступне — привести в систему граматику рівня A2 і почати відповідати "
            "довшими, розгорнутими реченнями.",
            "Следующее — привести в систему грамматику уровня A2 и начать отвечать более "
            "длинными, развёрнутыми предложениями."),
        "A2": (
            "Базова граматика на місці, складніші конструкції ще плутаються.",
            "Базовая грамматика на месте, более сложные конструкции ещё путаются.",
            "Далі — умовні речення, пасив, Present Perfect і словник для розмови на "
            "знайомі теми: це перехід до B1.",
            "Дальше — условные предложения, пассив, Present Perfect и словарь для "
            "разговора на знакомые темы: это переход к B1."),
        "B1": (
            "Основна граматика засвоєна, тексти зрозумілі.",
            "Основная грамматика усвоена, тексты понятны.",
            "Далі — B2: складніші структури, словник для есе й дискусій, а за потреби — "
            "цілеспрямована підготовка до НМТ або B2 First.",
            "Дальше — B2: более сложные структуры, словарь для эссе и дискуссий, а при "
            "необходимости — целенаправленная подготовка к НМТ или B2 First."),
        "B2": (
            "Високий результат: складна граматика й розуміння тексту на рівні B2.",
            "Высокий результат: сложная грамматика и понимание текста на уровне B2.",
            "Тут важливіші вже не правила, а практика: дискусії, письмо, підготовка до "
            "НМТ чи B2 First.",
            "Здесь важнее уже не правила, а практика: дискуссии, письмо, подготовка к "
            "НМТ или B2 First."),
    },
}

BTN = ("flex items-center gap-3 w-full text-left bg-white border-2 border-gray-200 "
       "rounded-2xl px-5 py-4 text-base font-bold text-gray-800 hover:border-fox-300 "
       "cursor-pointer transition-colors duration-200")


def _question(set_key, i, q, rng):
    pic, ask, text, answers = q
    order = list(range(len(answers)))
    rng.shuffle(order)
    opts = []
    for j in order:
        ok = ' data-ok="1"' if j == 0 else ""
        opts.append(
            '            <label class="%s" data-quiz-opt>'
            '<input type="radio" class="sr-only" name="q%s-%d" value="%d"%s>'
            '<span class="flex-none w-5 h-5 rounded-full border-2 border-gray-200" '
            'aria-hidden="true" data-quiz-dot></span>'
            '<span lang="en">%s</span></label>'
            % (BTN, set_key.replace("-", ""), i + 1, j, ok, _esc(answers[j])))
    pic_html = ('          <p class="text-4xl md:text-5xl leading-tight mb-4">%s</p>\n' % pic) if pic else ""
    text_html = ('          <p class="text-xl sm:text-2xl font-black text-gray-900 '
                 'leading-tight mb-5" lang="en">%s</p>\n' % _esc(text)) if text else ""
    return ('        <fieldset class="min-w-0" data-quiz-q hidden>\n'
            '          <legend class="text-sm font-bold text-gray-500 mb-3"%s</legend>\n'
            '%s%s'
            '          <div class="grid gap-3">\n%s\n          </div>\n'
            '        </fieldset>'
            % (_ru(*ask), pic_html, text_html, "\n".join(opts)))


def _set(s):
    rng = random.Random("fluentfox-test-" + s["key"])
    qs = "\n".join(_question(s["key"], i, q, rng) for i, q in enumerate(s["questions"]))
    levels = "|".join("%s:%d" % lv for lv in s["levels"])
    return (
        '      <div data-quiz-set="%s" data-quiz-levels="%s" hidden>\n'
        '        <div class="flex items-center justify-between gap-4 mb-3">\n'
        '          <p class="text-sm font-bold text-gray-500">'
        '<span data-ru="Вопрос">Питання</span> <span data-quiz-num>1</span> '
        '<span data-ru="из">з</span> %d</p>\n'
        '          <button type="button" class="text-sm font-bold text-fox-600 '
        'hover:text-fox-700 transition-colors duration-200" data-quiz-back'
        '%s</button>\n'
        '        </div>\n'
        '        <div class="h-2 bg-fox-100 rounded-full overflow-hidden mb-6">'
        '<div class="h-2 bg-fox-500 rounded-full transition-all duration-300" '
        'style="width:0%%" data-quiz-bar></div></div>\n'
        '%s\n'
        '      </div>'
        % (s["key"], levels, len(s["questions"]), _ru("← Назад", "← Назад"), qs))


def _results():
    out = []
    for s in SETS:
        for lv, _ in s["levels"]:
            now_uk, now_ru, next_uk, next_ru = DESC[s["key"]][lv]
            out.append(
                '        <div data-quiz-desc="%s:%s" hidden>\n'
                '          <p class="text-base text-gray-700 leading-relaxed font-semibold mb-2"%s</p>\n'
                '          <p class="text-base text-gray-600 leading-relaxed mb-3"%s</p>\n'
                '          <a href="%s" class="inline-flex items-center gap-1.5 text-sm '
                'font-black text-fox-600 hover:text-fox-700 transition-colors duration-200"%s</a>\n'
                '        </div>'
                % (s["key"], lv, _ru(now_uk, now_ru), _ru(next_uk, next_ru),
                   s["course"], _ru(s["course_t"][0] + " →", s["course_t"][1] + " →")))
    return "\n".join(out)


def quiz_html():
    ages = "\n".join(
        '          <button type="button" data-quiz-age="%s" class="flex flex-col items-center '
        'gap-2 bg-white border-2 border-gray-200 rounded-3xl px-5 py-6 hover:border-fox-300 '
        'hover:-translate-y-1 hover:shadow-fox transition-all duration-200">'
        '<span class="text-4xl" aria-hidden="true">%s</span>'
        '<span class="text-xl font-black text-gray-900"%s</span>'
        '<span class="text-sm text-gray-500"%s</span></button>'
        % (s["key"], s["emoji"], _ru(*s["range"]), _ru(*s["note"]))
        for s in SETS)
    sets = "\n".join(_set(s) for s in SETS)
    return (
        '      <div id="quiz" style="scroll-margin-top:96px" class="bg-fox-50 rounded-3xl border border-fox-100 '
        'p-5 sm:p-8 mb-6 mt-2" data-quiz>\n'
        '        <p class="text-base text-gray-600 leading-relaxed" data-quiz-nojs'
        '%s</p>\n'
        '      <div data-quiz-pick hidden>\n'
        '        <h2 class="text-xl sm:text-2xl font-black text-gray-900 leading-tight mb-2"'
        '%s</h2>\n'
        '        <p class="text-sm text-gray-500 leading-relaxed mb-5"%s</p>\n'
        '        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">\n%s\n        </div>\n'
        '      </div>\n'
        '%s\n'
        '      <div data-quiz-result hidden tabindex="-1">\n'
        '        <p class="text-xs font-black text-gray-400 uppercase tracking-widest mb-2"'
        '%s</p>\n'
        '        <p class="text-4xl md:text-5xl font-black gradient-text leading-tight mb-2" data-quiz-level></p>\n'
        '        <p class="text-sm font-bold text-gray-500 mb-5">'
        '<span data-ru="Правильных ответов:">Правильних відповідей:</span> '
        '<span data-quiz-score></span> <span data-ru="из">з</span> '
        '<span data-quiz-total></span></p>\n'
        '%s\n'
        '        <div class="bg-white border-l-4 border-fox-500 rounded-r-3xl px-6 py-5 mt-5 mb-6">\n'
        '          <p class="text-base text-gray-700 leading-relaxed font-semibold"%s</p>\n'
        '        </div>\n'
        '        <div class="flex flex-wrap gap-3">\n'
        '          <a href="#form" class="inline-flex items-center bg-fox-500 hover:bg-fox-600 '
        'text-white font-black text-base px-7 py-3.5 rounded-full shadow-fox hover:shadow-fox-lg '
        'hover:-translate-y-1 transition-all duration-200"%s</a>\n'
        '          <button type="button" class="inline-flex items-center bg-white hover:bg-gray-50 '
        'text-gray-800 font-bold text-base px-7 py-3.5 rounded-full border border-gray-200 '
        'shadow-sm hover:shadow-md hover:-translate-y-1 transition-all duration-200" '
        'data-quiz-restart%s</button>\n'
        '        </div>\n'
        '        <p class="text-sm text-gray-500 leading-relaxed mt-4"%s</p>\n'
        '      </div>\n'
        '      </div>'
        % (_ru("Тест працює в браузері з увімкненим JavaScript. Якщо він не "
               "відкрився — запишіться на безкоштовний пробний урок у формі нижче: "
               "рівень визначить викладач.",
               "Тест работает в браузере с включённым JavaScript. Если он не "
               "открылся — запишитесь на бесплатный пробный урок в форме ниже: "
               "уровень определит преподаватель."),
           _ru("Скільки років дитині?", "Сколько лет ребёнку?"),
           _ru("Без реєстрації, результат одразу на екрані. Дитина відповідає сама; "
               "якщо вона ще не читає, прочитайте питання вголос, але не підказуйте.",
               "Без регистрации, результат сразу на экране. Ребёнок отвечает сам; если "
               "он ещё не читает, прочитайте вопрос вслух, но не подсказывайте."),
           ages, sets,
           _ru("Орієнтовний рівень", "Ориентировочный уровень"),
           _results(),
           _ru("Це орієнтир, а не оцінка: тест перевіряє слова, граматику й читання, але "
               "не чує, як дитина говорить і розуміє на слух. Точний рівень визначить "
               "викладач на пробному уроці.",
               "Это ориентир, а не оценка: тест проверяет слова, грамматику и чтение, но "
               "не слышит, как ребёнок говорит и понимает на слух. Точный уровень "
               "определит преподаватель на пробном уроке."),
           _ru("Записатися на пробний урок", "Записаться на пробный урок"),
           _ru("Пройти ще раз", "Пройти ещё раз"),
           _ru("Результат тесту ми додамо до заявки самі — повторювати його викладачу не "
               "доведеться.",
               "Результат теста мы добавим к заявке сами — повторять его преподавателю "
               "не придётся.")))


PAGES.append({
    "slug": "test",
    # Сторінка-інструмент: тест одразу під геро, форма заявки — одразу під
    # результатом, а пояснення нижче. Див. render_page у build.py.
    "layout": "tool",
    "scripts": ["/js/test.js"],
    "title_uk": "Тест рівня англійської для дитини онлайн — FluentFox",
    "title_ru": "Тест уровня английского для ребёнка онлайн — FluentFox",
    "og_uk": "Тест рівня англійської для дитини",
    "og_ru": "Тест уровня английского для ребёнка",
    "desc_uk": "Безкоштовний тест рівня англійської для дітей 6–18 років: окремі питання "
               "для 6–8, 9–12 і 13–18 років, 10–15 хвилин, рівень за шкалою CEFR одразу.",
    "desc_ru": "Бесплатный тест уровня английского для детей 6–18 лет: отдельные вопросы "
               "для 6–8, 9–12 и 13–18 лет, 10–15 минут, уровень по шкале CEFR сразу.",
    "crumb_uk": "Тест рівня",
    "crumb_ru": "Тест уровня",
    "badge_uk": "Безкоштовно · 10–15 хвилин",
    "badge_ru": "Бесплатно · 10–15 минут",
    "h1_uk": "Тест рівня англійської для дитини",
    "h1_ru": "Тест уровня английского для ребёнка",
    "lead_uk": "Три окремі тести — для 6–8, 9–12 і 13–18 років. 15–20 питань від "
               "простого до складного, а наприкінці — орієнтовний рівень за шкалою CEFR "
               "і підказка, з чого почати.",
    "lead_ru": "Три отдельных теста — для 6–8, 9–12 и 13–18 лет. 15–20 вопросов от "
               "простого к сложному, а в конце — ориентировочный уровень по шкале CEFR "
               "и подсказка, с чего начать.",
    "cta2": ("#quiz", "Почати тест", "Начать тест"),
    "blocks": [
        ("raw", quiz_html()),

        ("h2", "Що перевіряє тест", "Что проверяет тест"),
        ("p",
         "Питання йдуть від простого до складного, і кожна вікова версія має свою "
         "шкалу. У 6–8 років — слова з картинками й найпростіші фрази, тому малюкам "
         "краще проходити тест разом із дорослим, який прочитає питання. У 9–12 — "
         "основні часи, питання й заперечення, коротке читання. У 13–18 — граматика "
         "до рівня B2 і читання з розумінням.",
         "Вопросы идут от простого к сложному, и у каждой возрастной версии своя "
         "шкала. В 6–8 лет — слова с картинками и простейшие фразы, поэтому малышам "
         "лучше проходить тест вместе со взрослым, который прочитает вопрос. В 9–12 — "
         "основные времена, вопросы и отрицания, короткое чтение. В 13–18 — грамматика "
         "до уровня B2 и чтение с пониманием."),
        ("ul", [
            ("6–8 років: 15 питань, результат — A0, Pre-A1 або A1",
             "6–8 лет: 15 вопросов, результат — A0, Pre-A1 или A1"),
            ("9–12 років: 18 питань, результат — від A0 до B1",
             "9–12 лет: 18 вопросов, результат — от A0 до B1"),
            ("13–18 років: 20 питань, результат — від A0 до B2",
             "13–18 лет: 20 вопросов, результат — от A0 до B2"),
        ]),

        ("h2", "Чого тест не покаже", "Чего тест не покажет"),
        ("p",
         "Письмовий тест бачить слова, граматику й читання. Він не чує, як дитина "
         "говорить, чи розуміє живу мову на слух і чи не губиться, коли треба "
         "відповісти без підготовки. Буває й навпаки: дитина, яка жила за кордоном, "
         "вільно говорить, але плутається в часах на папері. Тому результат тут — "
         "орієнтир, а групу ми підбираємо після пробного уроку, де викладач чує "
         "дитину сам.",
         "Письменный тест видит слова, грамматику и чтение. Он не слышит, как ребёнок "
         "говорит, понимает ли живую речь на слух и не теряется ли, когда нужно "
         "ответить без подготовки. Бывает и наоборот: ребёнок, который жил за рубежом, "
         "свободно говорит, но путается во временах на бумаге. Поэтому результат здесь "
         "— ориентир, а группу мы подбираем после пробного урока, где преподаватель "
         "слышит ребёнка сам."),
        ("notelink",
         "Що означають A1, A2 чи B1 і чого чекати від дитини на кожному рівні — "
         "окрема стаття в блозі.",
         "Что означают A1, A2 или B1 и чего ждать от ребёнка на каждом уровне — "
         "отдельная статья в блоге.",
         "/blog/rivni-anhliyskoyi-u-dytyny", "Рівні англійської у дитини",
         "Уровни английского у ребёнка"),
    ],
    "faq": [
        ("Скільки часу займає тест?",
         "Зазвичай 10–15 хвилин: 15 питань для 6–8 років, 18 — для 9–12 і 20 — для "
         "13–18. Таймера немає, можна повернутися до попереднього питання.",
         "Сколько времени занимает тест?",
         "Обычно 10–15 минут: 15 вопросов для 6–8 лет, 18 — для 9–12 и 20 — для "
         "13–18. Таймера нет, можно вернуться к предыдущему вопросу."),
        ("Чи потрібно залишати контакти, щоб побачити результат?",
         "Ні. Результат з'являється одразу після останнього питання. Форма заявки "
         "під ним — для тих, хто хоче записатися на пробний урок; тоді результат "
         "тесту додається до заявки сам.",
         "Нужно ли оставлять контакты, чтобы увидеть результат?",
         "Нет. Результат появляется сразу после последнего вопроса. Форма заявки под "
         "ним — для тех, кто хочет записаться на пробный урок; тогда результат теста "
         "добавляется к заявке сам."),
        ("Чи можна допомагати дитині?",
         "Прочитати питання вголос — так, особливо у 6–8 років. Підказувати відповіді "
         "не варто: тоді тест покаже рівень дорослого, і дитина потрапить у групу, "
         "де їй буде заскладно.",
         "Можно ли помогать ребёнку?",
         "Прочитать вопрос вслух — да, особенно в 6–8 лет. Подсказывать ответы не "
         "стоит: тогда тест покажет уровень взрослого, и ребёнок попадёт в группу, "
         "где ему будет слишком сложно."),
        ("Чому результат лише орієнтовний?",
         "Бо тест не перевіряє говоріння й аудіювання — а саме в них діти найчастіше "
         "відстають або, навпаки, випереджають граматику. Точний рівень визначає "
         "викладач на безкоштовному пробному уроці.",
         "Почему результат только ориентировочный?",
         "Потому что тест не проверяет говорение и аудирование — а именно в них дети "
         "чаще всего отстают или, наоборот, опережают грамматику. Точный уровень "
         "определяет преподаватель на бесплатном пробном уроке."),
    ],
    "schema": [],
    "seo": [
        ("Тест рівня англійської FluentFox — це три окремі набори питань для дітей "
         "6–8, 9–12 і 13–18 років із результатом за шкалою CEFR. Після тесту можна ",
         "Тест уровня английского FluentFox — это три отдельных набора вопросов для "
         "детей 6–8, 9–12 и 13–18 лет с результатом по шкале CEFR. После теста можно "),
        ("/probnyi-urok", "записатися на безкоштовний пробний урок",
         "записаться на бесплатный пробный урок"),
        (", де викладач уточнить рівень, а програму для кожного віку описано окремо: ",
         ", где преподаватель уточнит уровень, а программа для каждого возраста описана "
         "отдельно: "),
        ("/anhliyska-6-8-rokiv", "6–8 років", "6–8 лет"),
        (", ", ", "),
        ("/anhliyska-9-12-rokiv", "9–12 років", "9–12 лет"),
        (" і ", " и "),
        ("/anhliyska-13-18-rokiv", "13–18 років", "13–18 лет"),
        (".", "."),
    ],
    "related": [],
})
