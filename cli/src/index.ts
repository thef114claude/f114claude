#!/usr/bin/env node
import { execSync } from 'child_process';
import { VerdictResult, ClaudeVerdict } from './types';

const COLORS: Record<ClaudeVerdict, string> = {
  BASED: '\x1b[32m',
  ALPHA: '\x1b[36m',
  MID: '\x1b[33m',
  COPE: '\x1b[35m',
  NGMI: '\x1b[31m',
  RUG: '\x1b[41m\x1b[37m',
};
const RESET = '\x1b[0m';

function bar(score: number): string {
  const filled = Math.floor(score / 10);
  return '█'.repeat(filled) + '░'.repeat(10 - filled) + ` ${score.toFixed(1)}`;
}

function print(r: VerdictResult): void {
  const color = COLORS[r.verdict];
  console.log('\n╔══════════════════════════════════════════╗');
  console.log(`║  F114CLAUDE ORACLE  ${color}${r.verdict.padEnd(8)}${RESET}            ║`);
  console.log('╠══════════════════════════════════════════╣');
  console.log(`║  ${r.contractAddress.slice(0, 40).padEnd(40)}  ║`);
  console.log(`║  Score    ${bar(r.score).padEnd(31)}  ║`);
  console.log('╠══════════════════════════════════════════╣');
  console.log(`║  Narrative  ${bar(r.metrics.narrativeCoherence).padEnd(29)}  ║`);
  console.log(`║  Hype       ${bar(r.metrics.hypeVelocity).padEnd(29)}  ║`);
  console.log(`║  Chain      ${bar(r.metrics.chainHealth).padEnd(29)}  ║`);
  console.log(`║  Rug Risk   ${bar(r.metrics.rugRisk).padEnd(29)}  ║`);
  console.log(`║  Viral      ${bar(r.metrics.viralScore).padEnd(29)}  ║`);
  console.log('╠══════════════════════════════════════════╣');
  const words = r.explanation.match(/.{1,40}(\s|$)/g) || [r.explanation];
  for (const line of words) {
    console.log(`║  ${line.trim().padEnd(40)}  ║`);
  }
  console.log('╚══════════════════════════════════════════╝\n');
}

function main(): void {
  const [, , ca, ...rest] = process.argv;
  if (!ca) {
    console.error('Usage: f114 <contract_address> [narrative...]');
    process.exit(1);
  }

  const narrative = rest.join(' ').replace(/"/g, '\\"');
  const pyScript = [
    'from f114claude.engine import F114Engine',
    'from f114claude.models import TokenInput',
    'import json',
    'e = F114Engine()',
    `t = TokenInput(contract_address="${ca}", narratives=["${narrative}"] if "${narrative}" else [])`,
    'r = e.analyze(t)',
    'print(json.dumps({"verdict": r.verdict.value, "score": r.score,',
    '"metrics": {"narrativeCoherence": r.metrics.narrative_coherence,',
    '"hypeVelocity": r.metrics.hype_velocity, "chainHealth": r.metrics.chain_health,',
    '"rugRisk": r.metrics.rug_risk, "viralScore": r.metrics.viral_score},',
    '"explanation": r.explanation, "contractAddress": r.contract_address}))',
  ].join('\n');

  try {
    const out = execSync(`python -c "${pyScript}"`, { encoding: 'utf-8' });
    print(JSON.parse(out.trim()) as VerdictResult);
  } catch (e: unknown) {
    console.error('Error:', (e as Error).message);
    process.exit(1);
  }
}

main();
