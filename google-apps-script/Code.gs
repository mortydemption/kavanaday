// Kavana – приёмник заявок в Google таблице.
// Вставьте этот код в таблицу: Расширения → Apps Script.
// Затем: Настройки проекта → Свойства скрипта → добавьте свойство
//   SECRET = та же длинная строка, что в переменной SHEETS_WEBHOOK_SECRET на Vercel.

var SHEET_NAME = 'Заявки';
var HEADERS = ['Дата (UTC)', 'Контакт', 'Тип', 'Имя', 'Чем занимается', 'Язык',
  'Страница', 'Откуда пришёл', 'utm_source', 'utm_medium', 'utm_campaign', 'Страна', 'Статус'];

function doPost(e) {
  var out = function (obj) {
    return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
  };
  try {
    var data = JSON.parse(e.postData.contents);
    var secret = PropertiesService.getScriptProperties().getProperty('SECRET');
    if (!secret || data.secret !== secret) return out({ ok: false, error: 'auth' });

    var lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      var ss = SpreadsheetApp.getActiveSpreadsheet();
      var sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
      if (sh.getLastRow() === 0) {
        sh.appendRow(HEADERS);
        sh.setFrozenRows(1);
        sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
      }
      // повторная заявка с тем же контактом не дублируется
      var last = sh.getLastRow();
      if (last > 1) {
        var contacts = sh.getRange(2, 2, last - 1, 1).getValues();
        var norm = function (v) { return String(v).replace(/^'/, '').toLowerCase(); };
        var c = norm(data.contact);
        for (var i = 0; i < contacts.length; i++) {
          if (norm(contacts[i][0]) === c) return out({ ok: true, duplicate: true });
        }
      }
      sh.appendRow([data.created_at, data.contact, data.contact_type, data.name, data.about, data.lang,
        data.page, data.referrer, data.utm_source, data.utm_medium, data.utm_campaign, data.country, 'новая']);
    } finally {
      lock.releaseLock();
    }
    return out({ ok: true });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  }
}

// Проверка, что веб-приложение отвечает: откройте его адрес в браузере.
function doGet() {
  return ContentService.createTextOutput('Kavana waitlist: ok');
}
