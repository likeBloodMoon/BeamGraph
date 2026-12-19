---
type: reference
system: ui
researched: 2026-12-14
connects_to:
  - "[[HUD Apps (UI Apps) - Structure & app.json]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[UI Stack & CEF Architecture]]"
---
# Translations & Locales for Mods

<!-- beamgraph:status:start -->
> [!success] Checked: 19 statements, last on 2026-12-19
> 17 confirmed, 2 corrected after the check. 4 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: per-language folder system introduced in 0.39; older behaviour from 2021–2025 forum posts. Inline markers like [S1] point to the Sources list at the end of this note.


BeamNG shows UI text through translation keys: short dotted IDs such as `levels.<map>.info.title` that the game looks up in a per-language table. Mods can use keys in their UI, level `info.json` and (since 0.39) vehicle part names and config info, and can ship their own strings. Since 0.39 you do this by dropping extra JSON files into per-language folders, which the game merges. Before 0.39 a mod's locale file replaced the whole language file, so older advice says mod translations are not possible. The community translation program, where volunteers translate the base game, is a separate thing and runs on translate.beamng.com.

## How the game stores translations

- BeamNG's official translation strings are published in the MIT-licensed `BeamNG/i18n` GitHub repo, one JSON file per language code, e.g. `en-US.json`, `de_AT.json`, `sr_Cyrl.json`, `zh_Hant.json` [S1]. Language codes mix hyphens and underscores, and some carry a script tag [S1].
- Each file is a flat JSON object. The key is the full dotted ID and the value is the text (checked in `en-US.json`, about 31,000 keys) [S1].
- Main key prefixes in that file include `ui.vehicleconfig.*`, `ui.career.*`, `ui.inputActions.*`, `ui.options.*`, `ui.apps.*`, `missions.<level>.*`, `levels.<level>.*`, `vehiclesData.*` and `vehicle.*` [S1].
- HUD app keys follow `ui.apps.<app_id>.name` and `ui.apps.<app_id>.description`. Selector categories are `ui.apps.categories.<category>` (e.g. `dashboard`, `telemetry`, `debug`, `vehicle_info`, `racing`) [S1].
- Many values hold placeholders in double braces, `{{variable}}` [S1][S2].
- In GE Lua, fill a placeholder with `core_locales.contextTranslate(key, {variable = value})`. Plain `core_locales.translate(key)` treats `{{variable}}` as another key to translate, so `"Lap time: {{time}}"` comes back as `"Lap time: time"` when no key `time` exists. Both were checked in game 0.41.0.0 with the translation starter; the code is in `lua/ge/extensions/core/locales.lua`.
- Level `info.json` should normally use translation IDs for `title` and `description`, e.g. `levels.west_coast_usa.info.title` [S3].

## Shipping translations in a mod (0.39 and later)

The 0.39 release notes describe the new system [S4]:

- One folder per language, e.g. `locales/translations/en-US/`, replacing the old single file per language such as `locales/en-US.json`.
- A language folder can hold any number of translation files, and the game merges them into one table. That is how mods add strings.
- To add your own, place a file in the English folder and a file with the same name in each other language folder.
- The file name must end in `.translation.json` (or `.translations.json`). The game's loader (`lua/ge/extensions/core/locales.lua` in 0.40.6.0) lists every `*.json` in `/locales/translations/<lang>/` but keeps only names ending in those two suffixes. A plain `<lang>.json` is used only as a legacy fallback when a folder has no translation file at all, so a mod file named `my_mod.json` is ignored. Official files follow this rule: `main.translation.json`, `discover.translation.json` and so on [I1].
- Also new in 0.39: JBeam part names, slot descriptions and tuning-variable titles, and the `info.json` Configuration, Name, Description and Slogan fields accept translation keys. Literal strings still work in those fields [S4].
- The radial menu's slot names support translations since 0.39 [S4].

Suggested mod layout (paths from [S4]; file content format inferred from [S1]):

