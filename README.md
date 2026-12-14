# Planning Tools

**Дневник решений и планирование на 12 недель с проверкой ожиданий и недельных результатов.**

Codex · 2026.12.13 · [English](README.en.md)

[Возможности](#features) · [Установка](#install) · [Команды](#commands) · [Вопросы](#faq)

## Самостоятельные репозитории

Актуальные версии и инструкции по отдельной установке находятся здесь:

| Навык | Назначение |
| :--- | :--- |
| [Decision Journal](https://github.com/NGerasimoB/decision-journal#readme) | Дневник решений: что выбрал, на что рассчитывал и что получилось на деле. |
| [Twelve Week Year](https://github.com/NGerasimoB/twelve-week-year#readme) | Планирование на 12 недель с проверкой нагрузки и разбором результатов каждой недели. |

Копии в этом сборнике сохранены для совместимости со старой установкой. Не устанавливай один навык дважды.

<a name="features"></a>

## Что делает Planning Tools

```text
$decision-journal Сравни ожидания при запуске курса с итогом по моим заметкам.
```

Ожидания, фактические результаты и вывод для следующего запуска.

## Зачем это нужно

Можно написать шесть уроков за квартал и всё равно сорвать запуск, если забыть о записи и проверке. Планировщик распределяет работу по неделям. Дневник сохраняет, почему ты выбрал этот темп и когда стоит его пересмотреть.

## Что входит в комплект

- `decision-journal`: Фиксирует выбор, альтернативы и ожидания до того, как станет известен результат.
- `twelve-week-year`: Распределяет действия на 12 недель и сверяет выполнение с планом.

## Как это работает

1. Зафиксируй цель и исходные ожидания.
2. Разложи действия по неделям.
3. Сравни выполнение с планом и пересмотри решение.

<a name="install"></a>

## Установка из сборника

Для выборочной установки оставь в команде только нужные строки. Сначала проверь зависимости.

Скопируй в Codex:

```text
Установи из https://github.com/NGerasimoB/planning-tools, ветка main:
skills/decision-journal → $CODEX_HOME/skills/decision-journal
skills/twelve-week-year → $CODEX_HOME/skills/twelve-week-year
Копируй папки целиком с ресурсами, без .git.
По умолчанию CODEX_HOME = ~/.codex. Сохрани мои правки.
Проверь зависимости и доступность навыков. Сообщи, чего не хватает.
Не запускай рабочие задачи при установке.
```

<details>
<summary><strong>Системные требования и зависимости</strong></summary>

Codex · Windows / macOS / Linux

Python 3.11+. Для часовых поясов при отсутствии системной базы: `python -m pip install tzdata`. Укажи свой часовой пояс в zone. Дневник по умолчанию: `~/Documents/Codex/Дневник решений`.

По умолчанию планировщик использует Asia/Yekaterinburg.

</details>

<details>
<summary><strong>Ручная установка и настройка</strong></summary>

1. Скачай и распакуй [ZIP](https://github.com/NGerasimoB/planning-tools/archive/refs/heads/main.zip) или выполни `git clone --depth 1 https://github.com/NGerasimoB/planning-tools.git`.
2. От корня скачанного проекта скопируй одну или все папки целиком. По умолчанию `$CODEX_HOME` указывает на `~/.codex`, на Windows `%USERPROFILE%\.codex`.

| Источник | Путь после установки |
|---|---|
| [skills/decision-journal](skills/decision-journal/SKILL.md) | `$CODEX_HOME/skills/decision-journal/SKILL.md` |
| [skills/twelve-week-year](skills/twelve-week-year/SKILL.md) | `$CODEX_HOME/skills/twelve-week-year/SKILL.md` |

</details>

<details>
<summary><strong>Проверка, обновление и удаление</strong></summary>

- В новом чате Codex набери `$` и выбери установленный навык, например `$decision-journal`. Попроси описать входные данные без запуска задачи.
- Для обновления скачай свежую версию и замени только выбранную папку, сохранив свои правки.
- Для удаления убери только папку навыка из `skills` и открой новый чат.

</details>

<a name="commands"></a>

## Готовые команды

| Запрос | Результат |
| :--- | :--- |
| `$twelve-week-year Проверь загрузку третьей недели` | Конфликт задач с доступным временем |
| `$decision-journal Запиши, почему перенесли запуск и когда проверить результат` | Запись с основанием и датой проверки |
| `$twelve-week-year Разложи подготовку шести уроков на 12 недель.` | План по неделям с нагрузкой и критериями выполнения. |

<a name="faq"></a>

## FAQ

<details>
<summary><strong>Нужно вести два журнала?</strong></summary>

Нет. В плане живут действия, в дневнике только решения, к которым нужно вернуться.

</details>

<details>
<summary><strong>Как отличить прогресс от занятости?</strong></summary>

Смотри отдельно на выполненные действия и результат цели. Записанный урок и опубликованный урок считаются по-разному.

</details>

<details>
<summary><strong>История изменений</strong></summary>

2026.12.13 · Первая публикация этой сборки для Codex. Подготовка: NGerasimoB.

</details>

<details>
<summary><strong>Техническая документация</strong></summary>

- [decision-journal](skills/decision-journal/SKILL.md)
- [twelve-week-year](skills/twelve-week-year/SKILL.md)
- [records.md](skills/decision-journal/references/records.md)
- [week.md](skills/twelve-week-year/references/week.md)

</details>

<details>
<summary><strong>Лицензия и источники</strong></summary>

Отдельная лицензия на этот комплект не указана.

</details>

---

Автор сборки: [NGerasimoB](https://github.com/NGerasimoB) · [Другие навыки автора](https://github.com/NGerasimoB?tab=repositories)
