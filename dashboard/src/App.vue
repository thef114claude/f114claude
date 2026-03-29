<template>
  <div class="app">
    <TokenInput :loading="loading" @analyze="handleAnalyze" />
    <div v-if="error" class="error">{{ error }}</div>
    <template v-if="result">
      <VerdictCard :result="result" />
      <MetricsGrid :scores="result.metrics" />
    </template>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import TokenInput from './components/TokenInput.vue'
import VerdictCard from './components/VerdictCard.vue'
import MetricsGrid from './components/MetricsGrid.vue'
import type { VerdictResult } from './types'

const loading = ref(false)
const error = ref('')
const result = ref<VerdictResult | null>(null)

async function handleAnalyze(ca: string, narrative: string) {
  loading.value = true
  error.value = ''
  result.value = null
  try {
    const res = await fetch('/api/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ contract_address: ca, narratives: narrative ? [narrative] : [] }),
    })
    if (!res.ok) throw new Error(await res.text())
    result.value = await res.json()
  } catch (e: unknown) {
    error.value = (e as Error).message
  } finally {
    loading.value = false
  }
}
</script>

<style>
.app { min-height: 100vh; padding: 2rem 1rem; }
.error { color: #ef4444; text-align: center; padding: 1rem; max-width: 600px; margin: 0 auto; }
</style>
