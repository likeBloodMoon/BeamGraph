---
type: reference
system: lua
researched: 2026-12-14
connects_to:
  - "[[Lua Extensions & Script Mods]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Triggers2 & Interaction Maps]]"
  - "[[Hotkeys & Debug Overlays]]"
---
# Custom Input Actions & Key Bindings

<!-- beamgraph:status:start -->
> [!success] Checked: 20 statements, last on 2026-12-14
> 19 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: features dated 0.7.0.0 and 0.25 on the pages; pages modified 2022–2026. Inline markers like [S1] point to the Sources list at the end of this note.

When a mod needs a key (or button, or axis) to do something, it defines an action in a JSON file and separately ships a binding that ties a control on a device to that action. The action says what Lua runs and where. The binding says which key. Action maps decide which bindings are active and in what priority. Use this note to add a hotkey for a GE script mod, or a vehicle-only control (winch, cannon, light bar) for a vehicle mod.

## Words

- Control: one key, button or axis. Action: an in-game activity. Binding: control → action(s). Action map: a group of bindings switched and prioritised together. InputMap: a file with one controller's bindings [S1].
- Default inputmaps are `.json`. A user's changes are stored as `.diff` (added, removed or changed bindings relative to the defaults) [S1][S2].

## 1. Defining actions

Regular (global) actions:
- Folder: `lua/ge/extensions/core/input/actions/*.json`. A mod adds its own new file there (e.g. `myMod.json`) and the actions appear in Options → Controls [S3].
- Categories are defined in `lua/ge/extensions/core/input/categories.lua` [S3].

Vehicle-specific actions (active only while that vehicle is driven):
- `vehicles/<vehicle_dir>/input_actions.json`, plus any `input_actions*.json` in the same folder. Since 0.7.0.0 the game reads all matching files, so add a suffixed file instead of replacing the original [S3][S4].

Keys of one action (the action name is the object key):

| Key | Required | Meaning |
|---|---|---|
| `title`, `desc` | yes | short name; description of about one sentence [S3] |
| `order` | yes | menu order, lower first [S3] |
| `cat` | yes for regular, optional vehicle-specific (default `"vehicle_specific"`) | category, cosmetic [S3] |
| `isBasic` | no (default `true`) | `false` hides it unless "List advanced bindings too" is ticked [S3] |
| `isCentered` | no (default `false`) | `false` → 0..1, `true` → -1..+1 [S3] |
| `ctx` | no (regular default `"tlua"`, vehicle default `"vlua"`) | where the code runs [S3] |
| `actionMap` | no (regular `"Normal"`, vehicle `"VehicleSpecific"`) | which action map gets the binding [S3] |
| `onDown`, `onUp`, `onChange`, `onRelative` | at least one | Lua code strings; axes only fire `onChange`; `onRelative` is for mouse movement [S3] |

Contexts: `tlua` (game engine Lua), `vlua` (active vehicle), `bvlua` (all vehicles), `elua` (async engine Lua, legacy/special). `ui`, `ts` and `slua` are deprecated [S3].

The game replaces these placeholders in the code string: `VALUE` (1 down, 0 up, float on change), `FILTERTYPE` (0 key, 1 pad, 2 direct), `PLAYER` (multiseat index), plus `ANGLE`, `LOCKTYPE`, `OSCLOCKHP` and `VEHICLEID` [S3][S4].

Example (own code), `lua/ge/extensions/core/input/actions/myAuthor_hello.json`:

```json
{
  "myAuthor_hello_toggle": {
    "cat": "gameplay",
    "order": 1,
    "title": "Toggle Hello overlay",
    "desc": "Shows or hides the Hello mod overlay.",
    "ctx": "tlua",
    "onDown": "myAuthor_hello.toggle()"
  }
}
```

`"gameplay"` is a placeholder category. Pick a real one from `categories.lua` in the install.

## 2. Making the action do something (vehicle side)

