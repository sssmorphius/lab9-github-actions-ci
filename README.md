# Лабораторная работа №9: Интеграция автоматизированных тестов в CI/CD (GitHub Actions)

Репозиторий для демонстрации автоматического запуска модульных тестов `pytest` при каждом `push` / `pull_request` с помощью GitHub Actions (`.github/workflows/run-tests.yml`).

- **Студент:** Гридасов Альберт Владимирович (группа 231-339)
- **Дисциплина:** Тестирование программного обеспечения

## Локальный запуск тестов

```bash
Commit changes
pip install -r requirements.txt
pytest -v --cov=calculator --cov-report=term-missing
```
