# Кольорові аркуші A4: верстка, карта зон, фон, прибирання

Зібрано з двох збірок 02.01.2027 (сесія 8a72e3fa). Скрипти — `programs/v2-figma-course/tools/worksheet-bg/`.
Робоча тека — тимчасова (scratchpad), не репозиторій. Кроки нижче — у порядку виконання.

## 1. Верстка: `ffkit.js`

Вставити функцію `lib` цілком у `use_figma` і викликати, або взяти копію зі сторінки `530:2` (менше символів):

```js
const src = await figma.getNodeByIdAsync('530:2');
const lib = new Function('return (' + src.getSharedPluginData('ffkit', 'lib') + ')')();
return await lib(figma, PAGE_ID, 'Заняття 65 · …', 0, specs, 0);   // y секцій — крок 1400
```
Копія у Figma не ставить Inter для ①–⑳ (у Nunito їх немає) — у файлі репо це виправлено; краще зберегти його на
нову сторінку: `page.setSharedPluginData('ffkit','lib', lib.toString())`.

- `specs` — масив аркушів `{name, title, b:[блоки], K?, gap?, top?, bw?}`. `bw:1` — аркуш педагога (ч/б, без фону),
  `K:.9` — масштаб кегля, `top` — мінімальна верхня смуга під малюнок (165), `x0` — зсув, скільки аркушів уже стоїть
  (діти 0–4, педагог з 5).
- Блоки: `head{l,r}` `lab{t}` `p{t,z,w,s}` `lines{n,g}` `table{rows,w:[частки],head:0,b0,top,v,z}`
  `task{n,t,s,in:[блоки]}` `items{a,cols,abc,check,g}` `chips{a}` `box{a}` `chal{h,t,n}` `two{l,r}` `grid{a,cols,h}`.
  `**жирне**` у тексті — кольором віку. Аркуш із тим самим `name` у секції замінюється.
- Повертає `[назва, id аркуша, id фону, висота, стиск, верх панелі]`. Стиск < 1 — тексту забагато, скоротити.
- Кольори `C0` — для 12–14 (`4338CA`). Інший вік: 8–10 `0E7C6B`, 10–12 `C2410C` + світлі відтінки замість `t/z/m`.
- Два заняття (10 аркушів) ≈ 15 тис. символів на виклик; за раз одне-два (ліміт 50 000).

```js
const specs = [{name:'65-⑤ Практика А', title:'GET THE FORM RIGHT', b:[
  {k:'head', l:'Name ________________________', r:'UNIT 3 · LESSON 65'},
  {k:'task', n:1, t:'Choose: is or are', s:'Інструкція дитині українською.', in:[{k:'items', cols:2, a:['…','…']}]},
  {k:'table', w:[.3,.7], b0:1, rows:[['КОЛИ','ПРИКЛАД'],['Past','It **was made** of wood.']]},
  {k:'chal', t:'…', n:2}]}];
```

## 2. Карта зон

Після останньої правки текстів зняти розміри: по кожному кольоровому аркушу id «Фон · Magnific», `y` панелі,
ширина «Заголовок» → `zones.json` у робочій теці (взірець — `zones-passive-12-14.json`), `python <шлях>/maps.py`.
Завантаження: `creations_request_upload` (image/png, count) → `curl -X PUT` кожного → `creations_finalize_upload`
з `visible:false`. Ці карти теж свої — потрапляють у видалення.

Верхня смуга 23–34 % висоти — фони лягли з першого разу (20 з 20); у пілоті з 12–19 % знадобилось 30 генерацій на 15
аркушів: фігури на повен зріст модель не вміщує і зсуває картку вниз.

## 3. Промпт (muse-image-2, 3:4, 2k, references: [карта зон])

```
Worksheet page background for 14-year-old students. Image 1 is the exact layout map: the big white rounded card and
the small white pill on its top edge must stay pure flat white, empty, in exactly the same position and size. The
artwork fills only the violet area: the top band (top NN% of the page) and the thin margins around the card, where the
scene simply continues as dark background. Scene in the top band: <предмети й місце за темою аркуша, main objects on
the right side and complete inside the band>. No people. Style: premium cinematic editorial illustration, painterly
graphic novel look, realistic proportions, deep indigo and violet palette with warm amber accents, soft film grain,
mature and cool, not childish, not cartoonish. Absolutely no text, letters, numbers or logos.
```
`NN` = верх панелі / 1123. Потрібна людина — лише руки, спина або силует («only strong realistic hands, no face»).
Молодші групи: «children's English worksheet», герої «head and shoulders, BEHIND the white card»; другий референс —
стиль — лише зі схожою розкладкою, інакше модель бере його композицію. Nano Banana 3 — 65 кредитів проти 10.

## 4. Завантажити, підчистити, залити

- `creations_wait` приймає до 8 id. `python <шлях>/get.py "61-3=<url>" …` → `gen/`, `over.png` з контуром панелі.
  Качати curl-ом: urllib у Python 02.01 впав.
- `python <шлях>/clean.py [ключі]` → `out/<ключ>.jpg` і контактні листи `c0.png…`. Друге число — зсув картки проти
  панелі в пікселях 2432-висоти: до ±40 скрипт зводить сам; більше — перегенерувати.
- `upload_assets` з `nodeIds` = id фонів (у порядку `zones.json`) → `curl -F "file=@61-3.jpg;type=image/jpeg" "<submitUrl>"`.
  Заливка перейменовує шар — повернути «Фон · Magnific».

## 5. Перевірка у Figma (один виклик, повернути `{n,img,bad}`)

По кожному аркушу: фон має `fills[0].type==='IMAGE'`; висота і `y` панелі = «Контент» (±1); низ контенту ≤ 1090;
жоден TEXT не виходить за «Контент» і за батька з `clipsContent`. Потім `screenshot({scale:0.6})` по 5 аркушів.

## 6. Прибирання

1. Зібрати **всі свої id**: карти зон, проби, фони, записи.
2. `creations_trash` → `trash_purge {action:"items", creationIdentifiers:[…]}`. Тільки `items` зі своїм списком: у
   кошику лежить чуже (02.01 — 207 елементів), його не чіпати.
3. Звірка: `creations_get` на кілька своїх id → `notFound`. Незворотно, тому — лише після заливки у Figma і
   збереження mp3.
4. Тимчасову теку очистити.

Орієнтир витрат: 20 фонів 200 кредитів; запис 92 с — 150; пілот із пробами — 355 на 15 аркушів.
