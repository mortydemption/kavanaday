#!/usr/bin/env python3
"""Собирает index.html (RU) и en/index.html (EN) из одного шаблона.
Запуск из папки сайта: python3 src/build.py
Все тексты лежат в словарях RU и EN ниже. Это черновик: после манифеста меняем здесь и пересобираем."""
import os, html, json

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
  keywords="методология продуктивности, планирование, ритмы, сезоны, три главных дела, Obsidian, кавана, кева",
  lang="ru", locale="ru_RU", alt_locale="en_US", path="/", og_alt="Kavana – система, к которой хочется возвращаться", nav_label="Основная навигация", skip="Перейти к содержанию", other="/en/", other_label="EN", other_name="English",
  title="Kavana – методология продуктивности: ритмы, сезоны и три главных дела",
  desc="Kavana – методология продуктивности, где короткие ритмы держат дела, а намерение даёт им смысл. Запишитесь в лист ожидания.",
  strip_b="Лист ожидания открыт", strip_s="первые получат ранний доступ к Kavana", strip_btn="Записаться",
  nav=[("#how", "Как устроено"), ("#author", "Автор"), ("#faq", "Вопросы")], nav_btn="В лист ожидания",
  badge="Новая методология продуктивности · скоро",
  h1_pre="Система, к которой хочется ", h1_mark="возвращаться",
  lead="Kavana держит дела короткими ритмами, а намерение даёт им смысл. Пять минут утром, полчаса в неделю. Выпал на неделю – просто вернись: догонять ничего не нужно.",
  cta="Записаться в лист ожидания", cta_note="Бесплатно · ранний доступ · без спама",
  app=dict(side=[("Сегодня", "3"), ("Входящие", "7"), ("Неделя", ""), ("Сезон", ""), ("Проекты", "4"), ("Ревью", "")],
           date="Четверг, 18 марта", greet="Доброе утро", intent_l="Кавана дня", intent="Сделать главное спокойно, без спешки",
           tasks=[("Написать первый абзац манифеста", True, True), ("Созвон с командой в 14:00", False, True), ("Собрать страницу ожидания", False, True), ("Ответить на письма", False, False)],
           s1=("2 из 3", "главных дел сделано"), s2=("78%", "счёт недели"), s3="Сезон 1 · неделя 4 из 6"),
  sec1_k="Как устроено", sec1_h="Новый подход к продуктивности", sec1_p="Kavana соединяет дела, цели и ритмы в одну спокойную систему. Она держит тебя в тонусе, но не наказывает за пропуски.",
  feats=[
    dict(h="Три главных дела в день", p="Каждое утро выбираешь три дела, которые правда двигают тебя вперёд. Четвёртую звезду Kavana не даст: сначала закрой или отпусти одно из трёх.", btn="Хочу так же",
         mock="day"),
    dict(h="Сезоны по шесть недель", p="Год делится на сезоны: шесть недель работы и неделя паузы. До трёх целей с понятным результатом. Достаточно долго, чтобы сделать важное, и достаточно коротко, чтобы не потерять фокус.", btn="Спланировать сезон",
         mock="season"),
    dict(h="Мягкий возврат", p="Жизнь случается. Если выпал из ритма, перезапуск займёт десять минут. Старое само уходит в архив, а ты продолжаешь с сегодняшнего дня, без долгов и чувства вины.", btn="Вернуться в ритм",
         mock="restart"),
    dict(h="AI как напарник", p="AI помогает разобрать Входящие и проводит ревью в диалоге: подсказывает, что застряло, и что стоит отпустить. Решаешь ты, а без AI система тоже работает.", btn="Попробовать первым",
         mock="ai"),
  ],
  m_day=dict(t="Сегодня", s="Три главных уже выбраны", rows=[("Манифест: первый абзац", True), ("Страница ожидания", True), ("Ревью недели", True), ("Купить домен", False)], toast="Четвёртую звезду нельзя. Закрой или отпусти одно из главных."),
  m_season=dict(t="Сезон 1", s="Неделя 4 из 6 · пауза через 2 недели", goals=[("Запустить лист ожидания", "100 заявок", 64), ("Написать манифест", "готовый текст", 40), ("Ритм каждый день", "5 из 7 дней", 80)]),
  m_restart=dict(t="Перезапуск за 10 минут", s="Последняя запись 12 дней назад, ничего страшного", rows=[("Входящие старше трёх недель", "ушли в архив сами", True), ("Что сейчас важнее всего?", "одна фраза", True), ("Три главных на сегодня", "выбрать", False)]),
  m_ai=dict(me="Разбери мои Входящие", ai="Во Входящих 9 записей. Два дела перенесены дважды, предлагаю разбить их на шаги. Три заметки можно сохранить как знания.", chips=["Разбить", "Отпустить", "В проект"]),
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
  join_k="Лист ожидания", join_h="Будь среди первых", join_p="Kavana сейчас в работе. Оставь контакт, и я напишу, когда откроется доступ.",
  pass_h="Ранний доступ", pass_items=["Хранилище Kavana для Obsidian раньше всех", "Манифест и заметки о том, как собирается система", "Прямая связь с автором", "Возможность повлиять на то, какой станет Kavana"],
  form_h="Записаться", form_p="Нужен только email или Telegram.",
  f_name="Имя", f_opt="(необязательно)", f_contact="Email или Telegram", f_contact_ph="you@mail.com или @username", f_about="Чем занимаешься", f_about_ph="Например, дизайнер, учусь, своё дело", f_hp="Не заполняйте",
  f_btn="Записаться", f_note="Только письмо о запуске и важные новости. Без спама.",
  faq_h="Вопросы и ответы",
  faq=[
    ("Что такое Kavana?", "Методология продуктивности: короткие ритмы дня, недели и сезона, три главных дела в день и намерение, которое даёт этому смысл. Сначала она выйдет как готовое хранилище для Obsidian, потом как шаблон для Notion и своё приложение."),
    ("Чем это отличается от списка дел?", "Список дел копит задачи. Kavana помогает решить, что из них правда важно сейчас, связывает дела с целями сезона и регулярно возвращает тебя к главному."),
    ("Нужно ли уметь пользоваться Obsidian?", "Нет. Хранилище открывается готовым: главный экран, подсказки и первые шаги уже внутри. Если Obsidian не твой инструмент, дождись версии для Notion."),
    ("Что будет, если я выпаду из ритма?", "Ничего страшного. Перезапуск за десять минут, старое само уходит в архив. Kavana сделана для тех, кто уже бросал системы."),
    ("Это ещё одна обёртка над AI?", "Нет. Система работает и без AI. AI здесь напарник: помогает разобрать Входящие и провести ревью, но решения остаются за тобой."),
    ("Сколько это будет стоить?", "Цену объявим ближе к запуску. Участники листа ожидания узнают её первыми и получат ранний доступ."),
  ],
  final_h="Начни с одного спокойного дня", final_p="Запишись в лист ожидания, и я напишу, когда Kavana будет готова.",
  foot_about="Методология продуктивности, к которой хочется возвращаться.",
  foot_cols=[("Kavana", [("#how", "Как устроено"), ("#faq", "Вопросы"), ("#join", "Лист ожидания")]), ("Автор", [("#author", "Об авторе")]), ("Язык", [("/en/", "English")])],
  copy="© 2026 Kavana",
  js=dict(need="Укажи email или Telegram, например you@mail.com или @username.", sending="Отправляем…", fail="Не получилось отправить. Попробуй ещё раз через минуту.", doneTitle="Ты в списке", doneText="Спасибо! Напишу, когда откроется доступ."),
)

