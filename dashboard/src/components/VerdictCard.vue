<template>
  <div class="verdict-card" :class="result.verdict.toLowerCase()">
    <div class="verdict-label">{{ result.verdict }}</div>
    <div class="score">{{ result.score.toFixed(1) }} / 100</div>
    <div class="ca">{{ result.contractAddress }}</div>
    <p class="explanation">{{ result.explanation }}</p>
  </div>
</template>

<script setup lang="ts">
import type { VerdictResult } from '../types'
defineProps<{ result: VerdictResult }>()
</script>

<style scoped>
.verdict-card { padding: 1.5rem; border-radius: 8px; border: 2px solid; max-width: 600px; margin: 1rem auto; }
.based { border-color: #10b981; background: #064e3b22; }
.alpha { border-color: #06b6d4; background: #0e749022; }
.mid { border-color: #f59e0b; background: #78350f22; }
.cope { border-color: #8b5cf6; background: #4c1d9522; }
.ngmi { border-color: #ef4444; background: #7f1d1d22; }
.rug { border-color: #dc2626; background: #450a0a; }
.verdict-label { font-size: 2rem; font-weight: bold; letter-spacing: 0.3em; }
.score { font-size: 1.2rem; color: #9ca3af; margin: 0.5rem 0; }
.ca { font-size: 0.7rem; color: #6b7280; word-break: break-all; margin-bottom: 1rem; }
.explanation { color: #d1d5db; line-height: 1.6; font-size: 0.9rem; }
</style>
