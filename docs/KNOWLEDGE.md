# База знаний: fedorlushnikov.com

Всё, что нужно знать, чтобы править и поддерживать сайт. Обновляется вместе с правками (см. `CLAUDE.md`).
История изменений — в [ACTIVITY.md](ACTIVITY.md).

## Коротко
- **Что это:** личный сайт Fedor Lushnikov (англоязычный, для поступления: Computer Science, fall 2027).
- **Адрес:** https://fedorlushnikov.com (и www).
- **Репозиторий:** https://github.com/Frininww/fedorlushnikov.com (публичный — не храните здесь пароли и личные данные).
- **Владелец:** аккаунт GitHub `Frininww` (с 2026-11-24; до этого `LevAvdoshin`).

## Устройство репозитория
| Путь | Что там |
|---|---|
| `site/index.html` | Весь сайт: разметка, CSS и JS в одном файле |
| `site/files/` | Документы для скачивания (PDF): рекомендательные письма MyTruv, Технопарка «Сколково», KidsDev; благодарственное письмо Kid Castle. Превью страниц — `site/img/*-letter.webp` |
| `site/img/` | Фото в `.webp` (hero, игрок, проекты, фон) |
| `site/fonts/` | Шрифты woff2: Anton, Inter, Space Grotesk |
| `site/CNAME` | Домен для GitHub Pages |
| `site/.nojekyll` | Отключает Jekyll на Pages |
| `site/favicon*`, `apple-touch-icon.png` | Иконки |
| `.github/workflows/pages.yml` | Деплой на GitHub Pages |
| `docs/` | Журнал и база знаний (на сайт не попадает) |
| `tools/recolor_psg_blue.py` | Скрипт перекраски зелёной темы в синюю (на сайт не попадает) |

## Секции страницы (`site/index.html`)
| id / класс | Содержание |
|---|---|
| `header.hero#top` | Имя, фото, цитата из эссе, под ней кнопки GitHub и LinkedIn (`.hlinks`), карточки «Serenity & LockedIn» и «Next up: Moscow → USA» (Fall 2027, Computer Science BS, Class of 2031) |
| `.bands` | Бегущие ленты Build / Train / Focus… |
| `section.stats` | Плитки с цифрами: 1500 игровых процессов LockedIn, 3 года PSG Academy, All A's |
| `.orgs` | Лента логотипов: PSG Academy, MyTruv by Checkr, Cambridge, TOEFL, UWEE, Kid Castle, Skolkovo |
| `#story` | «Short of breath, then Player of the Month.» + доска задач и таймлайн |
| `#projects` | «Tools I built for real people»: Serenity, бот, LockedIn |
| `#internship` | «Marketing analytics at MyTruv by Checkr»: стажировка, ментор Lev Avdoshin, превью и PDF рекомендательного письма (`files/`) |
| `#pitch` | «Soccer taught me discipline» |
| `#beyond` | «Beyond the code: Music, teaching and travel». Карточки `.news-item`: Skolkovo Innovation Center (первая, широкая `.wide`), Choir «Rondo», Teaching English, Belt and Road Camp, Olympiad, Event volunteer, KidsDev, PSG Academy Moscow (последняя, широкая `.wide`) |
| `#academics` | «School record»: оценки, TOEFL 100, Cambridge, олимпиада, KidsDev |
| `footer#contact` | Контакты и форма |

Числа в плитках анимируются через класс `.count.cNNN{--to:NNN}` (CSS-переменная с целевым значением).
Иконки — SVG-символы `<symbol id="i-…">` в начале body, логотипы — `<symbol id="o-…">`.