EN = dict(
  keywords="productivity method, planning, rhythms, six-week seasons, three main tasks, Obsidian, kavana, keva",
  lang="en", locale="en_US", alt_locale="ru_RU", path="/en/", og_alt="Kavana – a system you actually want to come back to", nav_label="Main navigation", skip="Skip to content", other="/", other_label="RU", other_name="Русский",
  title="Kavana – a productivity method of rhythms, seasons and three main tasks",
  desc="Kavana is a productivity method where short rhythms keep your work moving and intention gives it meaning. Join the waitlist.",
  strip_b="The waitlist is open", strip_s="early sign-ups get first access to Kavana", strip_btn="Join",
  nav=[("#how", "How it works"), ("#author", "Author"), ("#faq", "FAQ")], nav_btn="Join the waitlist",
  badge="A new productivity method · coming soon",
  h1_pre="A system you actually want to ", h1_mark="come back to",
  lead="Kavana keeps your work moving with short rhythms, and intention gives it meaning. Five minutes in the morning, thirty minutes a week. Missed a week? Just come back. There is nothing to catch up on.",
  cta="Join the waitlist", cta_note="Free · early access · no spam",
  app=dict(side=[("Today", "3"), ("Inbox", "7"), ("Week", ""), ("Season", ""), ("Projects", "4"), ("Reviews", "")],
           date="Thursday, March 18", greet="Good morning", intent_l="Today's kavana", intent="Do the important thing, calmly",
           tasks=[("Write the first paragraph of the manifesto", True, True), ("Team call at 2 pm", False, True), ("Build the waitlist page", False, True), ("Reply to email", False, False)],
           s1=("2 of 3", "main tasks done"), s2=("78%", "weekly score"), s3="Season 1 · week 4 of 6"),
  sec1_k="How it works", sec1_h="A new approach to productivity", sec1_p="Kavana brings tasks, goals and rhythms into one calm system. It keeps you going without punishing you for the days you miss.",
  feats=[
    dict(h="Three main tasks a day", p="Every morning you pick three tasks that truly move you forward. Kavana won't give you a fourth star: close or release one of the three first.", btn="I want this", mock="day"),
    dict(h="Six-week seasons", p="The year is split into seasons: six weeks of work and one week of rest. Up to three goals with a clear result. Long enough to finish something real, short enough to stay focused.", btn="Plan a season", mock="season"),
    dict(h="Gentle return", p="Life happens. If you fall off the rhythm, a restart takes ten minutes. Old items archive themselves and you pick up from today, with no backlog and no guilt.", btn="Get back on track", mock="restart"),
    dict(h="AI as a partner", p="AI helps you sort the Inbox and walks you through reviews in a conversation: what's stuck and what to let go. You decide, and the system works without AI too.", btn="Try it first", mock="ai"),
  ],
  m_day=dict(t="Today", s="Three main tasks picked", rows=[("Manifesto: first paragraph", True), ("Waitlist page", True), ("Weekly review", True), ("Buy the domain", False)], toast="No fourth star. Close or release one of your main tasks."),
  m_season=dict(t="Season 1", s="Week 4 of 6 · rest week in 2 weeks", goals=[("Launch the waitlist", "100 sign-ups", 64), ("Write the manifesto", "final text", 40), ("Daily rhythm", "5 of 7 days", 80)]),
  m_restart=dict(t="10-minute restart", s="Last entry 12 days ago, and that's fine", rows=[("Inbox items older than three weeks", "archived on their own", True), ("What matters most right now?", "one sentence", True), ("Three main tasks for today", "pick them", False)]),
  m_ai=dict(me="Sort my Inbox", ai="You have 9 items. Two tasks were postponed twice, so I suggest breaking them into steps. Three notes can be saved as knowledge.", chips=["Break down", "Let go", "Add to project"]),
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
  join_k="Waitlist", join_h="Be one of the first", join_p="Kavana is being built right now. Leave your contact and I'll write when access opens.",
  pass_h="Early access", pass_items=["The Kavana vault for Obsidian before anyone else", "The manifesto and notes on how the system is built", "A direct line to the author", "A say in what Kavana becomes"],
  form_h="Join the waitlist", form_p="Just an email or a Telegram handle.",
  f_name="Name", f_opt="(optional)", f_contact="Email or Telegram", f_contact_ph="you@mail.com or @username", f_about="What do you do", f_about_ph="For example: designer, student, founder", f_hp="Leave empty",
  f_btn="Join", f_note="Only the launch email and important news. No spam.",
  faq_h="Questions, answered",
  faq=[
    ("What is Kavana?", "A productivity method: short daily, weekly and seasonal rhythms, three main tasks a day, and an intention that gives it all meaning. It ships first as a ready-made Obsidian vault, then as a Notion template and an app of its own."),
    ("How is it different from a to-do list?", "A to-do list collects tasks. Kavana helps you decide which of them really matter now, ties tasks to your season goals, and brings you back to what's important on a regular rhythm."),
    ("Do I need to know Obsidian?", "No. The vault opens ready to use: a home screen, hints and first steps are already inside. If Obsidian isn't your tool, wait for the Notion version."),
    ("What if I fall off the rhythm?", "That's fine. A ten-minute restart, and old items archive themselves. Kavana is made for people who have quit systems before."),
    ("Is this just another AI wrapper?", "No. The system works without AI. Here AI is a partner that helps you sort the Inbox and run reviews, but the decisions stay yours."),
    ("How much will it cost?", "We'll announce the price closer to launch. People on the waitlist will hear it first and get early access."),
  ],
  final_h="Start with one calm day", final_p="Join the waitlist and I'll write when Kavana is ready.",
  foot_about="A productivity method you actually want to come back to.",
  foot_cols=[("Kavana", [("#how", "How it works"), ("#faq", "FAQ"), ("#join", "Waitlist")]), ("Author", [("#author", "About the author")]), ("Language", [("/", "Русский")])],
  copy="© 2026 Kavana",
  js=dict(need="Please enter an email or a Telegram handle, like you@mail.com or @username.", sending="Sending…", fail="Couldn't send it. Please try again in a minute.", doneTitle="You're on the list", doneText="Thank you! I'll write when access opens."),
)