```
my_mod.zip
└─ locales/translations/
   ├─ en-US/my_mod.translation.json     {"ui.apps.my_digital_dash.name": "My Digital Dash", ...}
   ├─ de_DE/my_mod.translation.json
   └─ pl_PL/my_mod.translation.json
```

Keep keys unique to your mod (for example, include the mod's ID) so merged tables do not collide. The release notes do not say what happens when two files define the same key, so avoid reusing official keys.

## Before 0.39 (why old threads say it does not work)

- In 2021 a community modder asked to add a suffixed file such as `locales/en-US_<name>_core.json` for his mod's keys and suggested a merge scheme like `input_actions_suffix.json`. A BeamNG staff member replied that such files used to be merged years ago but no longer were [S5] (staff post).
- In 2025 a community test with `locales/en-US.json` in a map mod made the map's key work but broke every other translation, consistent with the file replacing the whole language table [S6] (community).
- Another forum reply relayed that "translations are for internal use only" [S7] (community).
- Community language-pack mods replace the game's translation files and are then picked under Settings > Language [S8] (community).

These describe pre-0.39 behaviour. The 0.39 notes do not state whether the old single-file `locales/<lang>.json` still loads [S4].

## Community Translation Program (base game)

- Translation happens on a Weblate instance at translate.beamng.com. The docs link the Weblate 4.6.2 documentation [S2].
- Each language has two components: a glossary of shared terms and the in-game strings [S2].
- Anyone can view, but proposing translations needs an account. You log in, open the BeamNG.drive project, choose the `game` component and a language, then submit suggestions [S2].
- Mentors review, approve or reject suggestions and can translate directly. Mentors apply via a form [S2]. Requirements: no ToS violations, age 18+, willing to sign an NDA, native-level speaker [S9].
- Rules: translate only languages you are fluent in, no machine translation, follow the glossary, keep `{{variable}}` placeholders, BBCode such as `[action=foo]` and HTML exactly as they are [S2].
- To use community translations in the game, enable them in the game settings, download them with the button that appears, then pick the language [S10].

## Common mistakes

- Shipping a full `locales/<lang>.json` that overrides the whole language (pre-0.39 behaviour broke all other text) [S6].
- Changing or translating `{{placeholders}}`, BBCode or HTML in strings [S2].
- Machine-translating strings for the official program [S2].
- Raw keys or `{{ txt | translate }}` showing in the UI usually means a missing key or a mod interfering. Known Issues lists such cases caused by mods [S11].

## For AI agents

- 0.39+: write `locales/translations/<lang>/<modid>.translation.json`, flat `{ "key": "text" }`. The `.translation.json` ending is required, otherwise the file is ignored. Use the same file name in every language folder. The English folder is `en-US`. Official language folders on 0.40.6.0: de_DE, en-US, es_419, es_ES, fr_FR, ja_JP, ko_KR, pl_PL, pt_BR, pt_PT, ru_RU, zh_Hans, zh_Hant.
- Use unique key prefixes containing the mod ID, and never redefine official keys.
- For HUD apps follow `ui.apps.<app_id>.name` / `.description`, and for levels `levels.<level>.info.title` / `.description`.
- Check the user's install: does `locales/translations/` exist (0.39+) or only `locales/<lang>.json` (older)? Match the folder names used there exactly (e.g. `de_DE` vs `de-DE`).
- Keep `{{...}}` placeholders intact in every language.

## Sources

- [I1] `lua/ge/extensions/core/locales.lua` and `locales/translations/*/` in the BeamNG.drive 0.40.6.0 install (read-only, file names and loader logic only): install
- [S1] BeamNG/i18n repository (README and en-US.json structure): https://github.com/BeamNG/i18n (official-github)
- [S2] How to contribute (translations): https://documentation.beamng.com/modding/translations/how-to-contribute/ (official)
- [S3] Level Metadata (info.json): https://documentation.beamng.com/modding/levels/level_formats/info/ (official)
- [S4] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S5] Flexibility of mod input actions and translation text (forum, Agent_Y BeamNG Team reply): https://www.beamng.com/posts/1372650/ (staff-post)
- [S6] Translating custom map (forum, 2025): https://www.beamng.com/posts/1868783 (community)
- [S7] Add translations for my scenario (forum): https://www.beamng.com/threads/add-translations-for-my-scenario.98629 (community)
- [S8] Ravox Turkish Language Pack (mod page): https://www.beamng.com/resources/ravox-turkish-language-pack.38332/ (community)
- [S9] Community Translation Program: https://www.beamng.com/game/community/translation-program/ (official)
- [S10] How to use community translations: https://documentation.beamng.com/modding/translations/how-to-use-community-translations/ (official)
- [S11] Known Issues: https://documentation.beamng.com/known-issues/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 17 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Mods add locales/translations/en-US/<name>.json and same-named files per language. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)). **Correction:** File names must end in .translation.json (or .translations.json); the game ignores other names in /locales/translations/<lang>/ (install 0.40.6.0: lua/ge/extensions/core/locales.lua).
- In 2025 a mod locales/en-US.json replaced the whole language table. ([community](https://www.beamng.com/posts/1868783))

**Confirmed**

- Official translations are in MIT-licensed BeamNG/i18n, one JSON per language code. ([official GitHub repo](https://github.com/BeamNG/i18n))
- Language files are flat objects of dotted keys to strings. ([official GitHub repo](https://github.com/BeamNG/i18n))
- HUD app keys use ui.apps.<id>.name/.description and ui.apps.categories.<cat>. ([official GitHub repo](https://github.com/BeamNG/i18n))
- Strings use {{variable}} placeholders that must be kept. ([official docs](https://documentation.beamng.com/modding/translations/how-to-contribute/))
- Level info.json title/description should be translation IDs like levels.<level>.info.title. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- 0.39 uses per-language folders locales/translations/<lang>/ replacing locales/<lang>.json. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Each language folder's JSON files are merged so mods can add translations. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- 0.39: JBeam part names, slot descriptions, tuning titles and info.json fields accept translation keys; literals still work. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- In 2021 staff said locale merging for mods no longer worked. ([BeamNG staff (forum)](https://www.beamng.com/posts/1372650/))
- Translation program uses Weblate at translate.beamng.com with glossary and strings components. ([official docs](https://documentation.beamng.com/modding/translations/how-to-contribute/))
- Mentors approve suggestions; requirements 18+, NDA, native speaker, no ToS violations. ([official docs](https://www.beamng.com/game/community/translation-program/))
- No machine translation; keep BBCode and HTML unchanged. ([official docs](https://documentation.beamng.com/modding/translations/how-to-contribute/))
- Community translations are enabled in settings, downloaded with a button, then selected. ([official docs](https://documentation.beamng.com/modding/translations/how-to-use-community-translations/))
- The game loads only files ending in .translation.json or .translations.json from /locales/translations/<lang>/; <lang>.json is a legacy fallback used only when a folder has no such file (game install: lua/ge/extensions/core/locales.lua). Measured: isTranslationFile() matches the two suffixes; loadLocaleFiles() falls back to <id>.json only when none match.
- Official translation files are named <name>.translation.json (main, discover, celestial, vehicleSystems, vehiclesGenerated) plus careerTutorial.translations.json (game install: locales/translations/en-US/). Measured: File listing; other language folders hold main.translation.json.
- Official language folders on 0.40.6.0: de_DE, en-US, es_419, es_ES, fr_FR, ja_JP, ko_KR, pl_PL, pt_BR, pt_PT, ru_RU, zh_Hans, zh_Hant (game install: locales/translations/). Measured: Folder listing.
- In GE Lua, core_locales.contextTranslate(key, vars) fills {{name}} placeholders, while core_locales.translate(key) translates {{name}} as a nested key (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: With the translation starter: translate('myhandle.mymod.lapTime') returned 'Lap time: time'; contextTranslate('myhandle.mymod.lapTime', {time = '1:23.4'}) returned 'Lap time: 1:23.4'.

<!-- beamgraph:sources:end -->
