# CLAUDE.md — f114claude

## What This Is

Multi-agent Solana meme coin intelligence engine. Claude AI powers narrative coherence analysis. Five metrics produce one ClaudeVerdict.

## Running

```bash
pip install -e ".[dev]"
pytest tests/ -v
python -c "from f114claude import F114Engine, TokenInput; e = F114Engine(); print(e.analyze(TokenInput(contract_address='test')).verdict)"
```

## Key Files

- `f114claude/engine.py` — F114Engine, main entry point
- `f114claude/models.py` — TokenInput, MetricScores, VerdictResult, ClaudeVerdict
- `f114claude/agents/narrative_agent.py` — Claude API + heuristic fallback
- `f114claude/agents/verdict_agent.py` — classification thresholds
- `f114claude/analyzers/` — hype, signal, rug analysis

## Tests

62 tests, all pass without API key. Heuristic fallback is always active.

## Metric Weights

narrative_coherence x 0.25 + hype_velocity x 0.15 + chain_health x 0.25 + rug_risk x 0.25 + viral_score x 0.10

## ClaudeVerdict Thresholds

BASED >= 90 | ALPHA >= 75 | MID >= 60 | COPE >= 40 | NGMI >= 20 | RUG < 20
