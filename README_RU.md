<div align="center">
  <h1>ReelsMakerPro</h1>
  <p><a href="README.md">English</a> · <strong>Русский</strong></p>
</div>

![Интерфейс ReelsMakerPro](resources/banner.png)

<div align="center">
  <p>
    <a href="https://github.com/nellimonix/ReelsMakerPro/releases/latest"><img alt="Последний релиз" src="https://img.shields.io/github/v/release/nellimonix/ReelsMakerPro?sort=semver&display_name=tag&style=flat-square&logo=github"></a>
    <a href="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/tests.yml"><img alt="Тесты" src="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/tests.yml/badge.svg?branch=main&event=push"></a>
    <a href="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/release.yml"><img alt="Сборка релиза" src="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/release.yml/badge.svg?event=push"></a>
  </p>
  <p>
    <a href="https://github.com/nellimonix/ReelsMakerPro/releases"><img alt="Количество скачиваний" src="https://img.shields.io/github/downloads/nellimonix/ReelsMakerPro/total?style=flat-square&logo=github&label=downloads"></a>
    <a href="https://github.com/nellimonix/ReelsMakerPro/blob/main/LICENSE"><img alt="Лицензия" src="https://img.shields.io/github/license/nellimonix/ReelsMakerPro?style=flat-square"></a>
    <img alt="Python 3.11" src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white">
    <img alt="Windows 10 и 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4?style=flat-square&logo=windows11&logoColor=white">
    <a href="https://github.com/nellimonix/ReelsMakerPro/stargazers"><img alt="Звёзды GitHub" src="https://img.shields.io/github/stars/nellimonix/ReelsMakerPro?style=flat-square&logo=github"></a>
  </p>
  <p>Windows-приложение для пакетной обработки вертикальных видео, генерации субтитров и публикации на YouTube.</p>
  <p>
    <a href="#возможности">Возможности</a> ·
    <a href="#быстрый-старт">Быстрый старт</a> ·
    <a href="#системные-требования">Требования</a> ·
    <a href="#youtube-api">YouTube API</a> ·
    <a href="#диагностика">Диагностика</a>
    <br>
    <a href="#запуск-из-исходного-кода">Запуск из кода</a> ·
    <a href="#тесты">Тесты</a> ·
    <a href="#сборка-exe">Сборка EXE</a> ·
    <a href="#структура-проекта">Структура</a> ·
    <a href="#автоматические-релизы">Релизы</a>
  </p>
</div>

## Возможности

- пакетная обработка видео и подготовка формата Reels/TikTok `1080×1920`;
- фильтры, цветокоррекция, обрезка, масштабирование, размытие фона и оверлеи;
- изменение скорости, зум-эффекты, управление аудиодорожками и очистка метаданных;
- импорт SRT и автоматическая генерация субтитров через Whisper;
- скачивание видео через yt-dlp;
- генерация заголовков, описаний и тегов;
- загрузка роликов, плейлистов и публикация по расписанию через YouTube API.

## Быстрый старт

