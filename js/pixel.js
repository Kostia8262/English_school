/* Згода на cookie, піксель Meta і дані для серверної події Lead.

   Чому окремий файл, а не вставка в <head> кожного шаблону, як радить
   майстер у Events Manager. Сторінки народжуються в трьох генераторах, і
   один з них — tools/landing/build.py — складає <head> через f-рядок. Код
   пікселя рясніє фігурними дужками, і в f-рядку кожну довелося б подвоювати.
   Файл збоку цієї проблеми не має: у шаблонах лишається один тег <script src>.

   ЗГОДА (з 21.11.2026, контракт мережі «пиксель Meta + CAPI»). До цього дня
   піксель вантажився кожному відвідувачу без жодного питання, а політика
   cookie при цьому обіцяла «Cookie Banner», якого на сайті не було. Тепер:
     • вибір — cookie `ff_cookie_consent` ('all' | 'necessary') на
       `.fluent-fox.site`, тобто спільний для fluent-fox.site і
       lp.fluent-fox.site; копія в localStorage (cookie може не записатись);
     • до вибору 'all' — ні fbevents.js, ні жодного запиту до facebook;
     • дали згоду пізніше на тій самій сторінці — піксель піднімається
       в цю ж мить, перезавантаження не треба;
     • плашку малює цей же файл (обидві мови), тож шаблони не чіпались.
   Зразок — плашка мережі «Мій комп'ютер» (sites/main/index.html, mcaConsent).

   GOOGLE CONSENT MODE v2 (з 21.11.2026, як у хаба мережі). Цей файл стоїть
   у <head> ПЕРЕД снипетом gtag.js і синхронний, тож gtag('consent','default')
   лягає в dataLayer раніше за gtag('config').
   З 23.12.2026 — як у мережі з 30.11 (4f7f8fc9): analytics_storage типово
   granted, GA4 рахує одразу; «Тільки необхідні» (і збережений 'necessary')
   ставить його в denied. Рекламні ad_* і піксель Meta — як і раніше, лише
   після «Прийняти всі». Причина: з типовим denied GA бачив 1–5 сеансів на
   день, і переходи з ChatGPT (39 за листопад) у грудні стали невидимі.
   Порядок тегів у шаблонах важливий: pixel.js нижче за gtag-снипет = GA
   встигне стартувати з типовою згодою «granted».

   ПОДІЮ Lead цей файл сам не шле: її шле js/lead.js після підтвердження від
   сервера, з eventID із ffPixel.meta(). Той самий id сервер кладе в
   Conversions API — так Meta склеює браузерну й серверну подію в одну. */
