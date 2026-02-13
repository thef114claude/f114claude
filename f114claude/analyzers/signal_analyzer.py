import re
import statistics

HYPE_KEYWORDS = {
    "moon", "100x", "gem", "ape", "lfg", "wagmi", "pump", "lambo",
    "send", "guaranteed", "easy", "degen", "fomo", "ngmi",
    "\U0001f680", "\U0001f319", "\U0001f48e",
}

SIGNAL_KEYWORDS = {
    "locked", "audit", "doxxed", "vesting", "verified", "team",
    "roadmap", "utility", "partnership", "whitepaper", "ottersec",
}


class SignalAnalyzer:
    def analyze_clarity(self, narratives: list) -> float:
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
            clarity = max(0.0, min(100.0, 85.0 - (noise_ratio * 200.0) + signal_boost))
            scores.append(clarity)

        return statistics.mean(scores) if scores else 50.0