## Цветовая тема
- **Сейчас: синяя (цвета PSG)**, с 2026-11-30. Основные переменные в `:root`: `--pitch:#13295b` (тёмно-синий PSG), акцент `--lime:#8cc8ff` (светло-голубой, имя переменной осталось старым), текст на акценте `--lime-ink:#06183a`, `--ink:#0c1528`, фон тёмных секций `--night:#050a16`, `--card:#0e1628`. `theme-color` и иконки (`favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`) тоже синие.
- Лаймовый знак Sk в логотипе Сколково (`#b1ec52`) и серый в логотипе UWEE — фирменные цвета, их не перекрашивать.
- **Зелёная тема сохранена** в git-теге `theme-green` (последняя зелёная версия, коммит `30fe83b`). Посмотреть: `git checkout theme-green -- site/` во временной ветке, или открыть https://github.com/Frininww/fedorlushnikov.com/tree/theme-green. Старые зелёные значения: `--pitch:#0d3b2c`, `--lime:#cde56b`, `--lime-ink:#16200a`, `--ink:#0f1a16`, `--night:#070b08`, `--card:#111612`.
- Полная таблица «зелёный → синий» — в `tools/recolor_psg_blue.py`. Вернуть зелёный в новой версии сайта: поменять пары в этом скрипте местами и прогнать по `site/index.html` и `site/favicon.svg`, PNG-иконки взять из тега `theme-green`.

## Хостинг и деплой
- GitHub Pages, тип сборки «workflow». Публикуется папка `site/` как есть.
- Деплой: любой push в `main`, затрагивающий `site/**` или `pages.yml`, — сайт обновляется ~за минуту. Можно запустить вручную: `gh workflow run pages.yml`.
- Проверить статус: `gh run list --limit 3`.
- HTTPS принудительный, сертификат Let's Encrypt через GitHub (обновляется автоматически).
- DNS домена указывает на GitHub Pages.

## Почта и форма
- `hello@fedorlushnikov.com` — адрес на сайте (mailto), работает как раньше.
- Форма в футере: `POST https://formsubmit.co/<gmail Фёдора>`, после отправки редирект на `/?form=sent#sent`. Сервера нет.
- formsubmit требует один раз подтвердить адрес (письмо активации на Gmail).

## Как править
1. `git clone https://github.com/Frininww/fedorlushnikov.com` и открыть папку в `claude`.
2. Попросить правку, проверить `site/index.html` в браузере (десктоп и узкий экран).
3. Записать правку в `docs/ACTIVITY.md` (Claude делает это сам по `CLAUDE.md`).
4. Через PR или push в `main` — сайт обновится сам.

## Ссылки на проекты
- Serenity: https://serenityapps.online
- Telegram-бот: https://t.me/HealthScheduled_Bot

## Решения и договорённости
- 2026-11-30: классы на сайте — в американской системе: российский N-й класс = (N+1)-й в США. 2026/27 учебный год = grade 12 (senior year).
- 2026-11-30: основная тема сайта — синяя (цвета PSG, под новые фото в синей форме). Зелёная сохранена в теге `theme-green`.
- 2026-11-29: LockedIn — писать «1,500 game processes», не «1,500 games»: в списке 1 508 процессов, но 1 325 уникальных игр.
- 2026-11-29: ссылки в hero — GitHub https://github.com/Frininww и LinkedIn https://www.linkedin.com/in/fedorlushnikov.
- 2026-11-29: стажировка в MyTruv by Checkr: август 2026, один месяц (решение Льва 29.11, раньше было «ноябрь 2026 - январь 2027»). Так же в LinkedIn и в рекомендательном письме. Отдельный раздел `#internship` с письмом Льва, результаты стажировки добавить туда же. В письме на сайте нет числа пользователей бота.
- 2026-11-27: год выпуска — Class of 2031 (поступление Fall 2027).
- 2026-11-27: Инновационный центр Сколково — отдельная карточка в «Beyond the code», помимо KidsDev.
- 2026-11-24: убраны все упоминания числа пользователей бота («27») и плавающие плашки в hero — не показывать эти цифры на сайте.
- 2026-11-24: хостинг — GitHub Pages вместо AWS S3 (проще, бесплатно, деплой из `main`).
