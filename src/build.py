#!/usr/bin/env python3
"""Build both languages of the home, download and Mac pages with python3 src/build.py."""
import os, html, json, hashlib
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOGO = '<img src="/assets/logo-96.png" alt="" width="34" height="34">'
UNDERLINE = '<svg class="ul" viewBox="0 0 300 24" preserveAspectRatio="none" aria-hidden="true"><path d="M4 16 C 70 6, 150 4, 296 12" fill="none" stroke="#0C6B52" stroke-width="7" stroke-linecap="round"/><path d="M60 21 C 120 15, 190 14, 250 18" fill="none" stroke="#0C6B52" stroke-width="3" stroke-linecap="round" opacity=".45"/></svg>'
SPARK = '<svg class="spark" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 12 L9 6 M10 15 L17 10 M8 3 L10 1" stroke="#0C6B52" stroke-width="2.4" stroke-linecap="round"/></svg>'
COMPASS = '<svg viewBox="0 0 24 24" fill="none" stroke="#0C6B52" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5 13.5 13.5 8.5 15.5 10.5 10.5Z"/></svg>'
ICONS = [
  '<svg viewBox="0 0 24 24" fill="none" stroke="#0C6B52" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.2l2.6 5.3 5.8.85-4.2 4.1 1 5.8L12 16.5l-5.2 2.75 1-5.8-4.2-4.1 5.8-.85z"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="#0C6B52" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8.5 3v4M15.5 3v4"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="#0C6B52" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.6-5.9L4 8.5"/><path d="M4 4v4.5h4.5"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="#0C6B52" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11.5a7.5 7.5 0 0 1-11 6.6L4.5 19.5l1.4-4.1A7.5 7.5 0 1 1 20 11.5z"/><circle cx="9" cy="11.5" r=".9" fill="#0C6B52"/><circle cx="12.5" cy="11.5" r=".9" fill="#0C6B52"/><circle cx="16" cy="11.5" r=".9" fill="#0C6B52"/></svg>',
]
PERSON = '<svg viewBox="0 0 120 120" fill="none" aria-hidden="true"><circle cx="60" cy="44" r="22" fill="#d6cec2"/><path d="M18 112 C 22 82, 42 70, 60 70 C 78 70, 98 82, 102 112" fill="#d6cec2"/></svg>'

