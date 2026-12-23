/* Тест рівня на /test.

   Розмітка — питання, варіанти, описи рівнів обома мовами — вже лежить у
   сторінці (tools/landing/pages_test.py), тут лише поведінка: вибір віку, по
   одному питанню, підрахунок і показ готового опису. Жодного тексту скрипт
   не пише сам, тож російська сторінка лишається російською без перекладу в
   браузері.

   Правильна відповідь позначена `data-ok` на самому варіанті, межі рівнів —
   у `data-quiz-levels` набору («A0:0|A1:5|A2:10»: рівень і мінімум балів).

   Результат іде в заявку полем `format` (схований input у кожній формі
   сторінки): js/lead.js шле це поле, якщо воно є, а api/lead.php кладе його
   в нотатки CRM. Інших полів, які доходять до нотаток, у приймача немає. */
(function () {
  'use strict';

  var root = document.querySelector('[data-quiz]');
  if (!root) return;

  var pick = root.querySelector('[data-quiz-pick]');
  var result = root.querySelector('[data-quiz-result]');
  var nojs = root.querySelector('[data-quiz-nojs]');
  var ON = ['border-fox-500', 'bg-white'];
  var OFF = ['border-gray-200', 'bg-white'];

  var set = null;      // поточний набір питань
  var qs = [];         // його питання
  var idx = 0;
  var timer = null;

  function all(sel, el) {
    return Array.prototype.slice.call((el || root).querySelectorAll(sel));
  }
  function show(el, on) {
    if (!el) return;
    if (on) el.removeAttribute('hidden'); else el.setAttribute('hidden', '');
  }

  function paint(q) {
    all('[data-quiz-opt]', q).forEach(function (opt) {
      var on = opt.querySelector('input').checked;
      ON.concat(OFF).forEach(function (c) { opt.classList.remove(c); });
      (on ? ON : OFF).forEach(function (c) { opt.classList.add(c); });
      var dot = opt.querySelector('[data-quiz-dot]');
      if (dot) {
        dot.classList.toggle('bg-fox-500', on);
        dot.classList.toggle('border-fox-500', on);
        dot.classList.toggle('border-gray-200', !on);
      }
    });
  }

  function render() {
    qs.forEach(function (q, i) { show(q, i === idx); });
    set.querySelector('[data-quiz-num]').textContent = String(idx + 1);
    set.querySelector('[data-quiz-bar]').style.width = Math.round(idx / qs.length * 100) + '%';
    paint(qs[idx]);
  }

  function top() {
    var y = root.getBoundingClientRect().top + window.pageYOffset - 80;
    if (window.pageYOffset > y) window.scrollTo(0, y);
  }

  function start(key) {
    set = root.querySelector('[data-quiz-set="' + key + '"]');
    if (!set) return;
    qs = all('[data-quiz-q]', set);
    qs.forEach(function (q) {
      all('input', q).forEach(function (i) { i.checked = false; });
    });
    idx = 0;
    show(pick, false);
    show(result, false);
    show(set, true);
    render();
    top();
    if (typeof gtag !== 'undefined') gtag('event', 'level_test_start', { age_group: key });
  }

  function levelFor(score) {
    var level = '';
    set.getAttribute('data-quiz-levels').split('|').forEach(function (pair) {
      var p = pair.split(':');
      if (score >= Number(p[1])) level = p[0];
    });
    return level;
  }

  function finish() {
    var key = set.getAttribute('data-quiz-set');
    var score = qs.filter(function (q) {
      var c = q.querySelector('input:checked');
      return c && c.hasAttribute('data-ok');
    }).length;
    var level = levelFor(score);

    show(set, false);
    root.querySelector('[data-quiz-level]').textContent = level;
    root.querySelector('[data-quiz-score]').textContent = String(score);
    root.querySelector('[data-quiz-total]').textContent = String(qs.length);
    all('[data-quiz-desc]').forEach(function (d) {
      show(d, d.getAttribute('data-quiz-desc') === key + ':' + level);
    });
    show(result, true);
    top();
    result.focus({ preventScroll: true });

    /* У заявку — рядок до 40 символів (межа приймача). Українською
       незалежно від мови сторінки: CRM україномовна. */
    var note = 'Тест ' + key.replace('-', '–') + ': ' + level + ' (' + score + '/' + qs.length + ')';
    document.querySelectorAll('[data-lead-form]').forEach(function (form) {
      var f = form.querySelector('input[name="format"]');
      if (!f) {
        f = document.createElement('input');
        f.type = 'hidden';
        f.name = 'format';
        form.appendChild(f);
      }
      f.value = note;
      f.defaultValue = note;   // form.reset() після відправки не зітре результат
    });

    if (typeof gtag !== 'undefined') {
      gtag('event', 'level_test_complete',
           { age_group: key, level: level, score: score, total: qs.length });
    }
  }

  root.addEventListener('click', function (e) {
    var age = e.target.closest('[data-quiz-age]');
    if (age) { start(age.getAttribute('data-quiz-age')); return; }

    if (e.target.closest('[data-quiz-back]')) {
      clearTimeout(timer);
      if (idx > 0) { idx -= 1; render(); }
      else { show(set, false); show(pick, true); }
      return;
    }

    if (e.target.closest('[data-quiz-restart]')) {
      show(result, false);
      show(pick, true);
      top();
    }
  });

  /* Підсвітка — на change (і мишею, і стрілками з клавіатури). Перехід
     далі — лише на click: його дає і клік, і пробіл на радіокнопці, а
     стрілки — ні, тож з клавіатури можна спокійно перебрати варіанти.
     Пауза — щоб було видно, що саме обрано. */
  root.addEventListener('change', function (e) {
    if (set && e.target.matches('input[type="radio"]')) paint(qs[idx]);
  });
  root.addEventListener('click', function (e) {
    if (!set || !e.target.matches('[data-quiz-q] input[type="radio"]')) return;
    clearTimeout(timer);
    timer = setTimeout(function () {
      if (idx < qs.length - 1) { idx += 1; render(); }
      else finish();
    }, 350);
  });

  show(nojs, false);
  show(pick, true);
})();
