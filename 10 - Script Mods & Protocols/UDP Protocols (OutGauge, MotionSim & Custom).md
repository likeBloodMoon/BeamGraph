---
type: reference
system: lua
researched: 2026-12-14
connects_to:
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Lua Debugging, Logs & Reloading]]"
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
---
# UDP Protocols (OutGauge, MotionSim & Custom)

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-14
> 13 confirmed. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: custom protocols "since v0.32"; docs site navigation shows 0.40.2.0. Inline markers like [S1] point to the Sources list at the end of this note.

BeamNG.drive can stream live vehicle data over UDP to outside hardware and software such as dashboards, shift lights, motion rigs and wheel-base tools. Two protocols are built in: OutGauge (dashboard data, Live for Speed format) and MotionSim (motion-platform data). Since 0.32 anyone can add their own protocol as a small vehicle-Lua file shipped as a mod. Use this note to hook up external gauges, debug a telemetry tool, or write your own output format.
Custom protocols are vehicle Lua, so the VLUA rules in [[Vehicle Lua (vlua) & Electrics]] and the reload keys in [[Lua Debugging, Logs & Reloading]] apply.

## Turning it on

- Enable and configure protocols in the game under Options → Other → Protocols [S1].
- The official page does not state default IPs, ports or send rates (see Unconfirmed).

## OutGauge

- OutGauge uses the same packet layout as Live for Speed's OutGauge, so many existing LFS displays work. Some fields are not filled [S1].
- Fields in order [S1]: `time` (unsigned, always 0), `car` (char[4], `"beam"`), `flags` (unsigned short), `gear` (char: R=0, N=1, 1st=2…), `plid` (char, 0), `speed` (float m/s), `rpm` (float), `turbo` (float, bar), `engTemp` (float, °C), `fuel` (float 0–1), `oilPressure` (float, always 0), `oilTemp` (float, °C), `dashLights` (unsigned, available lights), `showLights` (unsigned, lit lights), `throttle`, `brake`, `clutch` (floats 0–1), `display1`, `display2` (char[16], empty), `id` (int, only sent if an OutGauge ID is set).
- Flag bits used: `OG_TURBO` 8192, `OG_KM` 16384 (unset = miles), `OG_BAR` 32768 (unset = PSI). `OG_SHIFT` and `OG_CTRL` are not implemented [S1].
- Dash-light bits are powers of two, 2^0…2^11. `DL_SHIFT`, `DL_FULLBEAM`, `DL_HANDBRAKE`, `DL_TC`, `DL_SIGNAL_L`, `DL_SIGNAL_R`, `DL_OILWARN`, `DL_BATTERY` and `DL_ABS` work; `DL_PITSPEED`, `DL_SIGNAL_ANY` and `DL_SPARE` are not implemented [S1].
- A BeamNG Team programmer confirmed in 2021 that OutGauge sends plain UDP packets that any UDP socket client can read [S2].

## MotionSim

- The packet starts with the 4-char marker `BNG1` [S1].
- Then come floats, in order: `posX/Y/Z` (world position), `velX/Y/Z`, `accX/Y/Z` (gravity excluded), `upX/Y/Z` (up vector relative to the vehicle), `rollPos/pitchPos/yawPos`, `rollVel/pitchVel/yawVel`, `rollAcc/pitchAcc/yawAcc` [S1].

Reading it (own Python sketch, layout from [S1]). The doc does not state the byte order; little-endian is an assumption.

```python
import socket, struct
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 4444))          # use the port you set in Options
data, _ = s.recvfrom(1024)
if data[:4] == b"BNG1":
    vals = struct.unpack("<21f", data[4:4 + 84])
    pos, vel, acc = vals[0:3], vals[3:6], vals[6:9]
```

## Custom protocols (0.32+)