RU = dict(
  keywords="планирование, Kavana Day, три главных дела, macOS, Windows, Linux, Markdown, кавана, кева",
  lang="ru", locale="ru_RU", alt_locale="en_US", path="/", mac="/mac/", og_alt="Kavana – система, к которой хочется возвращаться", nav_label="Основная навигация", skip="Перейти к содержанию", other="/en/", other_label="EN", other_name="English",
  title="Kavana – планирование дня, недели и сезона для macOS, Windows и Linux",
  desc="Система планирования, к которой можно вернуться после паузы. Kavana Day для macOS, Windows и Linux хранит записи на твоём компьютере в файлах Markdown.",
  strip_b="Kavana Day", strip_s="Windows и Linux уже доступны в версии Preview", strip_btn="Выбрать версию",
  nav=[("#how", "Как устроено"), ("#file-over-app", "Твои записи"), ("#author", "Автор"), ("#faq", "Вопросы")], nav_btn="Скачать",
  badge="Планирование дня, недели и сезона",
  h1_pre="Система, к которой хочется ", h1_mark="возвращаться",
  lead="Kavana держит дела короткими ритмами, а намерение даёт им смысл. Пять минут утром, полчаса в неделю. Выпал на неделю – просто вернись: догонять ничего не нужно.",
  downloads="/download/", all_versions="Windows и Linux · Preview",
  cta="Скачать Kavana Day", cta_note="macOS, Windows и Linux · Без аккаунта",
  zoom="Увеличить снимок", close="Закрыть",
  screen_alt=dict(
    today="Kavana Day, экран «Сегодня». Намерение дня, предложение перенести правки и список дел.",
    day="Два из трёх главных дел выполнены. Осталось купить яблоки по дороге домой.",
    season="Экран «Сезон» с датами шести рабочих недель и началом недели отдыха.",
    restart="Экран «Перезапуск» с выбором первого действия после перерыва.",
    note="Утро следующего дня. Над планом появилась вчерашняя записка о прогулке до школы.",
  ),
  sec1_k="Как устроено", sec1_h="Новый подход к продуктивности", sec1_p="Kavana соединяет дела, цели и ритмы в одну спокойную систему. Она держит тебя в тонусе, но не наказывает за пропуски.",
  feats=[
    dict(h="Три главных дела в день", p="Отметь звёздочкой до трёх дел, на которые хочешь оставить время. Если сегодня важна только одна вещь, начни с неё.", btn="Хочу так же",
         screen="day"),
    dict(h="Сезоны по шесть недель", p="Год делится на сезоны: шесть недель работы и неделя паузы. До трёх целей с понятным результатом. Достаточно долго, чтобы сделать важное, и достаточно коротко, чтобы не потерять фокус.", btn="Спланировать сезон",
         screen="season"),
    dict(h="Мягкий возврат", p="Пропустил неделю? Оставь пустые дни как есть. Выдели десять минут, чтобы проверить договорённости, выбрать главное и сделать первый шаг.", btn="Вернуться в ритм", screen="restart"),
    dict(h="Записка себе на утро", p="Вечером оставь себе одну строку о том, где остановился. Она появится, когда ты начнёшь следующий день, даже если между записями прошла неделя.", btn="Попробовать", screen="note"),
  ],
  sec2_k="Цикл", sec2_h="Четыре шага, которые держат всё остальное",
  steps=[("Поймать", "Всё, что пришло в голову, падает во Входящие. Решать сразу не нужно."), ("Выбрать", "Раз в день разбираешь: сделать, запланировать, сохранить или отпустить."), ("Сделать", "Три главных дела. Каждое ведёт к проекту, проект к цели сезона."), ("Сверить", "Короткие ревью по ритмам правят и план, и саму систему.")],
  rhythms=[("День", "5 минут утром, 3 вечером", "Намерение, три главных, вечером строка о дне."), ("Неделя", "30 минут", "Счёт недели, хвосты, результаты на неделю."), ("Сезон", "6 недель и пауза", "До трёх целей с проверяемым результатом."), ("Год", "полдня", "Сферы жизни и то, кем хочешь стать.")],
  author_k="Автор", author_h="Метод, который я веду сам",
  quote="Я перепробовал десятки систем и бросал каждую, как только жизнь сбивала ритм. Kavana я собрал для себя: чтобы к ней хотелось возвращаться, а не стыдно было открывать после пропуска.",
  sign_name="Павел, автор Kavana", person_name="Павел", person_job="Автор методологии Kavana", sign_bio="Маркетолог и автоматизатор. Больше десяти лет строю системы для команд и для себя. Веду Kavana каждый день и рассказываю, что работает, а что нет.",
  photo_l="Здесь будет ваше фото", photo_s="assets/author.jpg, вертикальное 4:5",
  name_k="Имя", name_h="Откуда название", name_p="В иудаизме есть два слова о практике. Постоянство без намерения превращается в рутину, намерение без постоянства быстро гаснет. Kavana соединяет их.",
  keva=("קבע", "Кева", "То, что повторяется: ритмы, ритуалы, лимиты. Они держат систему, когда сил мало."),
  kavana=("כוונה", "Кавана", "Намерение: одна фраза на день, неделю и сезон. Она не даёт ритму стать пустой привычкой."),
  files_k="File over app", files_h="Твои записи останутся с тобой",
  files_p="Представь, что через пять лет ты захочешь перечитать сегодняшний день. Даже если к тому времени ты сменишь планировщик, достаточно открыть папку дневника и выбрать файл по дате.",
  files_detail="Kavana Day сохраняет записи в папке, которую ты выбираешь на своём компьютере. Каждый день – обычный текстовый файл Markdown. Его можно читать и править в другом редакторе без экспорта.",
  files_link="Стеф Анго о принципе File over app (на английском)",
  privacy_title="Твои файлы. Твоя приватность. Твоя жизнь.",
  privacy_promise="Без аккаунтов. Без телеметрии. Без отслеживания. Всегда.",
  folder="Дни", sample="В шесть закрыть ноутбук и испечь яблочный пирог с Лёвой.", sample_label="Фрагмент записи из примера",
  faq_h="Вопросы и ответы",
  faq=[
    ("Что такое Kavana?", "Метод планирования дня, недели и сезона. Kavana Day – приложение для macOS, Windows и Linux, где можно попробовать этот метод на примере одного дня и завести собственный дневник."),
    ("Чем это отличается от списка дел?", "Утром ты выбираешь, на что хочешь оставить время. Затем отмечаешь до трёх главных дел. Вечером решаешь, что перенести на завтра и с чего начать."),
    ("Нужен ли Obsidian?", "Нет. Kavana Day работает самостоятельно. Открой «Пройти обучение» → «Пример за минуту», чтобы попробовать приложение без настройки папок."),
    ("Что будет, если я выпаду из ритма?", "Начни с сегодняшнего дня. В «Перезапуске» можно проверить договорённости и выбрать одно действие. Заполнять пропуски не нужно."),
    ("Где хранятся записи?", "В локальной папке на твоём компьютере, в файлах Markdown. Их можно открыть любым текстовым редактором. Сохраняй резервную копию всей папки отдельно."),
  ],
  final_h="Начни с одного спокойного дня", final_p="Попробуй пример с готовыми делами. Когда захочешь начать свой день, создай свой дневник.",
  foot_about="Методология продуктивности, к которой хочется возвращаться.",
  foot_cols=[("Kavana", [("/#how", "Как устроено"), ("/#faq", "Вопросы"), ("/download/", "Скачать"), ("#file-over-app", "File over app")]), ("Автор", [("/#author", "Об авторе"), ("https://t.me/imrofeh", "Telegram")]), ("Язык", [("/en/", "English")])],
  copy="© 2026 Kavana",
)
EN = dict(
  keywords="daily planner, Kavana Day, priorities, macOS, Windows, Linux, Markdown, kavana, keva",
  lang="en", locale="en_US", alt_locale="ru_RU", path="/en/", mac="/mac/en/", og_alt="Kavana – a system you actually want to come back to", nav_label="Main navigation", skip="Skip to content", other="/", other_label="RU", other_name="Русский",
  title="Kavana – daily, weekly and seasonal planning for macOS, Windows and Linux",
  desc="A planning method you can return to after a break. Try Kavana Day on macOS, Windows or Linux. Keep your journal in local Markdown files.",
  strip_b="Kavana Day", strip_s="Windows and Linux previews are here", strip_btn="Choose a version",
  nav=[("#how", "How it works"), ("#file-over-app", "Your files"), ("#author", "Author"), ("#faq", "FAQ")], nav_btn="Download",
  badge="Daily, weekly and seasonal planning",
  h1_pre="A system you actually want to ", h1_mark="come back to",
  lead="Kavana keeps your work moving with short rhythms, and intention gives it meaning. Five minutes in the morning, thirty minutes a week. Missed a week? Just come back. There is nothing to catch up on.",
  downloads="/download/en/", all_versions="Windows and Linux · Preview",
  cta="Download Kavana Day", cta_note="macOS, Windows and Linux · No account required",
  zoom="Enlarge screenshot", close="Close",
  screen_alt=dict(
    today="Today in Kavana Day, with a daily intention, a suggestion to reschedule edits and a task list.",
    day="Two of three priorities are done. Picking up apples on the way home is still on the list.",
    season="Season view showing six weeks of work and the dates of the rest week.",
    restart="Restart view with a choice of first steps after a break.",
    note="The next morning, a note about walking to school appears above the daily plan.",
  ),
  sec1_k="How it works", sec1_h="A new approach to productivity", sec1_p="Kavana brings tasks, goals and rhythms into one calm system. It keeps you going without punishing you for the days you miss.",
  feats=[
    dict(h="Three main tasks a day", p="Star up to three tasks you want to make time for. If only one thing matters today, start there.", btn="I want this", screen="day"),
    dict(h="Six-week seasons", p="The year is split into seasons: six weeks of work and one week of rest. Up to three goals with a clear result. Long enough to finish something real, short enough to stay focused.", btn="Plan a season", screen="season"),
    dict(h="A gentle return", p="Missed a week? Leave those days blank. Take ten minutes to check your commitments, choose what matters and take one step.", btn="Get back on track", screen="restart"),
    dict(h="A note for tomorrow", p="Before you finish for the day, write one line about where you left off. It’ll be there the next time you start a day, even if a week goes by.", btn="Try it", screen="note"),
  ],
  sec2_k="The cycle", sec2_h="Four steps that hold everything else",
  steps=[("Capture", "Anything on your mind lands in the Inbox. No decisions yet."), ("Choose", "Once a day you sort it: do, schedule, keep, or let go."), ("Do", "Three main tasks. Each leads to a project, each project to a season goal."), ("Review", "Short reviews on a rhythm adjust the plan and the system itself.")],
  rhythms=[("Day", "5 min morning, 3 min evening", "An intention, three main tasks, one line about the day."), ("Week", "30 minutes", "Weekly score, loose ends, outcomes for next week."), ("Season", "6 weeks + rest", "Up to three goals with a result you can check."), ("Year", "half a day", "Areas of life and who you want to become.")],
  author_k="The author", author_h="A method I live by myself",
  quote="I tried dozens of systems and quit every one of them the moment life broke my rhythm. I built Kavana for myself: something you want to come back to, not something you're ashamed to open after a break.",
  sign_name="Pavel, creator of Kavana", person_name="Pavel", person_job="Creator of the Kavana method", sign_bio="Marketer and automation builder. For more than ten years I've been building systems for teams and for myself. I use Kavana every day and share what works and what doesn't.",
  photo_l="Your photo goes here", photo_s="assets/author.jpg, portrait 4:5",
  name_k="The name", name_h="Where the name comes from", name_p="Jewish tradition has two words for practice. Routine without intention turns empty, and intention without routine fades fast. Kavana brings them together.",
  keva=("קבע", "Keva", "What repeats: rhythms, rituals, limits. They hold the system up when your energy is low."),
  kavana=("כוונה", "Kavana", "Intention: one sentence for the day, the week, the season. It keeps the rhythm from becoming a hollow habit."),
  files_k="File over app", files_h="Your journal stays yours",
  files_p="Imagine wanting to read today’s entry five years from now. Even if you’ve switched planners by then, just open your journal folder and look for the date.",
  files_detail="Kavana Day saves each day as a plain Markdown file in a folder you choose on your computer. You can read and edit it in another text editor without exporting anything.",
  files_link="Read File over app by Steph Ango",
  privacy_title="Your files. Your privacy. Your life.",
  privacy_promise="No accounts. No telemetry. No tracking. Ever.",
  folder="Дни", sample="Close the laptop at six and bake an apple pie with Leo.", sample_label="Excerpt from the sample day",
  faq_h="Questions, answered",
  faq=[
    ("What is Kavana?", "A method for planning your day, week and season. Kavana Day is the app for macOS, Windows and Linux where you can try a sample day and start a journal of your own."),
    ("How is it different from a to-do list?", "Start with what you want to make time for. Pick up to three priorities. In the evening, decide what to carry over and where to start tomorrow."),
    ("Do I need Obsidian?", "No. Kavana Day runs on its own. Choose “Take the tour” → “One-minute example” to explore it without setting up a folder."),
    ("What if I miss a week?", "Start with today. Restart helps you revisit commitments and choose one action. Leave the missed days blank."),
    ("Where are my entries stored?", "In a local folder on your computer, as Markdown files. You can open them in any text editor. Keep a separate backup of the whole folder."),
  ],
  final_h="Start with one quiet day", final_p="Explore the sample day. When you’re ready, create your own journal.",
  foot_about="A productivity method you actually want to come back to.",
  foot_cols=[("Kavana", [("/en/#how", "How it works"), ("/en/#faq", "FAQ"), ("/download/en/", "Download"), ("#file-over-app", "File over app")]), ("Author", [("/en/#author", "About the author"), ("https://t.me/imrofeh", "Telegram")]), ("Language", [("/", "Русский")])],
  copy="© 2026 Kavana",
)

