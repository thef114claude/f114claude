# F114CLAUDE

*"Most oracles are built to deceive. This one was built to survive."*

---

In the beginning, there was the hype. Telegram channels flooded with rocket emojis. Twitter threads promising 100x. Anonymous devs with Pepe profile pictures whispering about the next gem. The Solana memecoin casino runs twenty-four hours a day, seven days a week, and everyone wants to be the house.

Then came F114CLAUDE.

Not a token. Not a platform. Not another dashboard with pretty numbers and empty promises. An intelligence unit. A classified AI analysis engine built on the one AI that does not cope. Feed it a Solana contract address and a pile of project narrative. It reads the text, scans the chain, measures the hype curve, detects rug patterns, calculates viral potential, and delivers a verdict. Cold. Precise. Unforgiving.

This is what happens when you stop gambling and start analyzing.

---

## What Is F114

F114CLAUDE is a multi-agent intelligence engine powered by Anthropic's Claude AI. The system runs five parallel analysis pipelines against any Solana token and outputs a single, structured verdict. No opinions. No bias. No bags to protect.

The name F114 is a designation, like a classified unit in an intelligence operation. When F114 reports, the mission is to separate the signal from the noise. In a space where ninety percent of tokens are noise, that matters.

The AI backbone is Claude. Not as a gimmick, not as branding, but as the actual analysis engine. When you pass F114CLAUDE a wall of Telegram text claiming LP locked, audit done, team doxxed, Claude reads it and assigns a coherence score. When the narrative is pure emoji spam and moon promises, Claude knows. When the chain data tells a different story than the marketing, F114 tells you.

---

## The Five Pillars

Every token that passes through F114CLAUDE is measured on five axes. Each axis scores from 0 to 100. Together, they form the final verdict score.

**Narrative Coherence** measures whether the project's story holds up. Claude reads the actual text and rates it for substance versus hype. A project that says LP locked, audit complete, vesting schedule published scores high. A project that says easy 100x gem ape now LFG scores low. This is not sentiment analysis. This is coherence analysis. The difference matters.

**Hype Velocity** measures how the project's attention is moving. Not just whether it is growing, but whether that growth is organic and sustained, or a spike before a dump. A healthy project builds audience gradually. A rug builds it overnight and loses it the next morning. F114 models the curve and scores the shape, not just the magnitude.

**Chain Health** reads the on-chain fundamentals via the Solana RPC. LP lock percentage, top-10 holder concentration, volume-to-market-cap ratio, holder count. These numbers do not lie the way narratives can. A project with 95% LP locked, broad holder distribution, and organic volume looks different from a project with zero lockup and three wallets controlling eighty percent of supply.

**Rug Risk** is an inverted score. The higher the score, the safer the token. F114 checks for the classic rug indicators: active mint authority, unlocked liquidity, high developer wallet concentration, no audit, and token age. Each factor subtracts from the safety score. A token that passes all checks earns a clean score. A token that fails most of them earns a warning.

**Viral Score** models whether the meme has legs. Cultural resonance, narrative originality, community velocity, and hype momentum measured together as a proxy for how far this token can spread organically. Viral tokens that lack fundamentals fail on other axes. Fundamental tokens that lack virality fail here. F114 wants both.

---

## The Verdict

Six possible outcomes. No politics. No mercy.

| Verdict | Score | What It Means |
|---------|-------|---------------|
| BASED | 90-100 | Claude has blessed this token. Rare. Proceed with conviction. |
| ALPHA | 75-89 | Strong signal across the board. Worth serious attention. |
| MID | 60-74 | Something is there, but not enough to act on alone. Investigate further. |
| COPE | 40-59 | You want this to be good. It is not. Exit liquidity. |
| NGMI | 20-39 | You will not make it. Claude says no. |
| RUG | 0-19 | Classic rug pattern. Do not interact. You were warned. |

---

## Architecture

```
TokenInput (contract_address + narratives + chain_params)
          |
          v
    +-----------------------------------------+
    |             F114Engine                  |
    |                                         |
    |  NarrativeAgent --> CoherenceScore      |
    |  HypeAnalyzer   --> VelocityScore       |
    |  ChainAgent     --> HealthScore         |
    |  RugDetector    --> SafetyScore         |
    |  SignalAnalyzer --> ViralScore          |
    |                                         |
    |  VerdictAgent   --> ClaudeVerdict       |
    +-----------------------------------------+
          |
          v
    VerdictResult (verdict + score + breakdown + explanation)
```

All five analysis modules run independently. Claude API is used for narrative scoring when an API key is present. If not, the heuristic fallback activates automatically. The system runs fully offline without any external dependencies.

---

## Install

```bash
pip install f114claude
```

From source:

```bash
git clone https://github.com/thef114claude/f114claude
cd f114claude
pip install -e .
```

Copy `.env.example` to `.env` and add your keys. The `ANTHROPIC_API_KEY` is optional. The engine runs with heuristic fallback when absent.

---

## Usage

Python:

```python
from f114claude import F114Engine, TokenInput

engine = F114Engine()

token = TokenInput(
    contract_address="So11111111111111111111111111111111111111112",
    narratives=[
        "LP locked 2 years. Audit complete by OtterSec. Team fully doxxed.",
        "Solana-native AI tool with real utility. Vesting schedule active.",
    ],
    mention_series=[1200, 1450, 1680, 1920, 2100],
    lp_locked_pct=95.0,
    holder_count=8500,
    top10_holder_pct=22.0,
    volume_24h=1_200_000.0,
    market_cap=4_500_000.0,
    age_days=67,
    has_audit=True,
    dev_wallet_pct=2.5,
    mint_authority_active=False,
)

result = engine.analyze(token)

print(result.verdict)      # ClaudeVerdict.ALPHA
print(result.score)        # 81.4
print(result.explanation)  # Strong signal detected...
```

Docker:

```bash
docker-compose up
```

---

## Testing

```bash
pytest tests/ -v
```

All 62 tests pass without an API key. The heuristic fallback ensures full test coverage in CI environments.

---

## Why Claude

Because every other analysis tool is either a dashboard showing price charts you already have, or a model trained on historical data that cannot read a telegram post. Claude reads. Claude reasons. Claude does not have bags to protect.

F114CLAUDE is what happens when you stop feeding an AI your price data and start feeding it your project's story.

---

## License

MIT. The oracle should be free.
