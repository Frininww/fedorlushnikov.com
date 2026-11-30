# История активностей

Журнал всех правок сайта fedorlushnikov.com и событий вокруг него. Новые записи сверху.
Формат записи: дата и время (МСК), что сделано, где (файлы, PR/коммит), проверка.

---

## 2026-11-30

### 16:40 · Рекомендательные письма Технопарка «Сколково» и KidsDev (PR #18)
- Фёдор прислал два файла с одинаковым именем `Recommendation_Letter_Lushnikov_Fedor`: PDF — письмо Академии будущего KIDSDEV (ген. директор Леонтьева И.В., с подписью; учёба сентябрь–ноябрь 2026, 60+ часов, AI-проект, Demo Day), DOCX — письмо ООО «Технопарк «Сколково» (Дирекция образовательных и молодёжных программ; SK Challenge; без даты и ФИО подписанта).
- KidsDev: PDF выложен как есть → `files/Fedor-Lushnikov-KidsDev-Recommendation.pdf`.
- Сколково: PDF собран из DOCX без изменений текста (textutil → HTML, логотип «Sk Технопарк» из docx вернули на место, шрифты 12 pt, A4, печать Chrome) → `files/Fedor-Lushnikov-Technopark-Skolkovo-Recommendation.pdf`.
- Превью первых страниц 1000 px: `img/skolkovo-letter.webp`, `img/kidsdev-letter.webp`.
- В Beyond ссылки «Letter of recommendation» с превью (как у Kid Castle): в карточке Skolkovo Innovation Center — письмо Технопарка, в карточке KidsDev — письмо KidsDev.
- Метаданные PDF проверены: личных данных нет. Проверка: скриншоты headless Chrome 1440 и 500 px.

### 12:50 · Классы переведены в американскую систему (PR #17)
- Правило: российский N-й класс = американский (N+1)-й (в России 11 классов, в США 12; нынешний 11-й = 12th grade, senior year).
- All A's: grades 10 and 11 → 11 and 12 (плитка, Academics, футер). Serenity: Grades 10-11 → 11-12 (пилюля и таймлайн). LockedIn: Grade 11 → 12 (пилюля и таймлайн). PSG: grades 8 to 10 → 9 to 11 (3 места). Олимпиада: since grade 8 → 9.
- Хор: «Since grade 1 / since first grade» → «Since elementary school / since my first year of school» (без номера, чтобы не звучало как «не с начала школы»).
- «Age 13», «senior year», «Class of 2031», «season 22/23» уже в американском формате — без изменений. В письме MyTruv классы не упоминаются.
- Файл: `site/index.html`. Проверка: поиск всех «grade» по файлу, скриншот 1440 (Story и Beyond).

