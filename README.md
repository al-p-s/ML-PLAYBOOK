# ML Playbook

Персональная база знаний и мини-учебник для подготовки к стажировке **ML Engineer / Data Scientist** и **Python / AI Developer** (backend, LLM, RAG, агенты). Ведётся в формате Obsidian-хранилища с Git-версионированием, практическими задачами на `pytest` и собственными SVG-схемами.

- [Roadmap](00-roadmap.md) - полный план тем и проектов
- [Progress](progress.md) - журнал пройденных глав, текущего уровня и пробелов

---

## Этапы

| # | Раздел | Папка | Статус |
| --- | --- | --- | --- |
| 1 | Python and Tools | `01-python-tools/` | В процессе (3 / 14) |
| 2 | Backend and MLOps | `02-mlops-basics/` | В планах |
| 3 | Mathematics | `03-math/` | В планах |
| 4 | Classical ML | `04-classical-ml/` | В планах |
| 5 | Deep Learning | `05-deep-learning/` | В планах |
| 6 | NLP and CV | `06-nlp-cv/` | В планах |
| 7 | LLMs and AI Agents | `07-llm-agents/` | В планах |
| 8 | Interview Preparation | `08-interview/` | В планах |

### Готовые главы

- [01. Структуры данных и базовые типы](01-python-tools/01_data-structures.md)
- [02. Операторы и выражения](01-python-tools/02_operators-n-expressions.md)
- [03. Функции: аргументы, значения по умолчанию, области видимости](01-python-tools/03_functions.md)

---

## Структура репозитория

```text
ML-PLAYBOOK/
├── 00-roadmap.md          # план изучения и чеклист тем
├── progress.md            # текущий уровень и журнал сессий
├── 01-python-tools/       # главы и практика (<nn>_<topic>.md + practice/)
├── assets/                # SVG-схемы под тёмную тему Obsidian
├── templates/             # шаблон главы (chapter.md)
└── .agents/skills/        # проектные скиллы (ml-tutor, ml-writer)
```

---

## Как устроена работа

- **Изучение и практика:** каждая тема разбирается через сократический диалог (`ml-tutor`) и закрепляется задачами с `pytest` в `practice/`.
- **Оформление:** после прохождения темы пишется самодостаточная глава по [templates/chapter.md](templates/chapter.md) (`ml-writer`) с короткими примерами, практическими ремарками и SVG-диаграммами.
- **Obsidian:** репозиторий открывается напрямую через **Open folder as vault** - настройки и плагины (`.obsidian/`) уже включены.
