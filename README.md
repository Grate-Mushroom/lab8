# Лабораторная работа: обработка ошибок в FastAPI

## Цель
Обработать ошибки в FastAPI, настроить валидацию данных и централизованное логирование.

## Реализовано
- Пользовательские исключения и их обработчики.
- Валидация данных пользователя и единый ответ об ошибках в формате Problem Details.
- Middleware для заголовка `X-Request-ID`.
- Обработчик `HTTPException`.
- Проверка сложности пароля.
- Настройка логирования с ротацией.

## Запуск приложения

```powershell
uv run uvicorn app.main:app --reload

## Тест

...                                                                                                                                                                                                                          [100%]
======================================================================================================== warnings summary =========================================================================================================
.venv\Lib\site-packages\fastapi\testclient.py:1
  C:\Users\htneveStranger\OneDrive\Desktop\lab8\.venv\Lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
3 passed, 1 warning in 0.57s