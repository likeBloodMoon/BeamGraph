---
type: reference
system: lua
file: "lua/ge/extensions/editor/*.lua"
connects_from:
  - "[[Lua Extensions & Script Mods]]"
  - "[[World Editor Basics, Scene Objects & Lighting]]"
connects_to:
  - "[[Lua Debugging, Logs & Reloading]]"
  - "[[Custom Input Actions & Key Bindings]]"
  - "[[Avoiding Overwrites & Mod Conflicts]]"
---

# World Editor Tool Extensions (editor API)

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 13 confirmed, 3 advice. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

The World Editor is written in Lua, with a few basic operations in C++ exposed to Lua. Its code lives in `/lua/ge/extensions/editor`, and it is reachable from GELUA as the global table `editor`. A tool is a GELUA extension ([[Lua Extensions & Script Mods]]) that implements `onEditor*` hooks and draws its UI with ImGui.

## Where a tool file goes

The docs disagree with each other here. The API Reference index puts tools in `/lua/ge/extensions/editor/extensions` and names `test.lua` there as the template. The Tool Extensions page puts `test.lua` in `/lua/ge/extensions/editor/`. The tutorial creates `/lua/ge/extensions/editor/myCoolTool.lua` and puts UI-free operations in `/lua/ge/extensions/editor/api/`.

> Checked against game 0.41.0.0: there is no `editor/extensions/` folder and no `test.lua`. `lua/ge/extensions/editor/main.lua` (`loadAllEditorExtensions`) lists the `*.lua` files directly in `/lua/ge/extensions/editor/`, without subfolders. It loads each file whose text contains `M.onEditor` or `M.onExtension` as the extension `editor_<filename>`. Extensions can be disabled per name in the editor's extension settings, and safe mode loads only a fixed list.

So a mod can add `lua/ge/extensions/editor/<uniqueName>.lua` and the editor picks it up. No game file is replaced. Give the file a name no game tool uses, for example with your mod prefix.

## Lifecycle and windows

| Hook or call | What it does |
| :--- | :--- |
| `onEditorInitialized()` | Runs once per game session when the editor initializes, and again after Ctrl+L reloads Lua. It does not run each time the editor is shown. |
| `onEditorGui()` | Runs every frame while the editor is active. Draw your windows here. |
| `editor.addWindowMenuItem(text, callback, {experimental = false})` | Adds an entry to the Window menu. |
| `editor.registerWindow(name, imgui.ImVec2(w, h))` | Registers a window name and its default size. |
| `editor.isWindowVisible(name)`, `editor.showWindow(name)` | Visibility check and show. |
| `editor.beginWindow(name, title)` … `editor.endWindow()` | Wraps the window's widgets. |

ImGui is reached with `local imgui = ui_imgui`. Export the hooks on the module table (`M.onEditorInitialized = ...`).

Other hooks: `onEditorAuthChanged(user, chosenDomain)`, `onEditorObjectSelectionChanged()` and `onEditorInspectorHeaderGui(inspectorInfo)`. The hook list in the docs is marked as unfinished. The Tool Extensions page also names `onEditorVehicleCreated` and `onEditorCloudDelete` as examples. Naming rule from the docs: hooks named "Created" or "Changed" fire after the event, hooks named "Delete" or "Change" fire before it.

## Edit modes

Register an edit mode on `editor.editModes.<name>`:

| Field | Purpose |
| :--- | :--- |
| `onActivate`, `onDeactivate`, `onUpdate` | Mode lifecycle. |
| `onToolbar` | Draws the mode's toolbar, for example with `editor.uiIconImageButton(icon)`. |
| `icon`, `iconTooltip` | Toolbar button, for example `editor.icons.<name>`. |
| `onCut`, `onCopy`, `onPaste`, `onDuplicate`, `onSelectAll`, `onDeleteSelection`, `onDeselect` | Optional. While the mode is active they replace the default Edit menu and shortcut behavior. |
| `actionMap` | Name of an input action map whose shortcuts override the editor's while the mode is active ([[Custom Input Actions & Key Bindings]]). |

Users activate the mode from the toolbar. Code switches with `editor.selectEditMode`.

## Undo and redo

1. Define an action table with `undo(actionData)` and `redo(actionData)` methods. The tutorial declares these tables without `local`.
2. `undo` restores `actionData.oldValue`, `redo` applies `actionData.newValue`.
3. Record the change with `editor.history:addAction(name, {oldValue = ..., newValue = ...}, ActionTable)`, then run it with `editor.history:executeAction(action)`.

Ctrl+Z and Ctrl+Y then undo and redo it.

## Adding functions to the `editor` table

The docs describe this route for new core API functions:

1. Write `lua/ge/extensions/editor/api/<name>.lua`. Keep it to data operations, with no GUI code.
2. Give it an `initialize(editorInstance)` function that assigns your functions onto the editor table. Return a module table that holds only `initialize`.
3. In `lua/ge/extensions/editor/main.lua`, inside its `initialize` function, `require` the module and call its `initialize(M)`.

