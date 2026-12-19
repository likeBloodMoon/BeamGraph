---
type: moc
system: core
---

# Pipeline Diagrams

Five pictures of how a mod's files connect. Each box is a note; click through to it from the list under each picture. The pictures are drawn from the Obsidian canvases in `99 - Templates & Canvases/` by `scripts/canvas_to_svg.py`, so they show the same boxes and arrows. In Obsidian you can open the canvas itself and move things around.

An arrow's label names what passes from one file to the next: for example, the Blender object name that a JBeam `flexbodies` row binds to, or the `electrics` value that lights a glow map.

## Vehicle

From the 3D model through JBeam and the powertrain to materials and Lua.

![[Vehicle Pipeline.svg]]

Notes: [[Blender Setup & Export Rules]], [[blender5-collada Workflow]], [[JBeam Anatomy & Slots]], [[Flexbodies & Props Binding]], [[Powertrain Architecture]], [[main.materials.json (PBR 1.5)]], [[Vehicle Lua (vlua) & Electrics]]. Canvas: [[Vehicle Pipeline.canvas]].

## Level

Terrain, roads, static meshes, forests and the tire groundmodels.

![[Level Pipeline.svg]]

Notes: [[Terrain & Heightmap Import]], [[DecalRoad vs MeshRoad]], [[TSStatic & Forest System]], [[Terrain Materials & Groundmodels]]. Canvas: [[Level Pipeline.canvas]].

## Lights and electrics

How a value in `electrics.values` drives glow maps and bulbs.

![[Lighting & Electrics Flow.svg]]

Notes: [[Vehicle Lua (vlua) & Electrics]], [[GlowMaps & Vehicle Lighting]]. Canvas: [[Lighting & Electrics Flow.canvas]].

## Seats, triggers and cargo

![[Occupants, Triggers & Cargo Flow.svg]]

Notes: [[Occupant Slots & Split-Screen]], [[Triggers2 & Interaction Maps]], [[Couplers & Cargo Storage]]. Canvas: [[Occupants, Triggers & Cargo Flow.canvas]].

## Powertrain, sound and driving aids

![[Powertrain, Audio & DSE Flow.svg]]

Notes: [[Powertrain Architecture]], [[Forced Induction, Rotators & DSE]], [[Engine & Exhaust Audio (soundConfig)]], [[Pressure Wheels & Hubs]]. Canvas: [[Powertrain, Audio & DSE Flow.canvas]].
