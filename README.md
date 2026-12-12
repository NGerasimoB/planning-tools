# Planning Tools

[English](README.en.md) · Codex · 2026.12.13

Дневник решений и планирование на 12 недель с проверкой ожиданий и недельных результатов.

## Примеры

> `$decision-journal` Сравни ожидания при запуске курса с итогом по моим заметкам.

Ожидания, фактические результаты и вывод для следующего запуска.

> `$twelve-week-year` Разложи подготовку шести уроков на 12 недель.

План по неделям с нагрузкой и критериями выполнения.

## Что потребуется

Codex · Windows / macOS / Linux

Python 3.11+. Для часовых поясов при отсутствии системной базы: `python -m pip install tzdata`. Укажи свой часовой пояс в zone. Дневник по умолчанию: `~/Documents/Codex/Дневник решений`.

По умолчанию планировщик использует Asia/Yekaterinburg.

## Команда для ИИ-агента

> Установи в Codex из https://github.com/NGerasimoB/planning-tools, ветка main: skills/decision-journal → $CODEX_HOME/skills/decision-journal; skills/twelve-week-year → $CODEX_HOME/skills/twelve-week-year. Копируй папки целиком с ресурсами без .git, сохрани местные правки. Проверь зависимости и доступность навыков в Codex. Покажи пути и недостающие компоненты, не запускай рабочую задачу.

## Ручная установка

1. Скачай и распакуй [ZIP](https://github.com/NGerasimoB/planning-tools/archive/refs/heads/main.zip) или выполни `git clone --depth 1 https://github.com/NGerasimoB/planning-tools.git`.
2. От корня скачанного проекта скопируй одну или все папки целиком. Путь `$CODEX_HOME` обычно равен `~/.codex`, на Windows `%USERPROFILE%\.codex`.

| Источник | Путь после установки |
|---|---|
| [skills/decision-journal](skills/decision-journal/SKILL.md) | `$CODEX_HOME/skills/decision-journal/SKILL.md` |
| [skills/twelve-week-year](skills/twelve-week-year/SKILL.md) | `$CODEX_HOME/skills/twelve-week-year/SKILL.md` |

## Проверка, обновление и удаление

- В новом чате Codex набери `$` и выбери установленный навык, например `$decision-journal`. Попроси описать входные данные без запуска задачи.
- Для обновления скачай свежую версию и замени только выбранную папку, сохранив свои правки.
- Для удаления убери только папку навыка из `skills` и открой новый чат.

## Версия и авторство

2026.12.13 · Первая публикация этой сборки для Codex. Подготовка: NGerasimoB.

Отдельная лицензия на этот комплект не указана.