- The simplest way is to set an electrics value, e.g. `onChange` → `electrics.values.myInput = VALUE`, then reference it from JBeam (`"inputSource"` in hydros, `"control"` in thrusters) [S4]. Electrics basics are in [[Vehicle Lua (vlua) & Electrics]].
- You can also call vehicle Lua directly, e.g. `input.event(...)` [S4], or a function exported from `vehicles/<vehicle>/lua/<file>.lua` [S4]. See [[Lua Extensions & Script Mods]].
- Clickable cabin controls use `*.interaction.json` (same action-code format, `fileversion` 2, `actions` object), linked from JBeam `triggerEventLinks2` [S5]. The JBeam side is in [[Triggers2 & Interaction Maps]].
- The official reference example is the `cannon` vehicle (`content/vehicles/cannon.zip` in the install) [S4].

## 3. Action maps

- Default priority (top wins): GlobalActionMap, MenuActionMap, GuiActionMap, (pushed maps go here), VehicleSpecificActionMap, VehicleCommonActionMap, NormalActionMap [S6].
- An `actionMap` value `"FunStuff"` creates `FunStuffActionMap`. Custom maps start inactive. Push one from GE Lua with `scenetree.findObject("FunStuffActionMap"):push()` and remove it with `:pop()` [S6].
- `"MenuIndependent"` gives the action its own map [S3].
- Debug: run `dump(ActionMap:getList())` in the GE console [S6].

## 4. Shipping default bindings

- File names are `<device><Suffix>.json`, where device is `keyboard`, `mouse`, `xidevice`, `joystick`, `wheel`, `gamepad`, `vinput`, or an 8-hex pidvid. The optional suffix exists since 0.25 so mods don't collide (e.g. `keyboardMyMod.json`) [S2][S4].
- Regular bindings go in `settings/inputmaps/*.json`, vehicle bindings in `vehicles/<vehicle_dir>/inputmaps/*.json` [S2].
- Content: a JSON object with a `"bindings"` array. Each entry has `"action"` and `"control"`, and optionally `"filterType"` and others [S2].
- Recommended workflow: bind the action in Options → Controls, take the `.diff` the game writes to the user folder (`settings/inputmaps/…`), rename it to `.json` with a suffix, and put it in the mod [S2][S4].
- Deleting all `.diff` files resets a user to the defaults [S2].

## Common mistakes

- Overriding the stock `input_actions.json`. It breaks with game updates; add a suffixed file instead [S3][S4].
- Non-unique action names. Names must be globally unique for regular actions and unique per vehicle for vehicle actions [S3].
- Shipping no binding file. Users then have to bind the action manually before anything works [S3][S4].
- Using `onDown`/`onUp` for an axis (only `onChange` fires) [S4].
- Copying the docs' vehicle sample with its trailing comma. Strict JSON rejects it [S4].
- Forgetting to push a custom action map [S6].

## For AI agents

- Global action: new file in `lua/ge/extensions/core/input/actions/`, `ctx:"tlua"`, action names prefixed with the mod id.
- Vehicle action: `vehicles/<dir>/input_actions_<mod>.json`, default `ctx:"vlua"`.
- Bindings: `settings/inputmaps/keyboard<ModSuffix>.json` or `vehicles/<dir>/inputmaps/keyboard<ModSuffix>.json`, `{"bindings":[{"action":..,"control":..}]}`.
- Validate JSON strictly, check that the category exists in `categories.lua`, and check `ActionMap:getList()` if the key does nothing.

## Unconfirmed

- The exact `control` string syntax for keyboard keys (e.g. how "ctrl" modifiers are written) is not on the pages opened. Copy it from a `.diff` the game writes.
- Adding a new category: a community forum post says to set `extensions.core_input_categories.<name>` with `order`, `icon`, `title`, `desc` from modScript.lua [S7]. Game 0.40.6.0 code supports the idea: `lua/ge/extensions/core/input/categories.lua` just returns a plain table of categories (stock entries carry `order`, `icon`, `title`, some `simplemenu`), `actions.lua` warns about any action whose `cat` is not a key in that table, and `bindings.lua` sends the table to the UI. A new entry must exist before the actions load. Not tested in game.

