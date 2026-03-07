from f114claude.models import TokenInput, MetricScores, VerdictResult, ClaudeVerdict


class VerdictAgent:
    _THRESHOLDS = [
        (90.0, ClaudeVerdict.BASED),
        (75.0, ClaudeVerdict.ALPHA),
        (60.0, ClaudeVerdict.MID),
        (40.0, ClaudeVerdict.COPE),
        (20.0, ClaudeVerdict.NGMI),
    ]

    _EXPLANATIONS = {
        ClaudeVerdict.BASED: (
            "Claude has blessed this token. Rare alignment of strong narrative, "
            "clean chain data, and viral potential. Proceed with conviction."
        ),
        ClaudeVerdict.ALPHA: (
            "Strong signal detected. Above-average fundamentals across the board. "
            "Worth watching closely."
        ),
        ClaudeVerdict.MID: (
            "Mixed signals. Some green flags but not enough to act with high conviction. DYOR."
        ),
        ClaudeVerdict.COPE: (
            "More red flags than green. This has exit liquidity written all over it."
        ),
        ClaudeVerdict.NGMI: "Weak fundamentals. Weak narrative. Claude says no.",
        ClaudeVerdict.RUG: (
            "Classic rug pattern detected. Do not interact. You have been warned."
        ),
    }

    def classify(self, score: float) -> ClaudeVerdict:
        for threshold, verdict in self._THRESHOLDS:
            if score >= threshold:
                return verdict
        return ClaudeVerdict.RUG

    def explain(self, verdict: ClaudeVerdict, metrics: MetricScores) -> str:
        base = self._EXPLANATIONS[verdict]
        weakest_name, weakest_val = min(
            [
                ("narrative", metrics.narrative_coherence),
                ("chain health", metrics.chain_health),
                ("rug safety", metrics.rug_risk),
            ],
            key=lambda x: x[1],
        )
        if weakest_val < 40.0:
            base += f" Weakest signal: {weakest_name} ({weakest_val:.1f}/100)."
        return base

    def verdict(self, token: TokenInput, metrics: MetricScores) -> VerdictResult:
        score = metrics.final_score()
        v = self.classify(score)
        explanation = self.explain(v, metrics)
        return VerdictResult(
            verdict=v,
            score=score,
            metrics=metrics,
            explanation=explanation,
            contract_address=token.contract_address,
        )
