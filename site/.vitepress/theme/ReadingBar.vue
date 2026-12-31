<script setup>
defineProps({
  label: String, value: Number, unit: String, digits: Number,
  limit: Number, scale: Number
})
</script>

<template>
  <div class="reading">
    <span>{{ label }}</span>
    <strong>{{ value.toFixed(digits) }} {{ unit }}</strong>
    <div class="track" aria-hidden="true">
      <div :style="{ width: (100 * value / scale) + '%' }"></div>
      <span :style="{ left: (100 * limit / scale) + '%' }"></span>
    </div>
  </div>
</template>

<style scoped>
.reading { display: flex; flex-wrap: wrap; justify-content: space-between; margin: 1em 0; }
.track { width: 100%; position: relative; background: var(--vp-c-divider); height: 12px; margin: 6px 0; }
.track div { height: 100%; background: var(--vp-c-brand-2); }
.track span { position: absolute; top: -4px; bottom: -4px; border-left: 2px solid var(--vp-c-text-1); }
</style>