## Sources
- [S1] Input Introduction: https://documentation.beamng.com/modding/input/introduction/ (official)
- [S2] Bindings: https://documentation.beamng.com/modding/input/bindings/ (official)
- [S3] Actions: https://documentation.beamng.com/modding/input/actions/ (official)
- [S4] Vehicle-Specific Bindings: https://documentation.beamng.com/modding/input/vehicle-specific-bindings/ (official)
- [S5] Interaction Maps: https://documentation.beamng.com/modding/input/interaction-maps/ (official)
- [S6] Action Maps: https://documentation.beamng.com/modding/input/action-maps/ (official)
- [S7] "lua modScript documentation" forum thread: https://www.beamng.com/posts/1879215 (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 19 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- A new input category can be added by setting extensions.core_input_categories.<name>. (game install: lua/ge/extensions/core/input/categories.lua (returns plain table), actions.lua (validates cat), bindings.lua (sends to UI)). Measured: Category module is a plain mutable table checked by actions and sent to UI, so adding a key should work; must precede action load. Not tested in game.. **Correction:** Code supports adding a key to core_input_categories (order, icon, title) before actions load; untested in game.

**Confirmed**

- Default inputmaps are .json; user changes are .diff files relative to defaults. ([official docs](https://documentation.beamng.com/modding/input/introduction/))
- Regular actions are defined in lua/ge/extensions/core/input/actions/*.json; mods add new files there. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- Action categories are defined in lua/ge/extensions/core/input/categories.lua. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- Vehicle-specific actions: vehicles/<dir>/input_actions.json plus input_actions*.json, all read since 0.7.0.0. ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Mandatory action keys: title, desc, order; cat mandatory for regular actions. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- isBasic default true; isCentered default false (0..1) vs true (-1..1). ([official docs](https://documentation.beamng.com/modding/input/actions/))
- ctx defaults: tlua for regular, vlua for vehicle-specific; also bvlua, elua; ui/ts/slua deprecated. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- At least one of onDown/onUp/onChange/onRelative; axes only trigger onChange. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- Placeholders VALUE, FILTERTYPE, PLAYER, ANGLE, LOCKTYPE, OSCLOCKHP, VEHICLEID are substituted in code. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- An action can set electrics.values.X = VALUE, used in JBeam as inputSource (hydros) or control (thrusters). ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- *.interaction.json uses the same action-code format, fileversion 2, linked via triggerEventLinks2. ([official docs](https://documentation.beamng.com/modding/input/interaction-maps/))
- The official cannon vehicle is the recommended reference example. ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Action map priority: Global, Menu, Gui, pushed, VehicleSpecific, VehicleCommon, Normal. ([official docs](https://documentation.beamng.com/modding/input/action-maps/))
- Custom actionMap 'X' becomes XActionMap, starts inactive, push via scenetree.findObject(name):push(). ([official docs](https://documentation.beamng.com/modding/input/action-maps/))
- dump(ActionMap:getList()) shows active/inactive maps. ([official docs](https://documentation.beamng.com/modding/input/action-maps/))
- Binding file names: device type or pidvid plus optional suffix (since 0.25), e.g. keyboardMyMod.json. ([official docs](https://documentation.beamng.com/modding/input/bindings/))
- Binding files hold a 'bindings' array of {action, control, ...}; .diff may have 'removed'. ([official docs](https://documentation.beamng.com/modding/input/bindings/))
- Create bindings in Options->Controls, rename the .diff to .json and ship it in vehicles/<dir>/inputmaps/. ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Overriding stock input_actions.json is discouraged; names must be unique. ([official docs](https://documentation.beamng.com/modding/input/actions/))

<!-- beamgraph:sources:end -->