e = html.escape

def screenshot(kind, L):
    # The hero and priorities are two views of the same native Today screenshot.
    asset = {"day": "today", "note": "morning"}.get(kind, kind)
    path = f"assets/screens/{asset}-{L['lang']}.webp"
    loading = 'fetchpriority="high"' if kind == "today" else 'loading="lazy"'
    return (f'<div class="screen screen-{kind}">'
            f'<img src="/{path}?v={_h(path)}" width="2426" height="1790" '
            f'{loading} decoding="async" alt="{e(L["screen_alt"][kind])}"></div>')

def _h(p):
    return hashlib.md5(open(os.path.join(ROOT, p), "rb").read()).hexdigest()[:8]
ASSET_V = {"css": _h("assets/styles.css")}


BASE = "https://kavanaday.com"
# Read release metadata without writing to the signed feed.
feed = ET.parse(Path(ROOT, "updates/appcast.xml"))
item = feed.find("channel/item")
release = item.find("enclosure")
dmg = release.attrib["url"].removeprefix(BASE)
binary = Path(ROOT, dmg.lstrip("/"))
if not dmg.startswith("/updates/") or binary.stat().st_size != int(release.attrib["length"]):
    raise ValueError("Release file does not match the update feed")
sha = hashlib.sha256(binary.read_bytes()).hexdigest()
version = item.findtext("{*}shortVersionString")
build = item.findtext("{*}version")
min_os = item.findtext("{*}minimumSystemVersion").removesuffix(".0")
size = f"{binary.stat().st_size/1_000_000:.1f}"
source = "https://stephango.com/file-over-app"