- Location: `lua/vehicle/protocols/<name>.lua` inside a mod. During development use `USER_FOLDER/mods/unpacked/<name>/lua/vehicle/protocols/<name>.lua` [S1].
- Use a globally unique name (e.g. company + product). Protocols with the same name overwrite each other [S1].
- Reference implementations are the official files in `<install>/lua/vehicle/protocols/*.lua`, released under BeamNG's open source bCDDL licence. You may use them as references in a mod as long as you follow the bCDDL terms, which the docs page links to but does not list [S1][S3].
- Test by saving and reloading the vehicle with Ctrl+R. Several protocols can run at the same time [S1][S4].
- Package via ESC → Mods → Mods Manager → your mod → PACK, which writes `mods/<name>.zip`. Use UNPACK to edit it again [S1].
- Distribute through the official repository, or tell users to drop the zip unchanged into `USER_FOLDER/mods/` [S1].
- Start each packet with your own unique marker (like `BNG1`) so receivers can ignore packets from other protocols [S1].

## Common mistakes

- Expecting real values in OutGauge `time`, `plid`, `oilPressure` or `display1/2`. They are hardcoded [S1].
- Reading `speed` as km/h. It is m/s [S1].
- Reusing an official protocol's file name, which overwrites it [S1].
- No packet marker in a custom protocol [S1].
- Extracting the packed zip into `mods/` instead of copying the zip [S1].

## For AI agents

- Custom protocol file: `lua/vehicle/protocols/<uniqueName>.lua`. Copy the structure of an official file from the user's install. The required functions are not documented, so read `<install>/lua/vehicle/protocols/` first.
- Reload with Ctrl+R (vehicle Lua), not Ctrl+L.
- OutGauge parser: LFS layout, `gear` offset by +1 (0 = reverse), units m/s, bar, °C.
- MotionSim parser: check `BNG1`, then read 21 floats.
- Ask the user for the IP/port they set in Options → Other → Protocols.

## Unconfirmed

- Default ports: no official value found. Hardware vendors tell users to set `127.0.0.1` and port `4444` (Moza) [S5], and Simucube's guide forwards telemetry to its Tuner on port 4444. Simucube's guide also says SimHub's BeamNG telemetry uses port 63392 [S6], and a BeamNG forum user quotes SimHub's instructions as `127.0.0.1:63392`. No SimHub page stating the port was found.
- Send rate (packet frequency) and byte order: not stated in the official docs.
- "OutSim": no BeamNG page documents an OutSim protocol. MotionSim plays that role.

## Sources
- [S1] Protocols: https://documentation.beamng.com/modding/protocols/ (official)
- [S2] "OutGauge Support specifications" forum thread (reply by BeamNG Team programmer, 2021): https://www.beamng.com/goto/post?id=1377764 (staff-post)
- [S3] Protecting your mods (bCDDL): https://documentation.beamng.com/modding/programming/legal/ (official)
- [S4] Default Keyboard Bindings: https://documentation.beamng.com/modding/input/default-keyboard-bindings/ (official)
- [S5] Moza Racing support: BeamNG.drive: https://support.mozaracing.com/en/support/solutions/articles/70000628282-beamng-drive (community)
- [S6] Simucube docs: BeamNG: https://docs.simucube.com/TunerSoftware/games/BeamNG.html (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 13 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- Protocols are enabled under Options > Other > Protocols. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge uses Live for Speed's packet format; some fields unimplemented. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge field order and types from time to id, with time/plid/oilPressure/display hardcoded. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge speed is m/s, turbo bar, temps C, gear R=0 N=1. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OG_TURBO 8192, OG_KM 16384, OG_BAR 32768; OG_SHIFT/OG_CTRL not implemented. ([official docs](https://documentation.beamng.com/modding/protocols/))
- MotionSim packets start with BNG1 then pos, vel, acc (no gravity), up, roll/pitch/yaw pos/vel/acc floats. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Custom protocols since 0.32 at lua/vehicle/protocols/<name>.lua; unique names, duplicates overwrite. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Test a custom protocol with Ctrl+R; multiple protocols can run together. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Pack via ESC > Mods > Mods Manager > PACK; distribute zip unextracted into USER_FOLDER/mods. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Official protocol files are bCDDL-licensed and may be used as references. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge sends plain UDP packets readable by any UDP socket client. ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1377764))
- Vendors configure IP 127.0.0.1 port 4444. ([community](https://support.mozaracing.com/en/support/solutions/articles/70000628282-beamng-drive))
- SimHub's BeamNG telemetry uses port 63392. ([community](https://docs.simucube.com/TunerSoftware/games/BeamNG.html))

<!-- beamgraph:sources:end -->
