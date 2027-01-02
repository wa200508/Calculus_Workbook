<script setup>
import { useData } from 'vitepress'
import { editionTarget } from './edition.js'

const { page, site } = useData()
const current = 'for-engineers'

function switchEdition(event) {
  const select = event.target
  const target = select.value
  // A page restored by the browser's Back button must show its own edition.
  select.value = current
  if (target === current) return
  const base = import.meta.env.DEV ? '/Calculus_Workbook/' : site.value.base
  const path = editionTarget(base, page.value.relativePath, target, window.location.hash)
  const origin = import.meta.env.DEV ? 'https://wa200508.github.io' : window.location.origin
  window.location.assign(new URL(path, origin).href)
}
</script>

<template>
  <div class="edition-notice">
    <label>
      Edition
      <select :value="current" @change="switchEdition" autocomplete="off">
        <option value="main" :selected="current === 'main'">Main</option>
        <option value="for-engineers" :selected="current === 'for-engineers'">For engineers</option>
      </select>
    </label>
    <span>Engineering draft · CC BY-SA 4.0 · May contain errors</span>
  </div>
</template>

<style scoped>
.edition-notice {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: .4rem 1rem;
}
label {
  display: inline-flex;
  align-items: center;
  gap: .65rem;
  font-weight: 600;
  color: var(--vp-c-brand-1);
}
select {
  appearance: auto;
  cursor: pointer;
  border: 1px solid var(--vp-c-brand-1);
  border-radius: 5px;
  padding: .35rem .5rem;
  background-color: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font: inherit;
  font-size: .95rem;
  min-height: 40px;
}
select:focus-visible {
  outline: 2px solid var(--vp-c-brand-1);
  outline-offset: 2px;
}
@media print { label { display: none; } }
</style>