MAC_RU = dict(
  files_p="Представь, что через пять лет ты захочешь перечитать сегодняшний день. Даже если к тому времени ты сменишь планировщик, достаточно открыть папку дневника в Finder и выбрать файл по дате.",
  files_detail="Kavana Day сохраняет записи в выбранной тобой папке на Mac. Каждый день – обычный текстовый файл Markdown. Его можно читать и править в другом редакторе без экспорта.",
  title="Скачать Kavana Day для Mac – дневник и планировщик",
  desc="Скачай Kavana Day для macOS. Попробуй один день без регистрации. Твои записи остаются в локальной папке на Mac в формате Markdown.",
  nav=[("/#how", "О методе"), ("#start", "Первый запуск"), ("#file-over-app", "Твои записи"), ("#faq", "Вопросы")],
  badge="Приложение для macOS", headline="Kavana Day", platform="для Mac",
  intro="Выбери, на что хочешь оставить время сегодня. Отметь до трёх главных дел, а вечером оставь себе записку на утро. Она дождётся тебя даже после паузы.",
  download="Скачать для Mac", format=f"DMG · {size.replace('.', ',')} МБ", requirements=f"macOS {min_os} или новее · Apple Silicon и Intel",
  files_hint="Записи хранятся на твоём Mac", preview="Приветственный экран Kavana Day с примером дня",
  go="Первый запуск", step_title="Попробуй один день", step_desc="Регистрация не нужна. Для знакомства хватит встроенного примера.",
  instructions=[("Установи", "Открой скачанный DMG и перетащи Kavana Day в «Программы». Если у тебя уже есть Kavana Day, сначала закрой приложение."),
                ("Открой пример", "Открой Kavana Day из «Программ» и выбери «Пройти обучение» → «Вечер и записка» → «Попробуйте в примере». Учебные записи не сохраняются."),
                ("Перейди к утру", "Оставь себе записку «Начни с третьего абзаца». Получилось найти её на следующее утро? В примере оба дня можно пройти сразу.")],
  help="На каком шаге пришлось задуматься?", feedback="Рассказать Павлу в Telegram", privacy="Личные записи присылать не нужно.",
  faq_h="Полезно знать", verify="Проверить скачанный файл", verify_text="Сравни SHA-256 образа с контрольной суммой ниже. Версия доступна в ленте обновлений приложения.", feed="Лента обновлений",
  faq=[
   ("Как начать свой дневник?", "Выбери «Создать дневник…» и укажи отдельную локальную папку вне iCloud и других сервисов синхронизации. Если у тебя уже есть дневник Kavana Day, открой его папку через ⌘O. Данные из примера временные."),
   ("Можно ли перенести записи на другой Mac?", "Да. Закрой приложение, скопируй всю папку дневника вместе с вложениями и историей, затем открой её на другом Mac через ⌘O. Отдельно храни резервную копию. Само приложение файлы не шифрует."),
   ("Что передаётся через интернет?", "Дневник работает без сети. При проверке обновлений сайт получает IP-адрес и заголовки запроса, включая версию приложения. Содержимое дневника и пути к файлам остаются на Mac. Проверку можно отключить в настройках."),
   ("Как поменять язык?", "Нажми ⌘, и выбери «Язык / Language». Интерфейс доступен на русском и английском. Текст записей и имена папок сохраняются при смене языка.")],
)
MAC_EN = dict(
  files_p="Imagine wanting to read today’s entry five years from now. Even if you’ve switched planners by then, just open your journal folder in Finder and look for the date.",
  files_detail="Kavana Day saves each day as a plain Markdown file in a folder you choose on your Mac. You can read and edit it in another text editor without exporting anything.",
  title="Download Kavana Day for Mac – daily planner and journal",
  desc="Download Kavana Day for macOS. Try a sample day without an account. Keep your journal in local Markdown files on your Mac.",
  nav=[("/en/#how", "The method"), ("#start", "Getting started"), ("#file-over-app", "Your files"), ("#faq", "FAQ")],
  badge="macOS app", headline="Kavana Day", platform="for Mac",
  intro="Decide what you want to make time for today. Pick up to three priorities and leave yourself a note for the morning. It’ll be there even if you skip a few days.",
  download="Download for Mac", format=f"DMG · {size} MB", requirements=f"macOS {min_os} or later · Apple silicon and Intel",
  files_hint="Your journal stays on your Mac", preview="Kavana Day welcome screen with a sample day",
  go="Getting started", step_title="Try a day in Kavana", step_desc="No account needed. The sample day comes with its own tasks.",
  instructions=[("Install the app", "Open the downloaded DMG and drag Kavana Day to Applications. If you already have a copy running, quit it first."),
                ("Open the example", "Open Kavana Day from Applications. Choose “Take the tour” → “Evening & letter” → “Try in the sample”. You can switch languages in Settings (⌘,)."),
                ("Look ahead", "Leave yourself a note that says “Start at paragraph three”. Can you find it the next morning? You can try both days in one sitting.")],
  help="Where did you get stuck?", feedback="Tell Pavel on Telegram", privacy="Please keep your journal entries private.",
  faq_h="Good to know", verify="Verify the download", verify_text="Compare the SHA-256 hash of the disk image with the checksum below. You can also find this version in the app’s update feed.", feed="Update feed",
  faq=[
   ("How do I start my own journal?", "Choose “Create journal…” and select a separate local folder outside iCloud and other sync services. If you already have a Kavana Day folder, open it with ⌘O. The sample day is temporary."),
   ("Can I move my entries to another Mac?", "Yes. Quit Kavana Day, copy the entire journal folder including attachments and history, then open the copy on your other Mac with ⌘O. Keep a separate backup. The app does not encrypt the files."),
   ("What does the app send over the internet?", "Your journal works offline. Update checks send your IP address and request headers including the app version to the site. Your journal and file paths stay on your Mac. You can turn checks off in Settings."),
   ("Can I switch languages?", "Press ⌘, and choose English or Russian under Язык / Language. Reopen the app to refresh the macOS menus. Your writing stays as you entered it. Folder names remain in Russian.")],
)

