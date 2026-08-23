# Security policy

## Supported versions

Security fixes are provided for the latest published release and the current `main` branch.

| Version | Supported |
|---|---|
| Latest release | Yes |
| Older releases | No |

## Reporting a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/nellimonix/ReelsMakerPro/security/advisories/new). Do not open a public issue for a suspected vulnerability.

Include:

- affected version or commit;
- affected component;
- reproduction steps or proof of concept;
- expected impact;
- suggested mitigation when available.

Remove unrelated credentials, OAuth tokens, client secrets, private media, private paths, and personal data. You may use placeholders while preserving the structure needed to reproduce the issue.

The maintainer will acknowledge the report, investigate it, and coordinate disclosure through the private advisory. Please allow time for a fixed release before publishing technical details.

## Credential exposure

If a Google client secrets file or OAuth token is exposed, revoke or delete the credential in Google Cloud immediately. Removing a committed secret from the latest Git revision does not invalidate it or remove it from repository history.
