<!--
  BeamGraph starter: a minimal Vue UI mod (tested in game 0.40.6.0 on 2026-12-14).
  Put it at ui/ui-vue/mods/<your_mod>/Hello.vue. The game compiles it at runtime.
  Slot names change between versions: check ui/ui-vue/src/services/uiMods/slots.js in your install.
  modInfo must sit in a plain <script> block, not in <script setup>.
-->
<script>
const modInfo = { uiSlots: ["mainmenu.top"] }
</script>

<script setup>
import { ref } from "vue"

const clicks = ref(0)
</script>

<template>
  <button class="bg-hello" @click="clicks++">Hello from my mod: {{ clicks }}</button>
</template>

<style lang="scss" scoped>
.bg-hello { padding: 0.5em 1em; }
</style>
