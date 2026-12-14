---
type: reference
system: core
file: ""
connects_from:
  - "[[index]]"
  - "[[New to BeamNG Modding]]"
connects_to:
  - "[[Verification Ledger]]"
---

# Glossary

Short, basic definitions of the terms the notes use. Key names, paths and numbers come from claims marked *Confirmed*. Each linked note has the detail, with its sources at the end.

## Vehicles

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **JBeam** | The file format (`.jbeam`) that describes a vehicle's physics and parts. It is relaxed JSON: `//` comments are allowed and commas are optional. | [[JBeam Anatomy & Slots]] |
| **Node** | A point of the physics skeleton with a weight (`nodeWeight`, in kg). | [[JBeam Anatomy & Slots]] |
| **Beam** | A spring-damper between two nodes. `beamType` picks the variant (for example `SUPPORT`, `BOUNDED`, `LBEAM`, `PRESSURED`). | [[Aerodynamics, Buoyancy & Thrusters]] |
| **Part** | One named block in a JBeam file. It declares the slot type it fits (`slotType`). | [[JBeam Anatomy & Slots]] |
| **Slot** | A place where a part can be fitted, declared in a `slots` or `slots2` table. `slots2` rows are `name, allowTypes, denyTypes, default, description`. | [[JBeam Anatomy & Slots]] |
| **Scope modifier** | A `{"key": value}` row inside a table. It applies to all rows below it in that section until something overrides it. | [[JBeam Anatomy & Slots]] |
| **`$variable` / `$=`** | A tunable value, and an expression computed from values (`$=...`, Lua maths without the `math.` prefix). | [[JBeam Anatomy & Slots]] |
| **refNodes** | Four chassis nodes (`ref`, `back`, `left`, `up`) that set the vehicle's own coordinate frame. | [[RefNodes & Cameras]] |
| **Flexbody** | A mesh bound to node groups so it deforms with the skeleton. The mesh name must match the object name in the `.dae`. | [[Flexbodies & Props Binding]] |
| **Prop** | A mesh that moves or rotates with an input (steering wheel, needles). It disappears when its `breakGroup` or `deformGroup` triggers. | [[Flexbodies & Props Binding]] |
| **breakGroup / deformGroup** | Names that link beams, so breaking or deforming one affects the others or triggers an effect. | [[Hydros, Torsionbars & Deformation]] |
| **Hydro / torsionbar** | A hydro is a beam whose length follows an input (steering). A torsionbar is a rotational spring across four nodes. | [[Hydros, Torsionbars & Deformation]] |
| **Slidenode / rail** | A node held to a path of nodes that it slides along. | [[Slidenodes, Rails & Controllers]] |
| **pressureWheels** | The section that generates wheels and tires. `numRays` (the number of tire segments) should be even on the assembled wheel. The docs ask for it; in the game's wheel builder an odd count only stops hubcaps from being generated. | [[Pressure Wheels & Hubs]] |
| **Powertrain** | The table of drivetrain devices (`type, name, inputName, inputIndex`). Each device is fed by the one named in `inputName`. | [[Powertrain Architecture]] |
| **connectedWheel** | The powertrain option that joins a shaft to a wheel by the wheel's name. | [[Powertrain Architecture]] |
| **energyStorage** | Fuel tanks, batteries, N2O and pressure tanks that devices draw from. | [[Energy Storage & Fire Simulation]] |
| **Controller** | A Lua module listed in the `controller` table. Every vehicle or prop declares `vehicleController` or `dummy`. | [[Slidenodes, Rails & Controllers]] |
| **Electrics** | The shared set of named values (lights, signals, gauges). Scripts write them; props, glow maps and sounds read them. | [[Vehicle Lua (vlua) & Electrics]] |
| **glowMap** | The JBeam section that switches a light's material between off, on and intense according to an electrics value. | [[GlowMaps & Vehicle Lighting]] |
| **triggers2** | Clickable boxes on the vehicle (doors, switches). `triggerEventLinks2` links them to actions. | [[Triggers2 & Interaction Maps]] |
| **Coupler** | A node that can latch to a tagged node on another vehicle, such as a trailer hitch. | [[Couplers & Cargo Storage]] |
| **Occupant system** | Seated occupants, added in v0.40. A seat offers a `seat_occupant` slot and the vehicle enables `occupantSystem`. | [[Occupant Slots & Split-Screen]] |
| **`.pc` file** | A saved configuration: the part chosen for each slot, plus variable values. | [[Vehicle Configs (.pc & info.json)]] |

## Materials and textures

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **`main.materials.json`** | The file that defines materials. `mapTo` must equal the material slot name on the mesh. | [[main.materials.json (PBR 1.5)]] |
| **Stage / layer** | One layer of a material, with its own maps (`baseColorMap`, `normalMap`, `roughnessMap`, ...). | [[main.materials.json (PBR 1.5)]] |
| **colorPaletteMap** | The map that tells the game which areas take which of the vehicle's paint colours. | [[main.materials.json (PBR 1.5)]] |
| **Texture Cooker** | The game's converter from suffixed PNGs to compressed DDS. Materials keep pointing at the `.png`. | [[Texture Suffixes & DDS Cooking]] |
| **emissiveIntensityNits** | The brightness of a light-emitting material, used since v0.39. | [[main.materials.json (PBR 1.5)]] |
| **Skin** | An alternative paint design, usually drawn on the second UV set (`colorPaletteMapUseUV: 1`). | [[Skins, Dynamic Decals & License Plates]] |

## Scripts and UI

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **VLUA** | Vehicle Lua: one Lua state per vehicle, under `/lua/vehicle/`. | [[Virtual Machines (VLUA, GELUA & UI)]] |
| **GELUA** | Game engine Lua on the main thread, under `/lua/ge/`. | [[Virtual Machines (VLUA, GELUA & UI)]] |
| **updateGFX** | The vehicle Lua function called once per graphics frame. Most logic goes here. | [[Vehicle Lua (vlua) & Electrics]] |
| **UI app** | An on-screen widget described by an `app.json`. | [[UI Stack & CEF Architecture]] |
| **Flowgraph** | The node-based scripting tool for missions. Its files end in `.flow.json`. | [[Flowgraph & Missions]] |

## Levels

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **`items.level.json`** | The scene file: one JSON object per line, never wrapped in an array. | [[Level Structure & items.level.json]] |
| **SimGroup** | A scene folder. Each one has its own `items.level.json` in a subfolder of the same name. | [[Level Structure & items.level.json]] |
| **TSStatic** | A static mesh object placed in a level. Its collision mesh inside the `.dae` is named `Colmesh-1`. | [[TSStatic & Forest System]] |
| **Forest** | The system for many repeated objects such as trees. Instances are stored in `*.forest4.json`. | [[TSStatic & Forest System]] |
| **DecalRoad / MeshRoad** | A DecalRoad is painted onto the terrain (4 values per node). A MeshRoad has its own 3D geometry (8 values per node). | [[DecalRoad vs MeshRoad]] |
| **Groundmodel** | The physical properties of a surface (grip, softness). Level overrides go in `levels/<name>/groundModels/`. | [[Terrain Materials & Groundmodels]] |
| **map.json** | An optional file that adds manual AI routes to a level's navigation graph. | [[Navigation Map (map.json)]] |
| **GroundCover** | Grass and clutter scattered automatically around the camera. | [[GroundCover & Foliage Scatter]] |
| **ScatterSky / TimeOfDay** | The sky renderer and the clock that drives it. The current model dates from v0.39. | [[Sky, Atmosphere & Lighting (v0.39+)]] |
