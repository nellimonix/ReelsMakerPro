## Summary

Describe what changed in the code and which behavior is affected.

## Related issue

Closes #

## Change type

- [ ] Bug fix
- [ ] Feature
- [ ] Refactor
- [ ] Tests
- [ ] Documentation
- [ ] Build or CI

## Verification

List the commands and manual scenarios used to verify the change.

```text
python -m unittest discover -s tests -v
python -m compileall -q main.py ui uploader_core uploader_ui utils workers scripts
```

## User interface

Add before/after screenshots for visible UI changes, or write `Not applicable`.

## Checklist

- [ ] The change is focused and linked to an issue when appropriate.
- [ ] Tests cover new or changed behavior.
- [ ] Documentation is updated when user-facing behavior changes.
- [ ] No credentials, tokens, private paths, or personal data are included.
- [ ] Commit messages follow Conventional Commits and are written in English.