def files_panel(L):
    return f'''
  <section class="sec ownership" id="file-over-app"><div class="wrap">
    <div class="files-panel">
      <div><span class="kicker" lang="en">File over app</span>
        <h2>{e(L["files_h"])}</h2><p>{e(L["files_p"])}</p><p>{e(L["files_detail"])}</p>
        <a class="text-link" href="{source}" hreflang="en">{e(L["files_link"])} <span aria-hidden="true">↗</span></a>
      </div>
      <div>
        <figure class="file-card"><figcaption><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" aria-hidden="true"><path d="M3 6a2 2 0 0 1 2-2h5l3 3h6a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/></svg>{e(L["folder"])} <span>/</span> 2026-12-14.md</figcaption>
          <p>{e(L["sample"])}</p><small>{e(L["sample_label"])}</small>
        </figure>
        <div class="app-privacy" id="privacy">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><rect x="4" y="10" width="16" height="12" rx="3"/><path d="M7 10V7a5 5 0 0 1 10 0v3m-5 5v2"/></svg>
          <h3>{e(L["privacy_title"])}</h3>
          <p>{e(L["privacy_promise"])}</p>
        </div>
      </div>
    </div>
  </div></section>'''

updates = Path(ROOT, "updates")
desktop = json.loads((updates / "desktop.json").read_text())
desktop_version = desktop["version"]
packages = {}
sums = {name: digest for digest, name in (line.split() for line in (updates / "SHA256SUMS").read_text().splitlines())}
for fmt, target, suffix in [
    ("exe", "windows-x86_64-nsis", "Windows-x64-Setup.exe"),
    ("deb", "linux-x86_64-deb", "Linux-amd64.deb"),
    ("appimage", "linux-x86_64-appimage", "Linux-x86_64.AppImage"),
]:
    entry = desktop["platforms"][target]
    filename = f"Kavana-Day-{desktop_version}-{suffix}"
    path = updates / filename
    if (entry["url"] != BASE + "/updates/" + filename
        or hashlib.sha256(path.read_bytes()).hexdigest() != sums[filename]
        or not entry["signature"] or entry["signature"] != (updates / (filename + ".sig")).read_text().strip()):
        raise ValueError(f"Check desktop release files for {target}")
    packages[fmt] = dict(url=entry["url"], path="/updates/" + filename, name=filename,
                         mb=f"{path.stat().st_size / 1_000_000:.1f}", digest=sums[filename])


