# Western Radio Suite (western-radio-suite)

Arma 3 mod built on CBA and ACRE2 (ACE optional), packaged with HEMTT. It runs inside large modsets next to other mods and must load cleanly beside them; other mods and missions should be able to build on it.

- **Prefix**: `wrs` (globals `wrs_<component>_*`, classnames `wrs_*`)
- **ACRE2 radio classnames** start with `ACRE_WRS_` (e.g. `ACRE_WRS_PRC119F`): ACRE2 only recognises inventory radios whose classname starts with `ACRE`. Everything else keeps `wrs_`.
- **Docs**: `docs/` (MkDocs, published to <https://andx667.github.io/western-radio-suite/>); real-radio specs in `docs/research.md`, open work in GitHub issues
- **Hard dependencies**: CBA_A3, ACRE2
- **Scope**: western military radios that ACRE2 doesn't have, on ACRE2's own feature set; no gameplay features beyond what ACRE2's radios do, except optional batteries (off by default, added on players' request, ported from M3TR Radio Suite through Civilian Radio Suite). Values follow the real radio (`docs/research.md`) where ACRE2 has a parameter for them; where ACRE2 can't model something (HF skywave), the radio is limited to what it can, and the docs say so.
- **Assets**: Sketchfab models, each credited wherever the mod is published (see `assets/README.md`):
  - AN/PRC-119F: "RT-1523 Military Radio" by skyline5gtr, CC BY 4.0 — SINCGARS receiver-transmitter
  - AN/PRC-150(C): "Harris Falcon 2 Military Radio" by Arbuzz747, CC BY 4.0 — Harris RF-5800H-MP
  - PRC-2080+: "radio pcr-2080" by VFX Stevenz, CC BY 4.0 — Barrett VHF handheld
  - SEM 35 and its backpack: "Military/Tactical Radio & Backpack" by Neslihan Çakmak, CC BY 4.0 — Bundeswehr VHF manpack
  - PRC-2080+ twin vehicle dock: "Military Radio" by StudioUp, CC BY 4.0 — two vehicle amplifier stacks, used as the PRC-2080+'s station
  - AN/PRQ-7: "Aviation CSEL Radio" by Joseph Montalvo, CC BY 4.0 — Boeing CSEL survival radio
  In-game names use the real designations (AN/PRC-119F), like ACRE2 (e.g. AN/PRC-152). Promo images: `tools/promo/build_promo.py`.
- **Origin**: infrastructure, model pipeline and `addons/common` copied from Russian Radio Suite (1.0.1), whose common is M3TR Radio Suite's `m3trs_common` cut down to ACRE2's own feature set. The mods don't depend on each other.

## Guiding principles

When a rule below conflicts with these, these win.

1. **Smallest change that solves the problem.** Targeted fixes over rewrites. Don't refactor, rename or reformat code outside the task; propose it separately.
2. **Simple over clever.** No new abstraction layers, generic managers or configurability nobody asked for. A helper earns its place when it is used in several places today.
3. **Reuse before you write.** If CBA, ACE or vanilla already provides it, use that. The repo should only contain what is specific to this mod.
4. **Be a good neighbour.** Expose behaviour through documented functions and events, never break other mods' configs or globals, keep public contracts stable.
5. **Match the surroundings.** Follow the patterns of the file and component you are editing.
6. **Done means verified and documented.** `hemtt check` passes, docs and changelog are updated, and the PR says what was and wasn't tested in-game.

If a task is ambiguous or seems to need a large change, propose the approach and a smaller alternative before writing code.

## CBA and ACE as the baseline

| Need | Use |
|---|---|
| Init and class event handlers | CBA XEH (`XEH_preInit`, `XEH_postInit`, `CfgEventHandlers.hpp`) |
| Function compilation | `PREP(...)` in `XEH_PREP.hpp` |
| Settings | `CBA_fnc_addSetting` — no custom params dialogs or hard-coded toggles |
| Keybinds | `CBA_fnc_addKeybind` |
| Networking, reacting to change | CBA events (`localEvent`, `serverEvent`, `targetEvent`, `globalEvent`, `globalEventJIP`) — not `remoteExec` or `publicVariable` polling |
| Delays and waiting | `CBA_fnc_waitAndExecute`, `CBA_fnc_waitUntilAndExecute`, `CBA_fnc_execNextFrame` |
| Repeated checks | `CBA_fnc_addPerFrameHandler` with an interval, removed when done |
| Interactions, progress bars | ACE interaction menu, `ace_common_fnc_progressBar` |
| Cargo, dragging, medical, arsenal | The ACE component's public functions and config entries |

Search CBA, ACE and this repo's common addon before writing a helper. Don't depend on third-party functions that aren't marked public.

## Public API and events

Other mods, missions and Zeus users depend on these. Treat them as a contract.

