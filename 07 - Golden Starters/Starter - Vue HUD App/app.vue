<!--
  BeamGraph starter: a minimal Vue HUD app (tested in game 0.40.6.0 on 2026-12-14).
  Copy this folder to ui/modules/apps/<YourAppName>/ inside your mod, rename the
  directive/domElement in app.json, and add a 250x120 app.png preview.
  Data comes from the "electrics" stream; useStreams() stops the stream when the app closes.
-->
<template>
  <div class="bg-dash">
    <span class="bg-dash__speed">{{ speed }}</span>
    <span class="bg-dash__unit">km/h</span>
    <span class="bg-dash__gear">{{ gear }}</span>
  </div>
</template>

<script setup>
import { ref } from "vue"
import { useStreams } from "@/services/events"

const speed = ref("0")
const gear = ref("N")

useStreams(["electrics"], streams => {
  const e = streams.electrics
  if (!e) return
  const metresPerSecond = e.wheelspeed ?? e.airspeed ?? 0
  speed.value = Math.round(Math.abs(metresPerSecond) * 3.6).toString()
  if (e.gear !== undefined) gear.value = String(e.gear)
})
</script>

<style lang="scss" scoped>
.bg-dash {
  display: flex;
  align-items: baseline;
  gap: 0.4em;
  padding: 0.3em 0.6em;
  background: rgba(0, 0, 0, 0.55);
  color: #fff;
  font-family: monospace;
}
.bg-dash__speed { font-size: 2em; }
.bg-dash__unit { opacity: 0.7; }
.bg-dash__gear { margin-left: auto; font-size: 1.6em; }
</style>