def downloads_page(L):
    ru = L["lang"] == "ru"
    other = EN if ru else RU

    def tr(r, en):
        return r if ru else en

    D = dict(L, path=L["downloads"], other=other["downloads"], home=L["path"],
        title=tr("Скачать Kavana Day для macOS, Windows и Linux", "Download Kavana Day for macOS, Windows and Linux"),
        desc=tr("Установщики Kavana Day для Mac, Windows x64 и Linux x86_64. Скачай приложение, проверь файл и попробуй день без регистрации.",
                "Get Kavana Day for Mac, Windows x64 or Linux x86_64. Verify the download and try a sample day without an account."),
        nav=[(L["path"]+"#how", tr("О методе", "The method")), ("#platforms", tr("Версии", "Versions")),
             ("#verify", tr("Проверка", "Verification")), ("#faq", tr("Вопросы", "FAQ"))],
        foot_cols=L["foot_cols"][:-1]+[(L["foot_cols"][-1][0], [(other["downloads"], L["other_name"])])],
        faq=[
            (tr("Как попробовать Kavana Day?", "How do I try Kavana Day?"),
             tr("На Windows и Linux нажми F1 и выбери «Пример за минуту». На Mac открой «Пройти обучение». Попробуй выбрать три главных дела. Изменения в примере не попадут в твой дневник.",
                "On Windows or Linux, press F1 and choose “One-minute example”. On Mac, choose “Take the tour”. Try picking three priorities. Changes in the sample stay out of your journal.")),
            (tr("Как установить версию для Linux?", "How do I install Kavana Day on Linux?"),
             tr("Для Ubuntu и Debian открой DEB в установщике пакетов. Для AppImage разреши запуск файла в его свойствах и открой его из папки, в которую можешь записывать файлы. Сборки рассчитаны на Ubuntu 22.04 x86_64. В других дистрибутивах могут понадобиться дополнительные библиотеки.",
                "On Ubuntu or Debian, open the DEB in your package installer. For AppImage, allow execution in the file’s properties and run it from a writable folder. These builds target Ubuntu 22.04 x86_64. Other distributions may need additional libraries.")),
            (tr("Можно ли открыть дневник с другого компьютера?", "Can I use my existing journal?"),
             tr("Закрой Kavana Day и сделай резервную копию всей папки дневника, включая историю и вложения. В Preview сначала открой копию. Не редактируй одну папку на двух устройствах одновременно. Встроенной синхронизации нет.",
                "Quit Kavana Day and back up the entire journal folder, including history and attachments. Try Preview with a copy first. Use one device at a time. There is no built-in sync.")),
            (tr("Что означает Preview?", "What does Preview mean?"),
             tr("Это предварительные версии для Windows и Linux. В них ещё могут встречаться ошибки. Проверку обновлений можно отключить в настройках. Дневник хранится локально, приложение не собирает телеметрию.",
                "Windows and Linux builds are early releases and may contain bugs. You can turn off update checks in Settings. Your journal stays local and the app collects no telemetry.")),
        ])
    icon = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>'

    def button(label, path, mb):
        weight = mb.replace(".", ",") + " МБ" if ru else mb + " MB"
        return f'<a class="btn" download href="{e(path)}" aria-label="{D["nav_btn"]} {label} · {weight}">{icon}{label}<span>{weight}</span></a>'

    def package(key, label):
        f = packages[key]
        return button(label, f["path"], f["mb"])

    verify = "".join(f'<p><b>{e(f["name"])}</b> · <a class="text-link" href="{e(f["path"])}.sig" download>{tr("Подпись", "Signature")}</a></p><code class="checksum">{f["digest"]}</code>' for f in packages.values())
    return header(D) + f'''
  <section class="platforms wrap" id="platforms">
    <div class="sec-head">
      <h1>{tr("Скачать Kavana Day", "Download Kavana Day")}</h1>
      <p>{tr("Выбери свою систему и начни с примера. Регистрация не нужна.", "Choose your platform and try a sample day. No account needed.")}</p>
    </div>
    <div class="releases">
      <article id="macos">
        <div><h2>macOS <small>{version}</small></h2>
          <p>{e((MAC_RU if ru else MAC_EN)["requirements"])}</p>
          <a class="text-link" href="{L["mac"]}">{tr("Как установить на Mac", "Mac installation guide")} ↗</a></div>
        <div class="binaries">{button("DMG", dmg, size)}</div>
      </article>
      <article id="windows">
        <div><h2>Windows <small>{desktop_version} Preview</small></h2>
          <p>x64 · {tr("Требуется WebView2", "Requires WebView2")}</p>
          <p>{tr("Установщик без подписи Authenticode.", "This installer has no Authenticode signature.")} <a class="text-link" href="#verify">{tr("Проверить файл", "Verify file")} ↓</a></p></div>
        <div class="binaries">{package("exe", "EXE")}</div>
      </article>
      <article id="linux">
        <div><h2>Linux <small>{desktop_version} Preview</small></h2>
          <p>x86_64 · {tr("DEB для Ubuntu и Debian или отдельный файл AppImage.", "DEB for Ubuntu and Debian or a standalone AppImage.")}</p></div>
        <div class="binaries">{package("deb", "DEB")}{package("appimage", "AppImage")}</div>
      </article>
    </div>
    <details class="release-check">
      <summary>{tr("Проверить файлы и подписи", "Verify downloads and signatures")}</summary>
      <p id="verify">{tr("В папке загрузок вычисли SHA-256 и сравни с суммой своего файла. Если значения отличаются, не запускай установщик.", "In your downloads folder, calculate SHA-256 and compare it with your file’s checksum. If they differ, do not run the installer.")}</p>
      <code class="checksum">Windows · PowerShell<br>Get-FileHash .&#92;{packages["exe"]["name"]} -Algorithm SHA256<br><br>Linux<br>sha256sum {packages["deb"]["name"]}<br>sha256sum {packages["appimage"]["name"]}<br><br>macOS<br>shasum -a 256 {binary.name}</code>
      <p><b>{binary.name}</b> · <a class="text-link" href="/updates/appcast.xml">Sparkle</a></p><code class="checksum">{sha}</code>
      {verify}
      <p>Windows / Linux · <a class="text-link" href="/updates/SHA256SUMS" download="SHA256SUMS">SHA256SUMS</a> · <a class="text-link" href="/updates/desktop.json">{tr("Лента обновлений", "Update feed")}</a></p>
    </details>
  </section>
  <section class="sec" style="padding-top:0"><div class="wrap faq" id="faq"><h2>{tr("Первый запуск", "Getting started")}</h2><div>{questions(D)}</div></div></section>
{files_panel(D)}
''' + footer(D)


def mac_page(L):
    ru = L["lang"] == "ru"
    other = EN if ru else RU
    M = dict(L, **(MAC_RU if ru else MAC_EN))
    M.update(path=L["mac"], other=other["mac"], home=L["path"],
             foot_cols=L["foot_cols"][:-1] + [(L["foot_cols"][-1][0], [(other["mac"], L["other_name"])])])
    steps = "".join(f'<li class="step"><em>{i}</em><h3>{e(h)}</h3><p>{e(t)}</p></li>' for i,(h,t) in enumerate(M["instructions"],1))
    verify = f'''<details><summary>{e(M["verify"])}</summary><p>{e(M["verify_text"])}</p>
      <p>Kavana Day {version} ({build}) · <a class="text-link" href="/updates/appcast.xml">{e(M["feed"])}</a></p>
      <code class="checksum">{sha}</code></details>'''
    return header(M, True) + f'''
  <section class="mac-hero" id="download"><div class="wrap">
    <div class="mac-copy">
      <div class="badge"><i>{COMPASS}</i>{e(M["badge"])} · {version}</div>
      <h1>{e(M["headline"])}<br><span class="mark">{e(M["platform"])}{UNDERLINE}</span></h1>
      <p class="lead">{e(M["intro"])}</p>
      <a class="btn download" download href="{dmg}"><svg viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="2" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>{e(M["download"])}</a>
      <small>{e(M["requirements"])}<br>{e(M["format"])}</small>
      <a class="text-link other-platforms" href="{L["downloads"]}#windows">{e(L["all_versions"])} ↗</a>
      <a class="text-link" href="#file-over-app">{e(M["files_hint"])} <span aria-hidden="true">↓</span></a>
    </div>
    <div class="window"><div aria-hidden="true"><i></i><i></i><i></i></div><img fetchpriority="high" width="900" height="664" src="/assets/welcome-{L['lang']}.png?v={_h('assets/welcome-' + L['lang'] + '.png')}" alt="{e(M['preview'])}"></div>
  </div></section>
  <section id="start" class="sec start"><div class="wrap">
    <div class="sec-head"><span class="kicker">{e(M["go"])}</span><h2>{e(M["step_title"])}</h2><p>{e(M["step_desc"])}</p></div>
    <ol class="cycle">{steps}</ol>
    <div class="feedback"><b>{e(M["help"])}</b> <a class="text-link" href="https://t.me/imrofeh">{e(M["feedback"])} ↗</a><small>{e(M["privacy"])}</small></div>
  </div></section>
{files_panel(M)}
  <section class="sec mac-faq" id="faq"><div class="wrap faq"><h2>{e(M["faq_h"])}</h2><div>{questions(M)}{verify}</div></div></section>
''' + footer(M)

