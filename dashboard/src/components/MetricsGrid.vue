<template>
  <div class="metrics-grid">
    <div v-for="m in metrics" :key="m.label" class="metric">
      <div class="label">{{ m.label }}</div>
      <div class="bar-wrap">
        <div class="bar-fill" :style="{ width: m.value + '%', background: barColor(m.value) }" />
      </div>
      <div class="value">{{ m.value.toFixed(1) }}</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { MetricScores } from '../types'
const props = defineProps<{ scores: MetricScores }>()
const metrics = [
  { label: 'NARRATIVE', value: props.scores.narrativeCoherence },
  { label: 'HYPE', value: props.scores.hypeVelocity },
  { label: 'CHAIN', value: props.scores.chainHealth },
  { label: 'RUG RISK', value: props.scores.rugRisk },
  { label: 'VIRAL', value: props.scores.viralScore },
]
function barColor(v: number): string {
  if (v >= 75) return '#10b981'
  if (v >= 50) return '#f59e0b'
  return '#ef4444'
}
</script>

<style scoped>
.metrics-grid { max-width: 600px; margin: 0 auto 2rem; padding: 0 1rem; }
.metric { display: flex; align-items: center; gap: 1rem; margin-bottom: 0.5rem; }
.label { width: 90px; font-size: 0.75rem; color: #6b7280; letter-spacing: 0.1em; }
.bar-wrap { flex: 1; background: #1f2937; height: 8px; border-radius: 4px; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 4px; transition: width 0.5s ease; }
.value { width: 40px; text-align: right; font-size: 0.8rem; color: #9ca3af; }
</style>
