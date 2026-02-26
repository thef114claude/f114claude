import os
import re
import statistics

HYPE_KEYWORDS = {
    "moon", "100x", "gem", "ape", "lfg", "wagmi", "pump", "lambo",
    "send", "guaranteed", "easy", "degen", "fomo",
    "\U0001f680", "\U0001f319", "\U0001f48e",
}

SIGNAL_KEYWORDS = {
    "locked", "audit", "doxxed", "vesting", "verified", "team",
    "roadmap", "utility", "partnership", "whitepaper", "ottersec",
}


class NarrativeAgent:
    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None
        if api_key:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=api_key)
            except Exception:
                pass

    def score(self, narratives: list) -> float:
        if self.client and narratives:
            try:
                return self._llm_score(narratives)
            except Exception:
                pass
        return self._heuristic_score(narratives)

    def _llm_score(self, narratives: list) -> float:
        combined = "\n".join(str(n) for n in narratives[:5])
        response = self.client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=50,
            messages=[{
                "role": "user",
                "content": (
                    "Rate the narrative quality of this Solana memecoin content from 0-100. "
                    "Consider signal vs hype ratio, clarity, and substance. "
                    "Reply with ONLY a number between 0 and 100.\n\n"
                    + combined
                ),
            }],
        )
        text = response.content[0].text.strip()
        match = re.search(r"\d+(?:\.\d+)?", text)
        if match:
            return min(100.0, max(0.0, float(match.group())))
        return 50.0

    def _heuristic_score(self, narratives: list) -> float:
        if not narratives:
            return 50.0

        scores = []
        for text in narratives:
            tokens = re.findall(r"\S+", str(text).lower())
            if not tokens:
                scores.append(50.0)
                continue
            hype_count = sum(1 for t in tokens if t in HYPE_KEYWORDS)
            signal_count = sum(1 for t in tokens if t in SIGNAL_KEYWORDS)
            noise_ratio = hype_count / len(tokens)
            signal_boost = min(signal_count * 5, 30)
            score = max(0.0, min(100.0, 85.0 - (noise_ratio * 200.0) + signal_boost))
            scores.append(score)

        return statistics.mean(scores)