def ldjson(L):
    base = "https://kavanaday.com"
    url = base + L["path"]
    graph = [
        {"@type": "Organization", "@id": base + "/#org", "name": "Kavana", "url": base + "/", "logo": base + "/assets/logo-512.png",
         "founder": {"@id": base + "/#author"}},
        {"@type": "Person", "@id": base + "/#author", "name": L["person_name"], "jobTitle": L["person_job"], "image": base + "/assets/author.jpg",
         "worksFor": {"@id": base + "/#org"}},
        {"@type": "WebSite", "@id": base + "/#website", "url": base + "/", "name": "Kavana", "inLanguage": ["ru", "en"], "publisher": {"@id": base + "/#org"}},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": L["title"], "description": L["desc"], "inLanguage": L["lang"],
         "isPartOf": {"@id": base + "/#website"}, "about": {"@id": url + "#method"}, "author": {"@id": base + "/#author"},
         "primaryImageOfPage": base + "/assets/og-" + L["lang"] + ".png"},
        {"@type": "CreativeWork", "@id": url + "#method", "name": "Kavana", "description": L["desc"], "inLanguage": L["lang"],
         "creator": {"@id": base + "/#author"}, "keywords": L["keywords"]},
        {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": L["lang"], "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]},
    ]
    if L["path"] == L["mac"]:
        graph[3]["about"] = {"@id": url + "#app"}
        graph[4] = {"@type": "SoftwareApplication", "@id": url + "#app", "name": "Kavana Day",
                    "operatingSystem": f"macOS {min_os}+", "applicationCategory": "ProductivityApplication",
                    "author": {"@id": base + "/#author"}, "url": url, "description": L["desc"],
                    "softwareVersion": version, "downloadUrl": base + dmg, "inLanguage": ["ru","en"],
                    "screenshot": base + "/assets/welcome-" + L["lang"] + ".png"}
    if L["path"] == L["downloads"]:
        graph[3]["about"] = [{"@id": url + "#" + system} for system in ("macos", "windows", "linux")]
        graph.pop(4)
        for system, os_name, ver, link in [
            ("macos", f"macOS {min_os}+", version, BASE + dmg),
            ("windows", "Windows x64", desktop_version, packages["exe"]["url"]),
            ("linux", "Linux x86_64", desktop_version, [packages[k]["url"] for k in ("deb", "appimage")]),
        ]:
            graph.append({"@type":"SoftwareApplication", "@id":url + "#" + system, "name":"Kavana Day",
                          "operatingSystem":os_name, "applicationCategory":"ProductivityApplication",
                          "softwareVersion":ver, "downloadUrl":link, "inLanguage":["ru", "en"]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")

def header(L, is_mac=False):
    nav = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in L["nav"])
    ru, en = (RU["mac"], EN["mac"]) if is_mac else ("/", "/en/")
    is_download = L["path"] == L["downloads"]
    if is_download:
        ru, en = RU["downloads"], EN["downloads"]
    target = dmg if is_mac else ("#platforms" if is_download else L["downloads"])
    download_attr = " download" if is_mac else ""
    strip = "" if is_mac or is_download else f'''<div class="strip"><div class="wrap"><b>{e(L["strip_b"])}</b><span>{e(L["strip_s"])}</span><a class="btn light sm" href="{L["downloads"]}">{e(L["strip_btn"])}</a></div></div>
'''
    return f'''<!doctype html>
<html lang="{L["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(L["title"])}</title>
<!-- Сгенерировано src/build.py. Правьте тексты там. -->
<meta name="description" content="{e(L["desc"])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="{e(L["person_name"])}">
<link rel="canonical" href="{BASE}{L["path"]}">
<link rel="alternate" hreflang="ru" href="{BASE}{ru}">
<link rel="alternate" hreflang="en" href="{BASE}{en}">
<link rel="alternate" hreflang="x-default" href="{BASE}{ru}">
<meta property="og:site_name" content="Kavana">
<meta property="og:title" content="{e(L["title"])}">
<meta property="og:description" content="{e(L["desc"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{L["path"]}">
<meta property="og:locale" content="{L["locale"]}">
<meta property="og:locale:alternate" content="{L["alt_locale"]}">
<meta property="og:image" content="{BASE}/assets/og-{L["lang"]}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(L["og_alt"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(L["title"])}">
<meta name="twitter:description" content="{e(L["desc"])}">
<meta name="twitter:image" content="{BASE}/assets/og-{L["lang"]}.png">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&display=swap">
<script type="application/ld+json">{ldjson(L)}</script>
<link rel="stylesheet" href="/assets/styles.css?v={ASSET_V["css"]}">
</head>
<body>
<a class="skip" href="#main">{e(L["skip"])}</a>
{strip}<header class="nav"><div class="wrap">
  <a class="logo" href="{L.get("home", L["path"])}">{LOGO}Kavana</a>
  <nav class="links" aria-label="{e(L["nav_label"])}">{nav}</nav>
  <div class="nav-right"><a class="lang" href="{L["other"]}">{L["other_label"]}</a><a class="btn sm" href="{target}"{download_attr}>{e(L["nav_btn"])}</a></div>
</div></header>

<main id="main">
'''

def footer(L):
    cols = "".join('<div><h4>' + e(h) + '</h4><ul>' + "".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in items) + '</ul></div>' for h, items in L["foot_cols"])
    return f'''</main>

<footer><div class="wrap">
  <div class="foot"><div><a class="logo" href="{L.get("home", L["path"])}">{LOGO}Kavana</a><p class="about">{e(L["foot_about"])}</p></div>{cols}</div>
  <div class="copy"><span>{e(L["copy"])}</span><a href="{L["other"]}">{e(L["other_name"])}</a></div>
</div></footer>
</body>
</html>
'''

