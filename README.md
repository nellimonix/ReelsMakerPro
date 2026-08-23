<div align="center">
  <h1>ReelsMakerPro</h1>
  <p><strong>English</strong> · <a href="README_RU.md">Русский</a></p>
</div>

![ReelsMakerPro interface](resources/banner.png)

<div align="center">
  <p>
    <a href="https://github.com/nellimonix/ReelsMakerPro/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/nellimonix/ReelsMakerPro?sort=semver&display_name=tag&style=flat-square&logo=github"></a>
    <a href="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/tests.yml/badge.svg?branch=main&event=push"></a>
    <a href="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/release.yml"><img alt="Release build" src="https://github.com/nellimonix/ReelsMakerPro/actions/workflows/release.yml/badge.svg?event=push"></a>
  </p>
  <p>
    <a href="https://github.com/nellimonix/ReelsMakerPro/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/nellimonix/ReelsMakerPro/total?style=flat-square&logo=github&label=downloads"></a>
    <a href="https://github.com/nellimonix/ReelsMakerPro/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/github/license/nellimonix/ReelsMakerPro?style=flat-square"></a>
    <img alt="Python 3.11" src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white">
    <img alt="Windows 10 and 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4?style=flat-square&logo=windows11&logoColor=white">
    <a href="https://github.com/nellimonix/ReelsMakerPro/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/nellimonix/ReelsMakerPro?style=flat-square&logo=github"></a>
  </p>
  <p>A Windows desktop application for batch-processing vertical videos, generating subtitles, and publishing to YouTube.</p>
  <p>
    <a href="#features">Features</a> ·
    <a href="#quick-start">Quick start</a> ·
    <a href="#system-requirements">Requirements</a> ·
    <a href="#youtube-api">YouTube API</a> ·
    <a href="#troubleshooting">Troubleshooting</a>
    <br>
    <a href="#running-from-source">Run from source</a> ·
    <a href="#tests">Tests</a> ·
    <a href="#building-an-exe">Build an EXE</a> ·
    <a href="#project-structure">Structure</a> ·
    <a href="#automated-releases">Releases</a>
  </p>
</div>

## Features

- Batch video processing and Reels/TikTok output at `1080×1920`.
- Filters, color correction, cropping, scaling, blurred backgrounds, and overlays.
- Speed controls, zoom effects, audio mixing, and metadata removal.
- SRT import and automatic subtitle generation with Whisper.
- Video downloads through yt-dlp.
- AI-assisted title, description, and tag generation.
- YouTube uploads, playlists, privacy controls, and scheduling.

## Quick start

1. Open the [latest release](https://github.com/nellimonix/ReelsMakerPro/releases/latest).
2. Download the appropriate EXE:

   | Variant | Recommended use | External tools |
   |---|---|---|
   | `packed.exe` | Normal use — recommended | FFmpeg, FFprobe, and yt-dlp are included |
   | `external.exe` | Smaller EXE with your own tool versions | FFmpeg, FFprobe, and yt-dlp must be in `PATH` |
   | `debug_packed.exe` | Diagnostics with bundled tools | Tools are included; a console window is shown |
   | `debug_external.exe` | Diagnostics for an external toolchain | Tools must be in `PATH`; a console window is shown |

3. Run the EXE. No installation is required.

Whisper downloads the selected model on first use. The `medium` and `large` models require substantially more memory, disk space, and processing time; start with `tiny` or `base`.

## System requirements

| Component | Requirement |
|---|---|
| Operating system | Windows 10/11 x64 |
| Internet access | Required for Whisper model downloads, online video downloads, and the YouTube API |
| FFmpeg and yt-dlp | Included in `packed`; required in `PATH` for `external` and source runs |
| Python | Version 3.11, only when running from source |

Check external tools with:

```powershell
ffmpeg -version
ffprobe -version
yt-dlp --version
```

## Running from source

The commands below target Windows PowerShell. Run the application from the repository root because resources and configuration paths are resolved from that directory.

### 1. Clone and create a virtual environment

```powershell
git clone https://github.com/nellimonix/ReelsMakerPro.git
Set-Location ReelsMakerPro
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

### 2. Install Python dependencies

The CPU configuration below matches the official release build:

```powershell
python -m pip install torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install --requirement requirements.txt
```

For CUDA, use a Python 3.11-compatible command from the [PyTorch installation selector](https://pytorch.org/get-started/locally/) instead of installing the CPU build.

### 3. Validate and run

```powershell
python -c "from utils.torch_compat import preload_torch_runtime; preload_torch_runtime(); from PyQt5.QtWidgets import QApplication; import torch; print(torch.__version__)"
python main.py
```

If PowerShell blocks virtual environment activation, allow it for the current window:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## YouTube API

YouTube uploads require a Google OAuth desktop client and its client secrets JSON file. Follow the [YouTube API setup guide](instruction.md). The local `config/` directory contains credentials and is excluded from Git.

## Tests

Run the unit tests and syntax checks locally:

```powershell
python -m unittest discover -s tests -v
python -m compileall -q main.py ui uploader_core uploader_ui utils workers scripts
```

The `Tests` workflow runs these checks for every push to `main` and every pull request. The release workflow additionally verifies importing PyTorch after PyQt and checks that `c10.dll` is present in every EXE.

## Building an EXE

Use the same PowerShell script as GitHub Actions:

```powershell
python -m pip install --requirement requirements-build.txt
$version = (Get-Content .\resources\version.txt -Raw).Trim()
.\scripts\build_release.ps1 -Variant external -Version $version
```

The result is written to `release-assets/`. Valid `-Variant` values are `packed`, `external`, `debug_packed`, and `debug_external`.

For `packed` and `debug_packed`, create `bin/` first and add:

```text
bin/
├── ffmpeg.exe
├── ffprobe.exe
└── yt-dlp.exe
```

## Project structure

| Path | Purpose |
|---|---|
| `main.py` | Application entry point and initialization |
| `ui/` | Main window and interface components |
| `workers/` | Background video processing |
| `utils/` | FFmpeg, Whisper, paths, files, and shared constants |
| `uploader_core/` | Authentication, configuration, and YouTube API logic |
| `uploader_ui/` | YouTube upload interface |
| `resources/` | Icons, banner, themes, and application version |
| `scripts/` | Local build and release-note generation |
| `tests/` | Unit tests |
| `.github/workflows/` | Automated tests and release publication |

## Automated releases

Pushing a SemVer tag such as `1.2.0` or `v1.2.0` builds all four application variants. The workflow validates imports and PyInstaller contents, generates change and contributor tables, and publishes a GitHub Release.

```powershell
git tag 1.2.0
git push origin 1.2.0
```

## Troubleshooting

- `WinError 1114` or a `c10.dll` error: install the latest release. Current builds preload the Torch runtime before PyQt and validate the DLL during packaging.
- FFmpeg or yt-dlp is missing: use `packed.exe`, or add the external tools to `PATH` and restart the terminal.
- Whisper takes a long time to start: the first run downloads a model; use `tiny` or `base` for a quick check.
- For detailed logs, run the matching `debug_*.exe` and attach the console output to a [bug report](https://github.com/nellimonix/ReelsMakerPro/issues/new/choose).

## Contributing, security, and support

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.
- Use [SUPPORT.md](SUPPORT.md) to choose between Discussions and Issues.
- Report vulnerabilities privately according to [SECURITY.md](SECURITY.md).
- This project is distributed under the [MIT License](LICENSE).