e = html.escape

def mock(kind, L):
    if kind == "day":
        m = L["m_day"]
        rows = "".join(f'<div class="task"><span class="dot"></span><span class="txt">{e(t)}</span><span class="star{"" if s else " off"}">★</span></div>' for t, s in m["rows"])
        return f'<div class="mock"><div class="mock-title">{e(m["t"])}</div><div class="mock-sub">{e(m["s"])}</div>{rows}<div class="toast">{e(m["toast"])}</div></div>'
    if kind == "season":
        m = L["m_season"]
        goals = "".join(f'<div class="goal"><div class="goal-row"><b>{e(g)}</b><small>{e(r)}</small></div><div class="bar"><i style="width:{p}%"></i></div></div>' for g, r, p in m["goals"])
        weeks = '<div class="weeks" aria-hidden="true">' + '<i class="past"></i>' * 3 + '<i class="now"></i><i></i><i></i><i class="rest"></i></div>'
        return f'<div class="mock"><div class="mock-title">{e(m["t"])}</div><div class="mock-sub">{e(m["s"])}</div>{weeks}<div style="height:10px"></div>{goals}</div>'
    if kind == "restart":
        m = L["m_restart"]
        rows = "".join(f'<div class="check{" ok" if ok else ""}"><span class="box"></span><div>{e(t)}<small>{e(s)}</small></div></div>' for t, s, ok in m["rows"])
        return f'<div class="mock"><div class="mock-title">{e(m["t"])}</div><div class="mock-sub">{e(m["s"])}</div>{rows}</div>'
    m = L["m_ai"]
    chips = "".join(f"<span>{e(c)}</span>" for c in m["chips"])
    return f'<div class="mock"><div class="bubble me">{e(m["me"])}</div><div class="bubble ai">{e(m["ai"])}<div class="chips">{chips}</div></div></div>'