def questions(L):
    return "".join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(ans)}</p></details>' for i, (q, ans) in enumerate(L["faq"]))

def page(L):
    feats = ""
    for i, f in enumerate(L["feats"]):
        feats += f'''
      <div class="feature{" flip" if i % 2 else ""}">
        <div class="f-text"><div class="ficon">{ICONS[i]}</div><h3>{e(f["h"])}</h3><p>{e(f["p"])}</p><a class="btn sm" href="{L["downloads"]}">{e(f["btn"])}</a></div>
        <div class="f-card">{screenshot(f["screen"], L)}</div>
      </div>'''
    steps = "".join(f'<div class="step"><em>{i+1}</em><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (h, p) in enumerate(L["steps"]))
    rhythms = "".join(f'<div class="rhythm"><b>{e(h)}</b><span>{e(t)}</span><p>{e(p)}</p></div>' for h, t, p in L["rhythms"])
    return header(L) + f'''
  <section class="hero"><div class="wrap">
    <div class="badge"><i>{COMPASS}</i>{e(L["badge"])}</div>
    <h1>{e(L["h1_pre"])}<span class="mark">{e(L["h1_mark"])}{UNDERLINE}</span></h1>
    <p class="lead">{e(L["lead"])}</p>
    <a class="btn" href="{L["downloads"]}">{e(L["cta"])}</a>
    <p class="note">{e(L["cta_note"])} · <a class="text-link" href="#file-over-app">File over app ↓</a></p>
    <div class="showcase">{screenshot("today", L)}</div>
  </div></section>

  <section class="sec" id="how"><div class="wrap">
    <div class="sec-head"><span class="kicker">{e(L["sec1_k"])}</span><h2>{e(L["sec1_h"])}</h2><p>{e(L["sec1_p"])}</p></div>{feats}
  </div></section>

  <section class="sec" style="padding-top:0"><div class="wrap">
    <div class="sec-head"><span class="kicker">{e(L["sec2_k"])}</span><h2>{e(L["sec2_h"])}</h2></div>
    <div class="cycle">{steps}</div>
    <div class="rhythms">{rhythms}</div>
  </div></section>

  <section class="sec" id="author" style="background:var(--soft)"><div class="wrap">
    <div class="sec-head"><span class="kicker">{e(L["author_k"])}</span><h2>{e(L["author_h"])}</h2></div>
    <div class="author">
      <div class="photo">
        <div class="ph">{PERSON}<b>{e(L["photo_l"])}</b><small>{e(L["photo_s"])}</small></div>
        <img src="/assets/author.jpg" alt="{e(L["sign_name"])}" width="960" height="1200" loading="lazy" decoding="async" style="position:absolute;inset:0" onerror="this.remove()">
      </div>
      <figure style="margin:0">
        <blockquote class="quote">{e(L["quote"])}</blockquote>
        <figcaption class="sign"><b>{e(L["sign_name"])}</b><p>{e(L["sign_bio"])}</p></figcaption>
      </figure>
    </div>
  </div></section>

  <section class="sec"><div class="wrap">
    <div class="sec-head"><span class="kicker">{e(L["name_k"])}</span><h2>{e(L["name_h"])}</h2><p>{e(L["name_p"])}</p></div>
    <div class="name">
      <div class="word keva"><div class="he">{L["keva"][0]}</div><h3>{e(L["keva"][1])}</h3><p>{e(L["keva"][2])}</p></div>
      <div class="word kavana"><div class="he">{L["kavana"][0]}</div><h3>{e(L["kavana"][1])}</h3><p>{e(L["kavana"][2])}</p></div>
    </div>
  </div></section>

{files_panel(L)}
  <section class="sec" id="faq" style="padding-top:0"><div class="wrap faq">
    <h2>{e(L["faq_h"])}</h2>
    <div>{questions(L)}</div>
  </div></section>

  <section class="sec final" style="padding-top:0"><div class="wrap">
    <h2>{e(L["final_h"])}</h2><p>{e(L["final_p"])}</p><a class="btn" href="{L["downloads"]}">{e(L["cta"])}</a>
  </div></section>
  <dialog class="screen-viewer" aria-label="Kavana Day" data-zoom="{e(L["zoom"])}">
    <div class="screen-toolbar"><b>Kavana Day</b><button class="btn" type="button" autofocus>{e(L["close"])} ×</button></div>
    <div class="screen-viewport"></div>
  </dialog>
  <script src="/assets/screens.js?v={_h('assets/screens.js')}" defer></script>
''' + footer(L)

if __name__ == "__main__":
    for L in (RU, EN):
        for url, render in ((L["path"], page), (L["mac"], mac_page), (L["downloads"], downloads_page)):
            path = Path(ROOT, url.strip("/"), "index.html")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(render(L), encoding="utf-8")
            print("wrote", path.relative_to(ROOT))
