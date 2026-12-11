// Kavana – форма листа ожидания
(function () {
  var form = document.getElementById('waitlist');
  if (!form) return;
  var lang = form.getAttribute('data-lang') || 'ru';
  var T = window.KAVANA_T || {
    need: 'Укажи email или Telegram.', sending: 'Отправляем…', fail: 'Не получилось отправить.', doneTitle: 'Ты в списке', doneText: 'Спасибо!'
  };

  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var TG = /^(@|https?:\/\/t\.me\/)?[A-Za-z][A-Za-z0-9_]{4,31}$/;
  var msg = form.querySelector('.form-msg');
  var btn = form.querySelector('button[type=submit]');
  var contact = form.elements.contact;

  function params() {
    var p = new URLSearchParams(location.search);
    return ['utm_source', 'utm_medium', 'utm_campaign'].reduce(function (o, k) {
      if (p.get(k)) o[k] = p.get(k).slice(0, 80);
      return o;
    }, {});
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var c = contact.value.trim();
    if (!EMAIL.test(c) && !TG.test(c)) {
      contact.setAttribute('aria-invalid', 'true');
      msg.className = 'form-msg err';
      msg.textContent = T.need;
      contact.focus();
      return;
    }
    contact.removeAttribute('aria-invalid');
    msg.className = 'form-msg';
    msg.textContent = T.sending;
    btn.disabled = true;

    var body = Object.assign({
      name: form.elements.name.value.trim(),
      contact: c,
      about: form.elements.about.value.trim(),
      website: form.elements.website.value,
      lang: lang,
      page: location.pathname,
      referrer: document.referrer || ''
    }, params());

    fetch('/api/waitlist', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok || !j.ok) throw new Error(j.error || 'fail');
      });
    }).then(function () {
      form.innerHTML = '<div class="done"><h3></h3><p></p></div>';
      form.querySelector('h3').textContent = T.doneTitle;
      form.querySelector('p').textContent = T.doneText;
    }).catch(function () {
      msg.className = 'form-msg err';
      msg.textContent = T.fail;
      btn.disabled = false;
    });
  });
})();
