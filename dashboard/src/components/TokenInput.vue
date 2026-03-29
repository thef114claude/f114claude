<template>
  <div class="token-input">
    <h2>F114CLAUDE ORACLE</h2>
    <p class="subtitle">Feed it a contract. Get back the truth.</p>
    <form @submit.prevent="$emit('analyze', contractAddress, narrative)">
      <input
        v-model="contractAddress"
        type="text"
        placeholder="Solana contract address..."
        :disabled="loading"
      />
      <textarea
        v-model="narrative"
        placeholder="Paste project narrative, tweets, or description (optional)..."
        rows="3"
        :disabled="loading"
      />
      <button type="submit" :disabled="loading || !contractAddress">
        {{ loading ? 'ANALYZING...' : 'ANALYZE' }}
      </button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
defineEmits<{ analyze: [ca: string, narrative: string] }>()
defineProps<{ loading: boolean }>()
const contractAddress = ref('')
const narrative = ref('')
</script>

<style scoped>
.token-input { padding: 2rem; max-width: 600px; margin: 0 auto; }
h2 { color: #7c3aed; font-size: 1.5rem; letter-spacing: 0.2em; margin-bottom: 0.5rem; }
.subtitle { color: #6b7280; margin-bottom: 1.5rem; font-size: 0.85rem; }
input, textarea { width: 100%; background: #111827; border: 1px solid #374151; color: #e0e0e0;
  padding: 0.75rem; margin-bottom: 0.75rem; border-radius: 4px; font-family: inherit; }
button { width: 100%; padding: 0.75rem; background: #7c3aed; color: white; border: none;
  border-radius: 4px; cursor: pointer; font-family: inherit; letter-spacing: 0.1em; }
button:hover:not(:disabled) { background: #6d28d9; }
button:disabled { opacity: 0.5; cursor: not-allowed; }
</style>