(function () {
  'use strict';

  var PIXEL_ID = '931791603129774';
  var KEY = 'ff_cookie_consent';
  var FBCLID_KEY = 'ff-fbclid';
  var FBCLID_TTL = 90 * 24 * 60 * 60 * 1000;
  var MAX_AGE = 180 * 24 * 60 * 60; // пів року — далі питаємо знову
  var host = location.hostname;
  var DOMAIN = /(^|\.)fluent-fox\.site$/.test(host) ? '.fluent-fox.site' : '';

  var choice = null;
  var loaded = false;

  function readCookie() {
    var m = document.cookie.match(/(?:^|;\s*)ff_cookie_consent=(all|necessary)(?:;|$)/);
    return m ? m[1] : null;
  }

  function writeCookie(v) {
    try {
      document.cookie = KEY + '=' + v + '; Path=/; Max-Age=' + MAX_AGE + '; SameSite=Lax'
        + (DOMAIN ? '; Domain=' + DOMAIN : '')
        + (location.protocol === 'https:' ? '; Secure' : '');
    } catch (e) { /* cookie вимкнені — лишається localStorage */ }
  }

  choice = readCookie();
  if (!choice) {
    try {
      var l = localStorage.getItem(KEY);
      if (l === 'all' || l === 'necessary') { choice = l; writeCookie(l); }
    } catch (e) { /* приватне вікно */ }
  }

  /* Consent Mode v2 — до gtag('config'). gtag оголошуємо тут же: снипет GA
     нижче оголосить свій такий самий, черга dataLayer спільна. */
  window.dataLayer = window.dataLayer || [];
  if (typeof window.gtag !== 'function') {
    window.gtag = function () { window.dataLayer.push(arguments); };
  }
  var GRANTED = { ad_storage: 'granted', analytics_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted' };
  var DENIED = { ad_storage: 'denied', analytics_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' };
  window.gtag('consent', 'default', {
    ad_storage: 'denied', analytics_storage: 'granted', ad_user_data: 'denied', ad_personalization: 'denied',
    functionality_storage: 'granted', security_storage: 'granted', wait_for_update: 500
  });
  if (choice === 'all') window.gtag('consent', 'update', GRANTED);
  if (choice === 'necessary') window.gtag('consent', 'update', DENIED);

  function loadPixel() {
    if (loaded) return;
    loaded = true;
    /* eslint-disable */
    !function(f,b,e,v,n,t,s)
    {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
    n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];
    s.parentNode.insertBefore(t,s)}(window, document,'script',
    'https://connect.facebook.net/en_US/fbevents.js');
    /* eslint-enable */
    /* Автоподії (SubscribedButtonClick на кожну кнопку) вимкнені навмисно.
       fbq('consent','revoke') подій не викидає, а притримує й відправляє
       після наступного grant — тобто кліки, зроблені вже після «Тільки
       необхідні», поїхали б у Meta, щойно людина знову натисне «Прийняти
       всі». Наш код за відкликаної згоди нічого не шле; автоподії — шли б. */
    window.fbq('set', 'autoConfig', false, PIXEL_ID);
    window.fbq('init', PIXEL_ID);
    window.fbq('track', 'PageView');
  }

  function setChoice(v) {
    if (v !== 'all' && v !== 'necessary') return;
    choice = v;
    writeCookie(v);
    try { localStorage.setItem(KEY, v); } catch (e) { /* приватне вікно */ }
    /* window.gtag, а не локальна змінна: снипет GA міг перевизначити її. */
    if (typeof window.gtag === 'function') window.gtag('consent', 'update', v === 'all' ? GRANTED : DENIED);
    /* Передумали через «Налаштування cookie» в підвалі. Піксель, раз
       піднятий, зі сторінки не вивантажиш — тому згоду відкликаємо в ньому
       самому: після revoke fbq не шле жодної події, після grant — знову шле.
       Cookie _fbp/_ga не чіпаємо: без згоди нові події їх не використовують. */
    if (loaded && typeof window.fbq === 'function') {
      try { window.fbq('consent', v === 'all' ? 'grant' : 'revoke'); } catch (e) { /* не ламаємо сторінку */ }
    }
    if (v === 'all') loadPixel();
  }

  if (choice === 'all') loadPixel();

  /* ── fbclid: перше торкання ────────────────────────────────────────────
     Meta дописує його до адреси переходу з реклами. Зберігаємо так само, як
     js/track.js зберігає gclid: localStorage + sessionStorage, 90 днів.
     Внутрішній перехід (адреса без fbclid) нічого не перезаписує; новий
     fbclid — це новий клік, і він замінює старий. Час першого торкання
     потрібен для fbc: 'fb.1.<ms>.<fbclid>'. */
  function readBox(key, ttl) {
    var stores = [];
    try { stores.push(localStorage); } catch (e) { /* приватне вікно */ }
    try { stores.push(sessionStorage); } catch (e) { /* і тут */ }
    for (var i = 0; i < stores.length; i++) {
      try {
        var box = JSON.parse(stores[i].getItem(key) || 'null');
        if (box && box.id && box.at && Date.now() - box.at <= ttl) return box;
      } catch (e) { /* зіпсований запис */ }
    }
    return null;
  }

  function writeBox(key, box) {
    var raw = JSON.stringify(box);
    try { localStorage.setItem(key, raw); } catch (e) { /* приватне вікно */ }
    try { sessionStorage.setItem(key, raw); } catch (e) { /* і тут */ }
  }

  (function captureFbclid() {
    var id = '';
    try { id = (new URLSearchParams(location.search).get('fbclid') || '').trim(); } catch (e) { return; }
    if (!id || id.length > 500) return;
    var old = readBox(FBCLID_KEY, FBCLID_TTL);
    if (old && old.id === id) return;   // та сама адреса ще раз — час не чіпаємо
    writeBox(FBCLID_KEY, { id: id, at: Date.now() });
  })();

  function cookie(name) {
    var m = document.cookie.match(new RegExp('(?:^|;\\s*)' + name + '=([^;]*)'));
    if (!m) return '';
    try { return decodeURIComponent(m[1]); } catch (e) { return m[1]; }
  }

  function uuid() {
    try { if (window.crypto && crypto.randomUUID) return crypto.randomUUID(); } catch (e) { /* старий браузер */ }
    var s = '';
    for (var i = 0; i < 32; i++) s += Math.floor(Math.random() * 16).toString(16);
    return s.slice(0, 8) + '-' + s.slice(8, 12) + '-4' + s.slice(13, 16) + '-a' + s.slice(17, 20) + '-' + s.slice(20);
  }

  /* Об'єкт для тіла заявки. Новий event_id на кожну спробу відправки:
     він же піде в fbq('track','Lead',…,{eventID}) — див. js/lead.js. */
  function meta() {
    var click = readBox(FBCLID_KEY, FBCLID_TTL);
    var fbclid = click ? click.id : '';
    var fbc = cookie('_fbc');
    if (!fbc && fbclid) fbc = 'fb.1.' + click.at + '.' + fbclid;
    var out = {
      event_id: uuid(),
      consent: choice === 'all' ? 'all' : (choice || ''),
      url: location.href.split('#')[0]
    };
    var fbp = cookie('_fbp');
    if (fbp) out.fbp = fbp;
    if (fbc) out.fbc = fbc;
    if (fbclid) out.fbclid = fbclid;
    return out;
  }

  /* Lead — тільки якщо піксель справді піднятий, тобто є згода. */
  function trackLead(eventId, contentName) {
    if (!loaded || choice !== 'all' || typeof window.fbq !== 'function') return false;
    try {
      window.fbq('track', 'Lead', { content_name: contentName || 'trial_lesson' }, { eventID: eventId });
      return true;
    } catch (e) { return false; }
  }

  /* ── Плашка згоди ──────────────────────────────────────────────────────
     Стилі — через CSSOM (el.style), а не атрибутом style: так їх пропускає
     будь-яка CSP, і в зібраному Tailwind не треба шукати потрібних класів. */
  var TEXT = {
    uk: {
      text: 'Ми використовуємо файли cookie: обов’язкові — для роботи сайту, аналітичні (Google Analytics) — для знеособленої статистики, відмовитися можна кнопкою «Тільки необхідні», а з вашої згоди — рекламні (піксель Meta). ',
      more: 'Детальніше',
      accept: 'Прийняти всі',
      decline: 'Тільки необхідні',
      label: 'Згода на cookie'
    },
    ru: {
      text: 'Мы используем файлы cookie: обязательные — для работы сайта, аналитические (Google Analytics) — для обезличенной статистики, отказаться можно кнопкой «Только необходимые», а с вашего согласия — рекламные (пиксель Meta). ',
      more: 'Подробнее',
      accept: 'Принять все',
      decline: 'Только необходимые',
      label: 'Согласие на cookie'
    }
  };

  var banner = null;

  function css(el, rules) {
    for (var k in rules) if (Object.prototype.hasOwnProperty.call(rules, k)) el.style[k] = rules[k];
  }

  function button(label, primary, onClick) {
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = label;
    css(b, {
      font: 'inherit', fontWeight: '700', fontSize: '14px', cursor: 'pointer',
      borderRadius: '12px', padding: '10px 16px', lineHeight: '1.2',
      border: primary ? '1px solid #FF6B35' : '1px solid #D1D5DB',
      background: primary ? '#FF6B35' : '#FFFFFF',
      color: primary ? '#FFFFFF' : '#1F2937'
    });
    b.addEventListener('click', onClick);
    return b;
  }

  function hideBanner() {
    if (!banner) return;
    var b = banner;
    banner = null;
    css(b, { transform: 'translateY(110%)', opacity: '0' });
    setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); }, 320);
  }

  function showBanner() {
    if (banner || !document.body) return;
    var lang = (document.documentElement.lang || 'uk').slice(0, 2) === 'ru' ? 'ru' : 'uk';
    var t = TEXT[lang];
    banner = document.createElement('div');
    banner.setAttribute('role', 'region');
    banner.setAttribute('aria-label', t.label);
    banner.setAttribute('data-cookie-banner', '');
    css(banner, {
      position: 'fixed', left: '12px', right: '12px', bottom: '12px', zIndex: '2147483000',
      maxWidth: '720px', margin: '0 auto', boxSizing: 'border-box',
      background: '#FFFFFF', color: '#1F2937', border: '1px solid #E5E7EB',
      borderRadius: '16px', boxShadow: '0 10px 30px rgba(17,24,39,.18)',
      padding: '16px', fontSize: '14px', lineHeight: '1.5',
      transition: 'transform .3s ease, opacity .3s ease',
      transform: 'translateY(110%)', opacity: '0'
    });
    var p = document.createElement('p');
    css(p, { margin: '0 0 12px' });
    p.appendChild(document.createTextNode(t.text));
    var a = document.createElement('a');
    /* На lp.fluent-fox.site своєї /cookies немає — ведемо на основний сайт. */
    a.href = DOMAIN ? 'https://fluent-fox.site/cookies.html' : '/cookies.html';
    a.textContent = t.more;
    css(a, { color: '#E8551F', textDecoration: 'underline' });
    p.appendChild(a);
    var row = document.createElement('div');
    css(row, { display: 'flex', flexWrap: 'wrap', gap: '8px', justifyContent: 'flex-end' });
    row.appendChild(button(t.decline, false, function () { setChoice('necessary'); hideBanner(); }));
    row.appendChild(button(t.accept, true, function () { setChoice('all'); hideBanner(); }));
    banner.appendChild(p);
    banner.appendChild(row);
    document.body.appendChild(banner);
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { if (banner) css(banner, { transform: 'none', opacity: '1' }); });
    });
  }

  /* ── «Налаштування cookie» у підвалі ────────────────────────────────────
     Рішення власника 21.11.2026: посилання в підвалі КОЖНОЇ сторінки знову
     відкриває плашку, щоб людина могла передумати в будь-який бік.
     Підвали народжуються в п'яти різних місцях (головна, посадкові, статті,
     лістинги блогу, лендінг на піддомені — той ще й переписує всі «#…»
     на адреси основного сайту), тому посилання додає цей файл: він стоїть
     на всіх сторінках, і нова сторінка будь-якого генератора отримає його
     сама. Сторінки, де посилання вже є в розмітці (юридичні), не чіпаємо.
     Місце — поряд із посиланням на політику конфіденційності, з тим самим
     класом; якщо його в підвалі немає — після останнього посилання рядка. */
  function addFooterLink() {
    if (document.querySelector('[data-cookie-settings]')) return;
    var foots = document.getElementsByTagName('footer');
    var f = foots[foots.length - 1];
    if (!f) return;
    var ref = null;
    var links = f.querySelectorAll('a[href*="privacy"]');
    for (var i = 0; i < links.length; i++) {
      if (!/\bunderline\b/.test(links[i].className)) { ref = links[i]; break; }
    }
    if (!ref) {
      var rows = f.querySelectorAll('.flex-wrap');
      for (var r = 0; r < rows.length && !ref; r++) {
        var as = rows[r].querySelectorAll('a[href]');
        if (as.length) ref = as[as.length - 1];
      }
    }
    var ru = (document.documentElement.lang || '').slice(0, 2) === 'ru';
    var a = document.createElement('a');
    a.href = '#';
    a.setAttribute('data-cookie-settings', '');
    a.setAttribute('data-ru', 'Настройки cookie');
    a.textContent = ru ? 'Настройки cookie' : 'Налаштування cookie';
    if (ref) {
      a.className = ref.className;
      ref.parentNode.insertBefore(a, ref.nextSibling);
    } else {
      var p = document.createElement('p');
      css(p, { margin: '12px 0 0', fontSize: '12px', textAlign: 'center' });
      a.className = 'hover:text-fox-400 transition-colors';
      p.appendChild(a);
      (f.firstElementChild || f).appendChild(p);
    }
  }

  /* Делеговано: посилання може з'явитися пізніше (додає addFooterLink, або
     воно в розмітці юридичної сторінки). */
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target.closest('[data-cookie-settings]') : null;
    if (!t) return;
    e.preventDefault();
    showBanner();
  });

  function onReady() {
    if (choice !== 'all' && choice !== 'necessary') setTimeout(showBanner, 800);
    addFooterLink();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', onReady);
  else onReady();

  window.ffConsentValue = function () { return choice; };
  window.ffConsent = setChoice;
  window.ffPixel = {
    meta: meta,
    trackLead: trackLead,
    loaded: function () { return loaded; },
    showBanner: showBanner
  };
})();