1. Откройте страницу [последнего релиза](https://github.com/nellimonix/ReelsMakerPro/releases/latest).
2. Скачайте подходящий EXE:

   | Вариант | Для чего подходит | Внешние инструменты |
   |---|---|---|
   | `packed.exe` | Обычный запуск — рекомендуемый вариант | FFmpeg, FFprobe и yt-dlp уже внутри |
   | `external.exe` | Меньший EXE и собственные версии инструментов | Нужны FFmpeg, FFprobe и yt-dlp в `PATH` |
   | `debug_packed.exe` | Диагностика со встроенными инструментами | Уже внутри, открывается консоль |
   | `debug_external.exe` | Диагностика внешнего окружения | Нужны инструменты в `PATH`, открывается консоль |

3. Запустите EXE. Установка приложения не требуется.

При первом использовании Whisper выбранная модель загружается автоматически. Для моделей `medium` и `large` потребуется заметно больше памяти, места на диске и времени обработки; для начала лучше использовать `tiny` или `base`.

## Системные требования

| Компонент | Требование |
|---|---|
| ОС | Windows 10/11 x64 |
| Интернет | Нужен для загрузки Whisper-моделей, скачивания видео и работы с YouTube API |
| FFmpeg и yt-dlp | Уже включены в `packed`; для `external` и запуска из кода должны быть доступны в `PATH` |
| Python | Версия 3.11 нужна только для запуска из исходного кода |

Проверка внешних инструментов:

```powershell
ffmpeg -version
ffprobe -version
yt-dlp --version
```

## Запуск из исходного кода

Команды ниже рассчитаны на Windows PowerShell. Запускайте приложение из корня репозитория — от этого каталога разрешаются пути к ресурсам и конфигурации.

### 1. Клонирование и виртуальное окружение

```powershell
git clone https://github.com/nellimonix/ReelsMakerPro.git
Set-Location ReelsMakerPro
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

### 2. Установка Python-зависимостей

CPU-конфигурация совпадает с официальной release-сборкой:

```powershell
python -m pip install torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install --requirement requirements.txt
```

Для CUDA используйте команду из [конфигуратора PyTorch](https://pytorch.org/get-started/locally/), совместимую с Python 3.11, вместо установки CPU-версии.

### 3. Проверка окружения и запуск

```powershell
python -c "from utils.torch_compat import preload_torch_runtime; preload_torch_runtime(); from PyQt5.QtWidgets import QApplication; import torch; print(torch.__version__)"
python main.py
```

Если PowerShell запрещает активацию виртуального окружения, для текущего окна можно выполнить:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## YouTube API

Для загрузки видео требуется OAuth-клиент Google для настольного приложения и файл client secrets. Пошаговая настройка описана в [русской инструкции по YouTube API](instruction_RU.md). Каталог `config/` содержит локальные учётные данные и исключён из Git.

## Тесты

Локальный запуск unit-тестов и проверки синтаксиса:

```powershell
python -m unittest discover -s tests -v
python -m compileall -q main.py ui uploader_core uploader_ui utils workers scripts
```

Workflow `Tests` выполняет эти проверки для каждого push в `main` и каждого pull request. Release workflow дополнительно проверяет импорт PyTorch после PyQt и наличие `c10.dll` внутри каждого EXE.

## Сборка EXE

Используйте тот же PowerShell-скрипт, который запускается в GitHub Actions:

```powershell
python -m pip install --requirement requirements-build.txt
$version = (Get-Content .\resources\version.txt -Raw).Trim()
.\scripts\build_release.ps1 -Variant external -Version $version
```

Результат появится в `release-assets/`. Доступные значения `-Variant`: `packed`, `external`, `debug_packed`, `debug_external`.

Для `packed` и `debug_packed` заранее создайте каталог `bin/` и положите в него:

```text
bin/
├── ffmpeg.exe
├── ffprobe.exe
└── yt-dlp.exe
```

## Структура проекта

| Путь | Назначение |
|---|---|
| `main.py` | Точка входа и инициализация приложения |
| `ui/` | Главное окно и элементы интерфейса |
| `workers/` | Фоновая обработка видео |
| `utils/` | FFmpeg, Whisper, пути, файлы и общие константы |
| `uploader_core/` | Авторизация, конфигурация и логика YouTube API |
| `uploader_ui/` | Интерфейс загрузки на YouTube |
| `resources/` | Иконки, баннер, темы и версия приложения |
| `scripts/` | Локальная сборка и генерация release notes |
| `tests/` | Unit-тесты |
| `.github/workflows/` | Автоматические тесты и публикация релизов |

## Автоматические релизы

Push SemVer-тега вида `1.2.0` или `v1.2.0` запускает сборку четырёх вариантов приложения. Workflow проверяет импорты, содержимое PyInstaller-архива, формирует таблицы изменений и контрибьюторов, а затем публикует GitHub Release.

```powershell
git tag 1.2.0
git push origin 1.2.0
```

## Диагностика

- `WinError 1114` или ошибка `c10.dll`: установите последнюю версию приложения; актуальные сборки предварительно загружают Torch runtime до PyQt и проверяют DLL при упаковке.
- Не найден FFmpeg или yt-dlp: используйте `packed.exe` либо добавьте инструменты в `PATH` и перезапустите терминал.
- Whisper долго запускается: первый запуск включает загрузку модели; выберите `tiny` или `base` для быстрой проверки.
- Для подробного лога используйте соответствующий `debug_*.exe` и приложите вывод консоли к [форме сообщения об ошибке](https://github.com/nellimonix/ReelsMakerPro/issues/new/choose).

## Участие, безопасность и поддержка

- Перед отправкой pull request прочитайте [CONTRIBUTING.md](CONTRIBUTING.md).
- В [SUPPORT.md](SUPPORT.md) описано, когда использовать Discussions, а когда Issues.
- Уязвимости отправляйте приватно по правилам из [SECURITY.md](SECURITY.md).
- Проект распространяется по лицензии [MIT](LICENSE).
