<script setup lang="ts">
import { computed } from 'vue'
import { withBase } from 'vitepress'
import index from '../../generated/print-index.json'

const props = defineProps<{ id: keyof typeof index }>()
const part = computed(() => index[props.id])
</script>

<template>
  <nav class="problem-print" aria-label="Download problem PDFs">
    <a :href="withBase('/downloads/print/' + id + '-worksheet.pdf')" download>
      <span>Worksheet PDF</span>
      <small>One page · No answers</small>
    </a>
    <a :href="withBase('/downloads/print/' + part.file)" download>
      <span>Book PDF with solution</span>
      <small>{{ part.pages }}</small>
    </a>
  </nav>
</template>

<style scoped>
.problem-print {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 14rem), 1fr));
  gap: .65rem;
  margin: 1.25rem 0;
}
.problem-print a {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: .65rem 1rem;
  border: 1px solid var(--vp-c-brand-1);
  border-radius: 7px;
  color: var(--vp-c-brand-1);
  line-height: 1.45;
  text-decoration: none;
}
.problem-print a:first-child { background: var(--vp-c-brand-3); color: white; }
.problem-print span { font-size: 1rem; font-weight: 650; }
.problem-print small { font-size: .85rem; }
.problem-print a:hover span { text-decoration: underline; }
.problem-print a:focus-visible { outline: 3px solid var(--vp-c-brand-1); outline-offset: 3px; }
@media print { .problem-print { display: none; } }
</style>
