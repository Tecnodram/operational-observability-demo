# Security Policy

## Public Repository Safety

This repository is designed for public review without exposing credentials, local-only data, or non-public project material.

Do not commit:

- Real API tokens.
- Real `.env` files.
- Private observability environment IDs or tenant URLs.
- Authorization headers containing real values.
- Screenshots with visible tokens, private URLs, browser profiles, email addresses, or local paths.
- Non-public planning notes or process material.
- Executables, packaged builds, local databases, license state, or generated artifacts.

## Configuration

Use `.env.example` for safe placeholders and keep real values in a local `.env` file that remains ignored by Git.

If a token was ever pasted into source control, rotate it immediately in the provider console and replace the repository history before publishing.

## Screenshot Hygiene

Before publishing screenshots:

- Redact browser address bars.
- Redact account avatars and email addresses.
- Remove local filesystem paths.
- Remove private environment IDs.
- Prefer cropped views that show the technical result without exposing workspace context.

## Reporting Issues

Open a GitHub issue only for public-safe bugs or documentation improvements. Do not paste secrets into issues, pull requests, comments, or screenshots.