Step 3 edits a core game file. A mod that ships its own `lua/ge/extensions/editor/main.lua` replaces the game's copy for every player who installs it, along with any other mod's copy. It breaks when the next game update changes `main.lua`, and it is the kind of overwrite the repository rejects ([[Avoiding Overwrites & Mod Conflicts]]). The docs page does not mention this.

For a mod, avoid step 3:

- Put shared helper code in your own module, for example `lua/ge/extensions/editor/api/<prefix>_helpers.lua`, and `require` it from your tool file.
- If other code must reach the helpers through `editor`, assign them onto `editor` in your tool's `onEditorInitialized()`. Use prefixed names so you do not shadow a game function.

Reload with Ctrl+L after editing editor Lua, and read errors in the console ([[Lua Debugging, Logs & Reloading]]).

## Example

A minimal tool, `lua/ge/extensions/editor/myMod_notes.lua`. Names are illustrative.

```lua
local M = {}
local imgui = ui_imgui
local winName = "myMod_notes"

local function onEditorInitialized()
  editor.registerWindow(winName, imgui.ImVec2(300, 200))
  editor.addWindowMenuItem("My Mod Notes", function() editor.showWindow(winName) end, {experimental = false})
end

local function onEditorGui()
  if editor.isWindowVisible(winName) then
    if editor.beginWindow(winName, "My Mod Notes") then
      imgui.Text("Hello from a mod tool")
    end
    editor.endWindow()
  end
end

M.onEditorInitialized = onEditorInitialized
M.onEditorGui = onEditorGui
return M
```

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 advice (a recommendation, not a checkable fact), 13 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Advice (a recommendation, not a checkable fact)**

- A mod can add a uniquely named file in lua/ge/extensions/editor/ without replacing a game file. (game install: lua/ge/extensions/editor/main.lua (loadAllEditorExtensions)). Measured: Follows from the install loading logic; BeamGraph advice.
- Shipping a modified editor/main.lua replaces a core game file; avoid it (the docs page does not mention this). ([official docs](https://documentation.beamng.com/world_editor/api_reference/extending_editor/) § Extending Editor API)
- Keep helpers in your own module and assign them onto editor in onEditorInitialized with prefixed names. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 2)

**Confirmed**

- Editor written in Lua with a few C++ ops, under /lua/ge/extensions/editor, exposed as global editor. ([official docs](https://documentation.beamng.com/world_editor/api_reference/) § API Reference)
- Docs inconsistency: API Reference puts tools and test.lua in editor/extensions; Tool Extensions page puts test.lua in editor/. ([official docs](https://documentation.beamng.com/world_editor/api_reference/tool_extensions/) § Tool Extensions)
- No editor/extensions folder or test.lua; main.lua loadAllEditorExtensions loads top-level editor/*.lua files containing M.onEditor or M.onExtension as editor_<name>; per-name disable and safe mode. (game install: lua/ge/extensions/editor/main.lua (loadAllEditorExtensions, isFileAnEditorExtension)). Measured: Game 0.41.0.0: read loadAllEditorExtensions and isFileAnEditorExtension; listed folder.
- Tutorial puts the tool at /lua/ge/extensions/editor/myCoolTool.lua and UI-free ops in editor/api/. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 1)
- onEditorInitialized runs once per session and after Ctrl+L, not per visibility toggle; onEditorGui every frame while active. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 2)
- Window API addWindowMenuItem(text, callback, {experimental}), registerWindow(name, ImVec2), isWindowVisible, showWindow, beginWindow/endWindow; imgui = ui_imgui. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 2)
- Extension hooks onEditorAuthChanged, onEditorObjectSelectionChanged, onEditorInspectorHeaderGui; list unfinished; Created/Changed after, Delete/Change before. ([official docs](https://documentation.beamng.com/world_editor/api_reference/extension_event_hooks/) § Extension Event Hooks)
- Tool Extensions page names onEditorVehicleCreated and onEditorCloudDelete as example hooks. ([official docs](https://documentation.beamng.com/world_editor/api_reference/tool_extensions/) § Tool Extensions)
- Edit mode fields onActivate, onDeactivate, onUpdate, icon, iconTooltip, onToolbar; selectEditMode. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Steps 3-4)
- Clipboard callbacks onCut, onCopy, onPaste, onDuplicate, onSelectAll, onDeleteSelection, onDeselect replace Edit menu behaviour while active. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 6)
- actionMap on the edit mode overrides editor shortcuts while active. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 8)
- Undo: action tables declared without local with undo/redo(actionData); editor.history:addAction then executeAction; Ctrl+Z/Ctrl+Y. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 5)
- Extending API: editor/api/<name>.lua with initialize(editorInstance) returning only initialize; data ops only; register by editing editor/main.lua initialize. ([official docs](https://documentation.beamng.com/world_editor/api_reference/extending_editor/) § Extending Editor API)

<!-- beamgraph:sources:end -->