- A function is public only if its header says `Public: Yes`. Everything else is internal.
- Public functions and events are documented for users with arguments, return value, example and locality.
- API events are named `QGVAR(API_<somethingHappened>)` (past tense) and fire when a state change completes, from the machine where it happened.
- Event arguments are plain, stable values (objects, strings, numbers, arrays), not internal structures.
- **Append-only**: new arguments go at the end with a default in `params`; never reorder or change meaning.
- **Deprecate, don't break**: keep the old name working, log `WARNING_1`, mark it in header and docs, add a `deprecated` changelog entry, remove it no earlier than the next major version.
- Never write to another mod's variables or functions except through their documented API.
- Compat addons live in `addons/compat_<mod>/`, list the other mod in `requiredAddons[]` and set `skipWhenMissingDependencies = 1`. Non-compat addons don't depend on optional mods.
- Patch other configs by inheritance with the smallest override; don't `delete` classes you don't own.
- Detect optional mods once at init with `isClass (configFile >> "CfgPatches" >> "<addon>")` and cache the result.

## Coding guidelines

Follow the ACE3 coding guidelines: <https://ace3.acemod.org/wiki/development/coding-guidelines>

- Component layout: `addons/<component>/` with `$PBOPREFIX$`, `config.cpp`, `script_component.hpp`, XEH files, `functions/fnc_*.sqf`, `README.md`.
- Macros (`GVAR`, `QGVAR`, `EGVAR`, `FUNC`, `EFUNC`, `QPATHTOF`) instead of hardcoded prefixed strings.
- Every function has the ACE header (`Author`, description, `Arguments`, `Return Value`, `Example`, `Public`).
- Typed `params` with defaults; `private` for every local; 4 spaces, no tabs.
- User-facing text only via `stringtable.xml`. Exception: the radio's display texts (`CHANNEL`, `FREQUENCY`, page titles) copy the real radio's display and stay untranslated.
- Guard clauses with `exitWith` — inside `if/then` it only exits that block.
- CBA log macros instead of `diag_log`; no RPT spam in normal operation.

## Locality, networking and performance

- Costs multiply by every client and every frame: no scheduled polling loops, no `onEachFrame`, no unnecessary `spawn`.
- Prefer events over polling. If a per-frame check is needed, use a PFH with an interval and remove it afterwards. Remove JIP events that are no longer needed.
- Server logic behind `isServer`, UI and player logic behind `hasInterface`. Send work to the owner with `CBA_fnc_targetEvent`.
- Keep network traffic small: one event with the needed data, not one per unit per tick.

## Documentation

- **`addons/<component>/README.md`** — for developers: how it works and why.
- **Function headers and comments** — comments explain constraints and workarounds, not what the code does.
- **User docs** — for mission makers: what it does, settings, public functions and events, in plain language.

A behaviour change without matching docs updates is incomplete.

## Git workflow

- Never commit directly to the default branch; work on a feature branch and merge via PR.
- Branch names: `<type>/<component>-<short-description>`, type is `feature`, `fix`, `docs`, `refactor`, `compat` or `ci`.
- One topic per branch and PR; formatting and unrelated fixes get their own PR.
- Commit messages and PR titles: `Component - Add|Fix|Change|Remove {changes}`.
- Keep the branch current with the default branch before review.

## Pull requests

- Follow `.github/PULL_REQUEST_TEMPLATE.md` if present. Title format as above; it becomes the release note, so write it for players.
- Description: one bullet per change, plus a list of what is untested or open (e.g. "not tested on a dedicated server").
- One changelog label: `changelog/added|changed|deprecated|removed|fixed|security`, or `ignore-changelog` for changes without user impact.
- Open larger work early as a draft. Merge only with passing CI and a review.

## Changelog and versioning

- `CHANGELOG.md` follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [SemVer](https://semver.org/).
- Every user-visible PR adds a line under `## [Unreleased]`: `* Component - Fix … (#<PR>) by <author>`. The section matches the label.
- **Major**: removing or renaming public functions, events, settings, mission-used classnames. **Minor**: new features, public API, settings, deprecations. **Patch**: fixes without contract changes.
- Don't bump the version in feature PRs unless asked.

## Verification

1. `hemtt check` passes with no new errors or warnings; fix lints instead of suppressing them.
2. Run the repo's CI checks locally where possible.
3. Re-read the diff: minimal, only intended files, docs and changelog updated.
4. State in the PR what needs in-game testing (local host vs. dedicated server, JIP) instead of claiming it works.

## Don'ts

- No rewrites of working components without an agreed issue.
- No new dependencies beyond CBA/ACRE outside compat addons (ACE goes in a compat addon too).
- No `remoteExec`/`publicVariable` where a CBA event fits; no scheduled polling.
- No public functions or events "just in case".
- No unrelated formatting changes in functional PRs.
