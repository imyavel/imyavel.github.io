# План ведущего — проект «Будущий Мир» (https://imyavel.github.io/) целиком

> Ведущий (проектировщик) — сессия Claude Desktop «Сайт Будущий Мир». Охват — весь проект: хаб
> (`imyavel.github.io`: главная, `modus-operandi/`, `contacts/`, `liellatu/`), `yaniktoim`, `zohar-sulam`,
> `savitri`, `gilgulim`. Локальные клоны — `C:/Users/Administrator/imyavel/<репо>`. Карта хаба — `README.md`,
> карта корпуса — `yaniktoim/PROJECT.md`. Здесь — только текущее состояние.

## Ветка Telegram
Группа «Круг Жизни», тема 91 «Сайт Будущий Мир» (маршрут `budmir`, роль `C:/Users/Administrator/krug/roles/krug_budmir.md`,
с 29.11.2026): ответы на обращения ботом @ivaniv_bot и **только новое** — новые действия и ошибки, которые не удаётся исправить
самому; итоги проверок и завершение уже объявленных работ не повторять (@imyavel, сообщение 93). Сторожа ветки (очередь
`C:/Users/Administrator/krug/tools/inbox.py wait --route budmir`, будильники `C:/Users/Administrator/krug/tools/alarms.py --route budmir wait`; механизм группы — `C:/Users/Administrator/krug/` (с 29.11), дела группы — только с сессией маршрута `krug`) — фоновые команды этой сессии; при ролловере
преемник взводит их по роли ветки. Отчёт 29.11 — сообщение 92.

## Исполнители
Разработчик — headless Claude (`~/ops/claude/bin/claude_worker.py`), модель `claude-opus-5-5`, effort `xhigh`, Fast нет.
Сторож: `python -X utf8 ~/ops/claude/bin/claude_worker.py watch <run_dir>` (фоновая команда, по одному на исполнителя).

| ТЗ | Репо | run_dir | Состояние |
|---|---|---|---|
| `tz/01_pdf_footer.md` — подвал book.pdf: «Будущий Мир» → https://imyavel.github.io/ вместо BNEIADAM.COM | imyavel.github.io | `C:/Users/Administrator/.claude/ops/runs/cc98ba33-2819-4593-abda-c783255adc15` | принято 18:21 (`34be17b`, `da1f83f`; живой book.pdf = коммит) |
| `yaniktoim/tz/01_md_archive.md` — 19 исторических md → `archive/`, закрыть `roadmap_mus_songs.md` | yaniktoim | `C:/Users/Administrator/.claude/ops/runs/f5d53fe7-03d4-4bea-9724-37bd30c2feda` → доработка `tz/01a_md_archive_html.md`: `C:/Users/Administrator/.claude/ops/runs/c8ed2e63-fdc1-4245-9976-eb87106fa5d5` | принято (01: `5debe5cc`, `ec36b9fe`; 01a: `9a70cdc9`, `90ec8302`) |

Активных исполнителей нет. Следующий шаг — ответы оператора по разделу «Ждёт ответа» и обращения темы 91.

## Решения оператора
- 2026-11-29: автодобавление `[mus]` в «Песнь Ступеней» — не делать (выравнивает агент: `songs_drift.mjs`).
- 2026-11-29: исторические md yaniktoim — в `archive/`.
- 2026-11-29: bneiadam.com не поддерживается; ссылки подвала book.pdf → https://imyavel.github.io/ (ссылка — слова «Будущий Мир»).

## Ждёт ответа оператора
1. **bneiadam в теле книги** `modus-operandi/book.pdf`: 26 ссылок (стр. 6, 63–71: `bneiadam.com/forum/…` и др.) — сейчас
   ведут через редирект на несуществующие страницы хаба. Рекомендация: снять ссылки, текст оставить. Умолчания нет — не делать.
2. **bneiadam в корпусе yaniktoim**: в одной статье текст «(с) 2020-2022, BNEIADAM.COM, Зеир Арихович Анпин»; остальные
   8 упоминаний — группа Facebook `groups/bneiadam` (это не домен). Умолчания нет — не делать.
3. Из прежних задач yaniktoim (без ответа — не делать, умолчания нет):
   а) подвал-призыв к распространению сейчас только на главной yaniktoim; на все страницы — по «да»;
   б) однострочный спойлер с картинкой показывает её уменьшенной целиком (раньше — обрезка); вернуть обрезку — по «да»;
   в) загрузка аудио редакторами (не admin) — нужен передеплой воркера (`wrangler deploy`), токен Cloudflare даёт оператор.
