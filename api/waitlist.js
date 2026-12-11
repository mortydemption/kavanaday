// Kavana – приём заявок листа ожидания (Vercel Serverless Function, Node 18+).
// Пишет заявку в Google таблицу через веб-приложение Apps Script
// и (по желанию) шлёт уведомление в Telegram.
//
// Переменные окружения (Vercel → Project → Settings → Environment Variables):
//   SHEETS_WEBHOOK_URL     – адрес веб-приложения Apps Script (обязательно)
//   SHEETS_WEBHOOK_SECRET  – общий секрет, тот же, что в Apps Script (обязательно)
//   TELEGRAM_BOT_TOKEN     – токен бота от @BotFather (необязательно)
//   TELEGRAM_CHAT_ID       – ваш chat id для уведомлений (необязательно)

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const TG = /^(@|https?:\/\/t\.me\/)?[A-Za-z][A-Za-z0-9_]{4,31}$/;

function clean(v, max, keepAt) {
  if (typeof v !== 'string') return '';
  // убираем управляющие символы и не даём таблице принять текст за формулу
  let s = v.replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max);
  if ((keepAt ? /^[=+\-]/ : /^[=+\-@]/).test(s)) s = "'" + s;
  return s;
}

function readBody(req) {
  if (req.body && typeof req.body === 'object') return Promise.resolve(req.body);
  if (typeof req.body === 'string') {
    try { return Promise.resolve(JSON.parse(req.body)); } catch (e) { return Promise.resolve({}); }
  }
  return new Promise((resolve) => {
    let data = '';
    req.on('data', (c) => { data += c; if (data.length > 10000) req.destroy(); });
    req.on('end', () => { try { resolve(JSON.parse(data || '{}')); } catch (e) { resolve({}); } });
    req.on('error', () => resolve({}));
  });
}

function send(res, status, obj) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.end(JSON.stringify(obj));
}

async function notifyTelegram(row) {
  const token = process.env.TELEGRAM_BOT_TOKEN;
  const chat = process.env.TELEGRAM_CHAT_ID;
  if (!token || !chat) return;
  const text = [
    'Новая заявка Kavana',
    'Контакт: ' + row.contact,
    row.name ? 'Имя: ' + row.name : '',
    row.about ? 'Чем занимается: ' + row.about : '',
    'Язык: ' + row.lang + (row.utm_source ? ' · ' + row.utm_source : '')
  ].filter(Boolean).join('\n');
  try {
    await fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chat_id: chat, text, disable_web_page_preview: true })
    });
  } catch (e) {
    console.error('telegram notify failed', e && e.message);
  }
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return send(res, 405, { ok: false, error: 'method' });
  }
  const b = await readBody(req);

  // ловушка для ботов: настоящие люди это поле не видят
  if (b.website) return send(res, 200, { ok: true });

  const contactRaw = typeof b.contact === 'string' ? b.contact.trim() : '';
  if (!EMAIL.test(contactRaw) && !TG.test(contactRaw)) {
    return send(res, 400, { ok: false, error: 'contact' });
  }

  const row = {
    secret: process.env.SHEETS_WEBHOOK_SECRET || '',
    created_at: new Date().toISOString(),
    contact: clean(contactRaw, 120, true),
    contact_type: EMAIL.test(contactRaw) ? 'email' : 'telegram',
    name: clean(b.name, 80),
    about: clean(b.about, 160),
    lang: b.lang === 'en' ? 'en' : 'ru',
    page: clean(b.page, 60),
    referrer: clean(b.referrer, 200),
    utm_source: clean(b.utm_source, 80),
    utm_medium: clean(b.utm_medium, 80),
    utm_campaign: clean(b.utm_campaign, 80),
    country: clean(req.headers['x-vercel-ip-country'] || '', 8)
  };

  const url = process.env.SHEETS_WEBHOOK_URL;
  if (!url || !row.secret) {
    console.error('SHEETS_WEBHOOK_URL or SHEETS_WEBHOOK_SECRET is not set');
    return send(res, 500, { ok: false, error: 'config' });
  }

  try {
    const r = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(row),
      redirect: 'follow'
    });
    const text = await r.text();
    let j = {};
    try { j = JSON.parse(text); } catch (e) { /* Apps Script иногда отдаёт HTML при ошибке */ }
    if (!r.ok || !j.ok) {
      console.error('sheets error', r.status, text.slice(0, 300));
      return send(res, 502, { ok: false, error: 'store' });
    }
  } catch (e) {
    console.error('sheets request failed', e && e.message);
    return send(res, 502, { ok: false, error: 'store' });
  }

  await notifyTelegram(row);
  return send(res, 200, { ok: true });
};
