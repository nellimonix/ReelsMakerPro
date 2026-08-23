# Contributing to ReelsMakerPro

Thank you for improving ReelsMakerPro. Bug reports, feature proposals, documentation, tests, and code contributions are welcome.

## Before starting

1. Search [Issues](https://github.com/nellimonix/ReelsMakerPro/issues) and [Discussions](https://github.com/nellimonix/ReelsMakerPro/discussions).
2. Use an Issue Form for bugs and feature requests.
3. For a substantial change, discuss the design before writing the implementation.
4. Never publish OAuth tokens, client secrets, private media, private paths, or personal data.

## Development environment

The supported development environment is Windows 10/11 x64 with Python 3.11. Follow the [source setup](README.md#running-from-source) and use the CPU Torch version from the README unless the change specifically targets CUDA.

## Branches

Use a descriptive branch name:

- `fix/...` for bug fixes;
- `feat/...` for features;
- `docs/...` for documentation;
- `test/...` for tests;
- `chore/...` for maintenance and dependencies.

Do not prefix branches with `codex/`.

## Commit messages

Write commit subjects and bodies in English and follow Conventional Commits:

```text
<type>(<scope>): <summary>
```

Examples:

```text
fix(whisper): preload torch runtime before PyQt
feat(ui): add processing preset selector
test(release): cover contributor table generation
docs(readme): clarify external build requirements
```

Describe what changed and where. Do not include user identities, machine names, private paths, incident-specific infrastructure, or generated-by notices.

## Tests

Run the checks before opening a pull request:

```powershell
python -m unittest discover -s tests -v
python -m compileall -q main.py ui uploader_core uploader_ui utils workers scripts
```

Changes to packaging should also run the relevant `scripts/build_release.ps1` variant. Changes to video processing should include a minimal manual FFmpeg scenario and must not add copyrighted or private sample media to the repository.

## Pull requests

- Keep each pull request focused on one concern.
- Link the related issue with `Closes #123` when applicable.
- Explain verification commands and manual checks.
- Include screenshots for visible UI changes.
- Update both English and Russian documentation when changing user-facing instructions.
- Confirm that CI is green before requesting review.

By contributing, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
