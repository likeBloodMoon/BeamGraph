---
type: reference
system: jbeam
file: "*.jbeam (variables / information)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
connects_to:
  - "[[Energy Storage & Fire Simulation]]"
  - "[[Pressure Wheels & Hubs]]"
  - "[[Occupant Slots & Split-Screen]]"
---

# Tuning variables & part information

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-19
> 13 confirmed, 1 advice. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

A part's `variables` section defines the sliders the player sees in the Tuning menu: fuel volume, brake and force-feedback multipliers, wheel alignment, suspension and similar values. The `information` section holds the data the UI shows for the part itself, such as its name and price.

## Using a variable

Wherever a JBeam entry takes a number, you can put the variable's name in quotes instead, for example `"$springheight_R"`.

For a formula, the whole string starts with `$=`, as in `"$=$caster_F*0.00175-1.2"`. The docs stress that the `$=` prefix is required. Without it the parser will not compute the formula.

The fuel tank in [[Energy Storage & Fire Simulation]] is a common case: `"startingFuelCapacity": "$fuel"`.

## Required columns

Every column in the header row is required.

| Column | Type | Meaning |
| :--- | :--- | :--- |
| `name` | string | Internal name, with the leading `$`, used elsewhere in JBeam |
| `type` | string | Only `"range"` is supported |
| `unit` | string | Unit shown in the Tuning menu |
| `category` | string | Tuning menu section. Free text |
| `default` | number | Starting value |
| `min` | number | Lowest value |
| `max` | number | Highest value |
| `title` | string | Name shown on the tuning screen |
| `description` | string | Tooltip on mouse hover |

The docs' table lists the type of `title` as "number". Its own description calls it a display name and every example on the page uses a string, so this is an inconsistency in the docs. Use a string.

When a vehicle loads, all variables with the same `category` string are gathered into one group. A `subCategory` splits that group further.

If `unit` is an empty string, the slider runs from -100% to 100% and the menu hides `min` and `max`. The step is then fixed at 1%, and `stepDis` cannot change it.

## Optional keys

Optional keys go in a dictionary at the end of the row.

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `subCategory` | string | none | Sub-group inside a category, often `Front` and `Rear` |
| `stepDis` | number | not stated | Slider step |
| `minDis` | number | not stated | Lowest value shown on the slider. JBeam still uses `min` |
| `maxDis` | number | not stated | Highest value shown on the slider. JBeam still uses `max` |
| `hideInUI` | bool | `false` | Hides the slider. Useful for passing a fixed value into formulas elsewhere |

A pattern from the docs: keep a bypass value at 0 to 1 internally and show it as 0 to 100 with `minDis: 0`, `maxDis: 100`, `stepDis: 1` and an empty `unit`.

```jsonc
"variables": [
  ["name", "type", "unit", "category", "default", "min", "max", "title", "description"],
  ["$rideheight_F", "range", "+m", "Suspension", 0, -0.03, 0.05, "Ride Height", "Front ride height offset", {"subCategory": "Front", "stepDis": 0.005}],
  ["$valve_mix", "range", "", "Shocks", 0.4, 0, 1, "Valve Mix", "Bypass valve opening", {"subCategory": "Front", "minDis": 0, "maxDis": 100, "stepDis": 1}]
]
```

## `information`

`information` is a plain dictionary. All keys are optional.

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `authors` | string | not stated | Author name. Separate several with commas. `BeamNG` is reserved for official vehicles |
| `name` | string | not stated | Part name shown in game |
| `value` | number | not stated | Part price in US dollars, used to buy and sell parts in career mode |
| `isAuxiliary` | bool | `false` | When `true`, the part only shows in the parts selector if "Include auxiliary debug content" is ticked |

The docs' table types `value` as a string, while their example writes `"value": 100`. In game 0.41.0.0 all 16,880 `value` entries in official `information` blocks are numbers, so write a number.

A part `name` cannot start with `$`, because `$` marks an expression. A leading space works around it: `" $36M Pallet"` displays correctly.

```jsonc
"information": {
  "authors": "Your Name",
  "name": "Sport Front Springs",
  "value": 450
}
```

See [[JBeam Anatomy & Slots]] for where these sections sit in a part, and [[Vehicle Configs (.pc & info.json)]] for how a `.pc` file stores the chosen variable values.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 advice (a recommendation, not a checkable fact), 13 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Advice (a recommendation, not a checkable fact)**

- Use a number for information.value. (game install: content/vehicles/*.zip!**/*.jbeam (information blocks)). Measured: Follows official usage (all numeric) in game 0.41.0.0.

**Confirmed**

- variables defines the Tuning menu sliders (fuel volume, brake/FFB multipliers, alignment, suspension). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Variables)
- A variable can replace any number as "$name"; formulas must start with $= or the parser will not compute them. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Using variables)
- Required columns are name, type, unit, category, default, min, max, title, description; type only supports "range". ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments)
- The docs table types title as number although it is a display name and examples use strings (docs inconsistency). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments)
- Variables with the same category string are grouped together; subCategory splits them further. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments)
- Empty unit gives a -100% to 100% slider without min/max shown, with a fixed 1% step stepDis cannot change. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments / Optional arguments (stepDis))
- Optional keys: subCategory, stepDis, minDis/maxDis (display only, JBeam keeps min/max), hideInUI (default false). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Optional arguments)
- Docs pattern: 0-1 bypass value displayed as 0-100 with minDis 0, maxDis 100, stepDis 1 and empty unit. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Advanced Example)
- information keys are optional: authors (BeamNG reserved), name, value (USD, career buy/sell), isAuxiliary (default false). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- With isAuxiliary true the part only shows when 'Include auxiliary debug content' is ticked. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- Part name cannot start with $; a leading space (" $36M Pallet") works around it. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- Docs table types value as string while their example uses a number. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- All information.value entries in official vehicles are numbers. (game install: content/vehicles/*.zip!**/*.jbeam (information blocks)). Measured: 16,880 value entries in information blocks, 0 quoted strings (game 0.41.0.0).

<!-- beamgraph:sources:end -->
