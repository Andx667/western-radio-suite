# Contributing Setup & Guidelines

## Setting up the Development Environment

### 1. Clone the repository from GitHub

### 2. Install HEMTT

The latest version of HEMTT can be installed by running:

```cmd
winget install hemtt
```

## Coding Guidelines

This mod follows the same coding guidelines as the ACE3 mod, which can be found [here](https://ace3.acemod.org/wiki/development/coding-guidelines).

## Releasing

The version in `addons/main/script_version.hpp` and the release's git tag are set by hand. Release Drafter only drafts the release notes from the merged PRs' labels; it doesn't pick the version.

1. Open a PR that:
   - sets `MAJOR`, `MINOR` and `PATCH` in `addons/main/script_version.hpp`
   - renames `## [Unreleased]` in `CHANGELOG.md` to `## [X.Y.Z] - YYYY-MM-DD` and adds an empty `## [Unreleased]` above it. The version must match exactly, or `hemtt publish` fails with "No changelog entry found for version X.Y.Z".
2. After merging it, change the title of the drafted GitHub release from `Unreleased` to `vX.Y.Z`, set its tag to `vX.Y.Z`, and publish it. CI then builds the mod, attaches the zip to the release and posts the release on Discord (repo secret `DISCORD_WEBHOOK_URL`).
3. Check out the released version and run `hemtt publish`, with Steam running and logged in to an account that can update the Workshop item. It builds the mod and uploads it to the Steam Workshop, with the description from `workshop/steam_description.md` and the change notes from `CHANGELOG.md`.