import hashlib
def _h(p):
    return hashlib.md5(open(os.path.join(ROOT, p), "rb").read()).hexdigest()[:8]
ASSET_V = {"css": _h("assets/styles.css"), "js": _h("assets/app.js")}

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
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")

def page(L):
    a = L["app"]
    side = "".join(f'<div class="side-item{" on" if i == 0 else ""}"><span>{e(n)}</span><small>{e(c)}</small></div>' for i, (n, c) in enumerate(a["side"]))
    tasks = "".join(f'<div class="task{" is-done" if d else ""}"><span class="dot"></span><span class="txt">{e(t)}</span><span class="star{"" if s else " off"}">★</span></div>' for t, d, s in a["tasks"])
    weeks = '<div class="weeks" aria-hidden="true">' + '<i class="past"></i>' * 3 + '<i class="now"></i><i></i><i></i><i class="rest"></i></div>'
    feats = ""
    for i, f in enumerate(L["feats"]):
        feats += f'''
      <div class="feature{" flip" if i % 2 else ""}">
        <div class="f-text"><div class="ficon">{ICONS[i]}</div><h3>{e(f["h"])}</h3><p>{e(f["p"])}</p><a class="btn sm" href="#join">{e(f["btn"])}</a></div>
        <div class="f-card">{mock(f["mock"], L)}</div>
      </div>'''
    steps = "".join(f'<div class="step"><em>{i+1}</em><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (h, p) in enumerate(L["steps"]))
    rhythms = "".join(f'<div class="rhythm"><b>{e(h)}</b><span>{e(t)}</span><p>{e(p)}</p></div>' for h, t, p in L["rhythms"])
    nav = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in L["nav"])
    faq = "".join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(ans)}</p></details>' for i, (q, ans) in enumerate(L["faq"]))
    pass_items = "".join(f"<li>{e(x)}</li>" for x in L["pass_items"])
    cols = "".join('<div><h4>' + e(h) + '</h4><ul>' + "".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in items) + '</ul></div>' for h, items in L["foot_cols"])
    js = L["js"]
    base = "https://kavanaday.com"
    return f'''<!doctype html>
<html lang="{L["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(L["title"])}</title>
<!-- Сгенерировано src/build.py. Правьте тексты там. Все тексты – черновик до манифеста. -->
<meta name="description" content="{e(L["desc"])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="{e(L["person_name"])}">
<link rel="canonical" href="{base}{L["path"]}">
<link rel="alternate" hreflang="ru" href="{base}/">
<link rel="alternate" hreflang="en" href="{base}/en/">
<link rel="alternate" hreflang="x-default" href="{base}/">
<meta property="og:site_name" content="Kavana">
<meta property="og:title" content="{e(L["title"])}">
<meta property="og:description" content="{e(L["desc"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{base}{L["path"]}">
<meta property="og:locale" content="{L["locale"]}">
<meta property="og:locale:alternate" content="{L["alt_locale"]}">
<meta property="og:image" content="{base}/assets/og-{L["lang"]}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(L["og_alt"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(L["title"])}">
<meta name="twitter:description" content="{e(L["desc"])}">
<meta name="twitter:image" content="{base}/assets/og-{L["lang"]}.png">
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
<div class="strip"><div class="wrap"><b>{e(L["strip_b"])}</b><span>{e(L["strip_s"])}</span><a class="btn light sm" href="#join">{e(L["strip_btn"])}</a></div></div>
<header class="nav"><div class="wrap">
  <a class="logo" href="{L["path"]}">{LOGO}Kavana</a>
  <nav class="links" aria-label="{e(L["nav_label"])}">{nav}</nav>
  <div class="nav-right"><a class="lang" href="{L["other"]}">{L["other_label"]}</a><a class="btn sm" href="#join">{e(L["nav_btn"])}</a></div>
</div></header>

<main id="main">
  <section class="hero"><div class="wrap">
    <div class="badge"><i>{COMPASS}</i>{e(L["badge"])}</div>
    <h1>{e(L["h1_pre"])}<span class="mark">{e(L["h1_mark"])}{UNDERLINE}</span></h1>
    <p class="lead">{e(L["lead"])}</p>
    <a class="btn" href="#join">{e(L["cta"])}</a>
    <p class="note">{e(L["cta_note"])}</p>
    <div class="showcase" aria-hidden="true">
      <div class="app">
        <div class="app-side"><div class="logo">{LOGO}Kavana</div>{side}</div>
        <div class="app-main"><div class="app-date">{e(a["date"])}</div><div class="app-greet">{e(a["greet"])}</div>
          <div class="intent"><small>{e(a["intent_l"])}</small>{e(a["intent"])}</div>{tasks}</div>
        <div class="app-aside">
          <div class="stat"><b>{e(a["s1"][0])}</b><small>{e(a["s1"][1])}</small></div>
          <div class="stat"><b>{e(a["s2"][0])}</b><small>{e(a["s2"][1])}</small></div>
          <div class="stat"><small>{e(a["s3"])}</small>{weeks}</div>
        </div>
      </div>
    </div>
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

  <section class="sec" id="join" style="padding-top:0"><div class="wrap">
    <div class="sec-head"><span class="kicker">{e(L["join_k"])}</span><h2>{e(L["join_h"])}</h2><p>{e(L["join_p"])}</p></div>
    <div class="join">
      <div class="pass"><div class="logo">{LOGO}Kavana</div><div><h3>{e(L["pass_h"])}</h3><ul>{pass_items}</ul></div></div>
      <form class="form" id="waitlist" novalidate data-lang="{L["lang"]}">
        <h3>{e(L["form_h"])}</h3><p>{e(L["form_p"])}</p>
        <div class="field"><label for="f-contact">{e(L["f_contact"])}</label><input id="f-contact" name="contact" type="text" autocomplete="email" placeholder="{e(L["f_contact_ph"])}" maxlength="120" required></div>
        <div class="field"><label for="f-name">{e(L["f_name"])} <span>{e(L["f_opt"])}</span></label><input id="f-name" name="name" type="text" autocomplete="given-name" maxlength="80"></div>
        <div class="field"><label for="f-about">{e(L["f_about"])} <span>{e(L["f_opt"])}</span></label><input id="f-about" name="about" type="text" maxlength="160" placeholder="{e(L["f_about_ph"])}"></div>
        <div class="hp" aria-hidden="true"><label>{e(L["f_hp"])} <input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
        <button class="btn accent" type="submit">{e(L["f_btn"])}</button>
        <p class="form-msg" role="status" aria-live="polite"></p>
        <p class="form-note">{e(L["f_note"])}</p>
      </form>
    </div>
  </div></section>

  <section class="sec" id="faq" style="padding-top:0"><div class="wrap faq">
    <h2>{e(L["faq_h"])}</h2>
    <div>{faq}</div>
  </div></section>

  <section class="sec final" style="padding-top:0"><div class="wrap">
    <h2>{e(L["final_h"])}</h2><p>{e(L["final_p"])}</p><a class="btn" href="#join">{e(L["cta"])}</a>
  </div></section>
</main>

<footer><div class="wrap">
  <div class="foot"><div><a class="logo" href="{L["path"]}">{LOGO}Kavana</a><p class="about">{e(L["foot_about"])}</p></div>{cols}</div>
  <div class="copy"><span>{e(L["copy"])}</span><a href="{L["other"]}">{e(L["other_name"])}</a></div>
</div></footer>
<script>window.KAVANA_T = {json.dumps(js, ensure_ascii=False)};</script>
<script src="/assets/app.js?v={ASSET_V["js"]}" defer></script>
</body>
</html>
'''

if __name__ == "__main__":
    for L, out in ((RU, "index.html"), (EN, os.path.join("en", "index.html"))):
        p = os.path.join(ROOT, out)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(page(L))
        print("wrote", out)