### 00:35 · Синяя тема PSG стала основной, зелёная сохранена (PR #16)
- Зелёная тема сохранена в git-теге `theme-green` (коммит `30fe83b`, последняя зелёная версия, уже с исправлением hero из PR #15).
- Сайт перекрашен скриптом `tools/recolor_psg_blue.py`: тёмно-синий PSG `#13295b` вместо зелёного, светло-голубой акцент `#8cc8ff` вместо лаймового, холодные серые. Тот же вариант, что тестовая копия, одобренная Фёдором.
- Иконки: `favicon.svg` перекрашен, `favicon-32.png` (круг) и `apple-touch-icon.png` (квадрат, как был) перерисованы из него. `theme-color` → `#13295b`.
- Файлы: `site/index.html`, `site/favicon.svg`, `site/favicon-32.png`, `site/apple-touch-icon.png`, `tools/recolor_psg_blue.py`, `docs/KNOWLEDGE.md` (раздел «Цветовая тема»).
- Проверка: скриншоты headless Chrome 1440 (hero и вся страница) и 500 px.

### 00:30 · Hero на телефоне: карточки снова на всю ширину (PR #15)
- Баг с PR #12: на экранах до 980 px `.hero-top` и `.hero-bottom` (`.wrap` с `margin:auto` во flex-колонке) сжимались до ширины содержимого. После того как подпись карточки укоротили до «3 apps · 1,500 game processes blocked», карточки сузились до ~260 px, и в «Next up» «Computer Science, BS» слиплось с «Class of 2031».
- Исправлено: в медиа-запросе `.hero-top,.hero-bottom{width:100%}`. На десктопе ничего не меняется.
- Проверка: замер ширин в headless Chrome (500/760 px — на всю ширину, 1440 — карточка 280 px как раньше), скриншот 500 px. Hero с новым фото в синей форме (PR #14) на 1440 тоже снят — в порядке.

## 2026-11-29

### 30.11 · Новые фото в синей форме PSG на сайте (ветка `agent/psg-blue-photos`)
- Фёдор одобрил кандидатов (#708 в чате семьи). Заменены `site/img/fedor-hero.webp` (фото, которое Фёдор выбрал, белый фон убран, 720x1018), `pitch.webp`, `story.webp`, `lockedin.webp`.
- В `lockedin.webp` терминал на ноутбуке сделан нейтральным вместо зелёного (просьба Фёдора).
- `index.html`: размеры hero и alt под синюю форму. Папка `site/img/candidates/` удалена.
- Проверка: скриншоты 1440/390 не сняты (в окружении агента не запускается headless Chrome), проверить глазами после деплоя, особенно hero.

### 00:20 (30.11) · Кандидаты фото в синей форме PSG (ветка photos/psg-blue, без замены на сайте)
- В `site/img/candidates/` пять webp: `hero-studio-mom-pick` (фото 1, которое Фёдор выбрал на главный экран), `hero-studio-v2`, `pitch`, `story`, `lockedin`. Сгенерированы по настоящим фото Фёдора, синяя форма с красной полосой, без номера и логотипов.
- На сайте пока не используются: заменить `img/fedor-hero.webp`, `pitch.webp`, `story.webp`, `lockedin.webp` после «ок» Фёдора.

### 23:45 · LockedIn вышел: v1.0.0 (PR #13)
- LockedIn стал публичным, релиз v1.0.0 «First public version of LockedIn» (29.11, MIT, только исходники, нужен Python).
- Доска в Story: «Ship LockedIn as a public release» перенесена из To do («next») в Done («v1.0 · Nov 2026»).
- Карточка LockedIn: кнопка «Ask for a demo» → «LockedIn v1.0 on GitHub» (ссылка на релиз); пункт «code on GitHub» стал ссылкой на репозиторий, добавлено «open source under the MIT license». Текст пункта обёрнут в `span` (у `li` display:flex), стиль ссылки `.project ul li a`.
- Слова «beta» в файлах сайта не было; убраны формулировки, где LockedIn выглядел невыпущенным.
- Файл: `site/index.html`. Проверка: скриншоты headless Chrome 1440 и 500 px.

### 23:25 · LockedIn: 1,500 процессов; кнопки GitHub и LinkedIn в hero (PR #12)
- LockedIn: «1,300+ games» → «1,500 game processes». В `windows_processes.py` LockedIn 1 508 имён процессов, уникальных игр 1 325, поэтому 1 500 — это процессы, а не игры. Плитка в `.stats` (счётчик `c1500`), подпись карточки в hero («3 apps · 1,500 game processes blocked»), `data-result` и пункт списка LockedIn («about 1,500 game processes (more than 1,300 games)»).
- В hero под цитатой две кнопки-таблетки: GitHub (https://github.com/Frininww, тёмная) и LinkedIn (https://www.linkedin.com/in/fedorlushnikov, светлая с обводкой), классы `.hlinks` / `.hlink`, иконки — SVG-логотипы, стрелка поворачивается при наведении.
- Файл: `site/index.html`. Проверка: скриншоты headless Chrome 1440 и 500 px.

### 21:20 · Карточка PSG Academy Moscow в «Beyond the code» (PR #11)
- Добавлена последняя карточка «PSG Academy Moscow» (Soccer | Grades 8 to 10) с логотипом `o-psg`: три года клубного футбола в PSG Academy Russia, Player of the Month 22/23 (факты из раздела «On the pitch»).
- Широкая (`.wide`), как Сколково сверху: 8 карточек раскладываются без одиночной в последнем ряду.
- Подзаголовок раздела: «The things I do when I am not coding or training.» → «The things I do when I am not coding.» (в разделе теперь есть футбол).
- Файл: `site/index.html`. Проверка: скриншоты headless Chrome 1440 и 500 px; прод после мёржа.

### 02:00 · Стажировка MyTruv: август 2026, один месяц
- По решению Льва (29.11) даты стажировки везде одни: август 2026, один месяц. Было «с ноября 2026 по январь 2027».
- Раздел Internship: подзаголовок, строка с датами, описание и список задач в прошедшем времени.
- Рекомендательное письмо Льва пересобрано из исходника с теми же датами и в прошедшем времени: PDF и превью.
- Файлы: `site/index.html`, `site/files/Fedor-Lushnikov-MyTruv-Recommendation.pdf`, `site/img/mytruv-letter.webp`, `docs/KNOWLEDGE.md`.
- Проверка: скриншоты Playwright 1440 и 390 px, прод после мёржа.

### 01:30 · Официальный знак Сколково в карточке Skolkovo Innovation Center
- По просьбе Дины (чат семьи, 28.11): розовый знак «SKOLKOVO innovation center» (так пишет KidsDev) заменён на официальный: лаймовая плашка Sk + надпись Skolkovo серым (#4d5759). Плашка Sk взята из официального векторного логотипа Фонда «Сколково» (Wikimedia Commons), надпись английская набрана шрифтом Inter, потому что официального английского вектора не нашли.
- KidsDev-карточка и плитка KidsDev не менялись: там остаётся знак KidsDev.
- Файлы: `site/index.html` (symbol `o-skc`). Проверка: скриншоты Playwright 1440 и 390 px.

### 00:10 · Благодарственное письмо Kid Castle (Beyond the code)
- В карточку «Teaching English» (Kid Castle, Ханчжоу) добавлены месяц (July 2026), возраст детей (3-5) и ссылка «Letter of appreciation» с превью письма. Письмо прислала Дина в чат семьи 28.11.
- Файлы: `site/img/kidcastle-letter.webp`, `site/files/Fedor-Lushnikov-Kid-Castle-Letter.pdf`, `site/index.html`.
- Заодно на телефоне (до 560 px) логотипы карточек «Beyond» больше не вылезают за плашку: плашка во всю ширину над текстом.
- Проверка: скриншоты Playwright 1440 и 390 px.

## 2026-11-28

### 07:10 · Раздел «Internship»: стажировка в MyTruv by Checkr и рекомендательное письмо
- Новая секция `#internship` между «Projects» и «On the pitch»: «Marketing analytics at MyTruv by Checkr», роль Student intern (с ноября 2026 по январь 2027), ментор Lev Avdoshin (Head of B2C Growth, Truv by Checkr), что делает (отзывы App Store MyTruv и 5 конкурентов, разметка болей через Claude, ручная проверка точности на 200 отзывах, бриф для маркетинга).
- Рекомендательное письмо Льва: превью страницы `site/img/mytruv-letter.webp`, PDF `site/files/Fedor-Lushnikov-MyTruv-Recommendation.pdf` (кнопка «Read the letter» и клик по превью). В версии для сайта убрано число пользователей бота (правило от 24.11).
- Логотип `o-mytruv` (wordmark mytruv + BY CHECKR): в карточке и в ленте логотипов после PSG. Пункт «Internship» в меню.
- Файлы: `site/index.html`, `site/img/mytruv-letter.webp`, `site/files/…pdf`. Проверка: скриншоты Playwright 1440 и 390 px.

## 2026-11-27

### 21:30 · Сколково в «Beyond the code», Class of 2031 (PR #5)
- В «Beyond the code» добавлена отдельная карточка «Skolkovo Innovation Center» (Innovation | Moscow): «Moscow's innovation hub, where I am building Serenity…». Стоит первой и растянута на всю ширину (`.news-item.wide`), чтобы 7 карточек не оставляли одну в последнем ряду. Карточка KidsDev осталась как была.
- Новый логотип `o-skc`: SKOLKOVO с подписью «INNOVATION CENTER» (KidsDev по-прежнему с `o-sk`).
- В карточке «Next up» в hero: «Class of 2027» → «Class of 2031» (год выпуска; «Fall 2027» — год поступления, не менялся).
- Файл: `site/index.html`. Проверка: скриншоты headless Chrome 1440 и 390 px (hero и раздел Beyond).

## 2026-11-24

### 23:10 · Журнал и база знаний
- Добавлены `docs/ACTIVITY.md` (этот файл), `docs/KNOWLEDGE.md` (база знаний по сайту) и `CLAUDE.md` (правило: каждую правку записывать сюда).
- На сайт не влияет: деплой запускается только изменениями в `site/`.

### 23:06 · Убраны плашки и «27 пользователей» (PR #3, `ca93287`)
- Удалены три плавающие плашки вокруг фото в hero: «Player of the Month», «27 people use my bot», «Python · Telegram», вместе с CSS `.chip`.
- Удалена плитка «27 people use my Telegram health bot» в блоке цифр (`.stats`). Блок теперь из 3 плиток: на десктопе 3 колонки, на узких экранах 2 + 1 на всю ширину.
- Удалён бейдж «27 bot users» в карточке Serenity.
- Проверка: скриншоты headless Chrome 1440 и 390 px; деплой (Actions run 45477344722) успешен; на живом сайте совпадений с «27 people», «27 bot users», `chip` нет.
- Первый деплой из аккаунта Frininww.

### ~22:55 · Передача сайта Фёдору
- Репозиторий `LevAvdoshin/fedorlushnikov.com` передан и принят в аккаунт **Frininww**: `Frininww/fedorlushnikov.com`.
- После передачи проверено: GitHub Pages включён, домен `fedorlushnikov.com`, HTTPS принудительный, сертификат одобрен (до 2027-02-22), сайт отвечает 200.
- Форма на сайте шлёт на Gmail Фёдора через formsubmit.co; нужно один раз подтвердить письмо активации от formsubmit.

### 14:44 · KidsDev как программа Сколково (PR #2, `d567aa7`)
- Уточнено в `site/index.html`: KidsDev показан как программа Инновационного центра Сколково, где идёт Serenity.

### 14:31 · Переезд с AWS на GitHub Pages (PR #1, `deac0d9`)
- Вместо S3 + OIDC-деплоя (`.github/workflows/deploy.yml`) добавлен `.github/workflows/pages.yml`.
- Добавлены `site/CNAME` (домен) и `site/.nojekyll`; обновлён README.

## 2026-11-23

### 21:28 · Первая версия сайта (`331b077`)
- Сайт fedorlushnikov.com: `site/index.html`, шрифты, изображения, иконки.
- Хостинг тогда: AWS S3, деплой через GitHub OIDC.
