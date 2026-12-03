# Окружение студии

Измерено 2026-12-03 в ветке `arena/d14084de-supadupa`.

## Репозиторий

- `trappedg1-hub/Supadupa-`, публичный, ветка по умолчанию `main`.
- Один коммит `08b8fcf` «Initial commit», один файл `README.md` (12 байт).
- Issues, pull requests, releases: нет.

## Машина

| Что | Значение |
|---|---|
| Python | 3.11.2 |
| Node.js | 22.22.3, npm 10.9.8 |
| ImageMagick | 6.9.11-60 (`convert`; `magick` отсутствует) |
| CPU / RAM | 2 ядра / 3 ГБ |
| Диск | 20 ГБ свободно |
| ffmpeg | нет |

## Python-окружение

`.venv/` в корне репозитория, в Git не коммитится.

- Pillow 13.0.0
- numpy 2.4.6

Не установлены и понадобятся под конкретные задачи: OpenCV (регистрация и
поиск лица), scipy / scikit-image (фильтры, скелет), ffmpeg (видео-превью).

## Инструменты

| инструмент | что делает |
|---|---|
| `tools/measure.py` | сетка с подписями, кроп, увеличение, проверка боксов |
| `tools/paste.py` | вклейка с регистрацией: подобное преобразование по двум точкам, эллиптическая маска с растушёвкой, подгонка тона, отчёт JSON |

## Vercel

- Аккаунт подключён: `trappedg1-hub`, команда `team_cZY1Fk7Y66kaVzXepbiQyaOn`,
  флаг `limited: true`.
- `list_projects` работает: `limit` передаётся числом (50), а не строкой —
  раньше падал именно на типе.
- Проекты: `twitch-clicker` (vite, GitHub `Twitch-clicker-`, продакшен
  `twitch-clicker.vercel.app`, READY) и `idle` (приватный репозиторий `Idle`,
  последний деплой в ERROR). Подробности — `docs/PRODUCT.md`.

Окружение восстанавливается после пересоздания песочницы:
`python3 -m venv .venv && .venv/bin/pip install pillow numpy`
(Pillow 13.0.0, numpy 2.4.6; Python 3.11.2).
После восстановления песочницы проверять `git log` до коммита: снапшот
может вернуть `.git` к раннему состоянию при живом рабочем дереве —
ветка разойдётся с remote (лечится `git reset --mixed origin/<ветка>`).
