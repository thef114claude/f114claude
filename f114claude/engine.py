from f114claude.models import TokenInput, MetricScores, VerdictResult
from f114claude.agents.narrative_agent import NarrativeAgent
from f114claude.agents.chain_agent import ChainAgent
from f114claude.agents.verdict_agent import VerdictAgent
from f114claude.analyzers.hype_analyzer import HypeAnalyzer
from f114claude.analyzers.signal_analyzer import SignalAnalyzer
from f114claude.analyzers.rug_detector import RugDetector


class F114Engine:
    def __init__(self):
        self.narrative_agent = NarrativeAgent()
        self.chain_agent = ChainAgent()
        self.verdict_agent = VerdictAgent()
        self.hype_analyzer = HypeAnalyzer()
        self.signal_analyzer = SignalAnalyzer()
        self.rug_detector = RugDetector()

    def analyze(self, token: TokenInput) -> VerdictResult:
        narrative_llm = self.narrative_agent.score(token.narratives)
        signal_clarity = self.signal_analyzer.analyze_clarity(token.narratives)
        coherence = (narrative_llm * 0.5) + (signal_clarity * 0.5)

        hype_velocity = self.hype_analyzer.analyze(token.mention_series)

        lp_score = min(token.lp_locked_pct, 100.0)
        holder_score = (
            min(token.holder_count / 1000.0 * 100.0, 100.0)
            if token.holder_count > 0
            else 0.0
        )
        top10_score = max(0.0, 100.0 - token.top10_holder_pct)
        if token.market_cap > 0:
            vol_ratio = (token.volume_24h / token.market_cap) * 100.0
            volume_score = min(vol_ratio * 10.0, 100.0)
        else:
            volume_score = 0.0
        chain_health = (lp_score * 0.4) + (top10_score * 0.3) + (volume_score * 0.3)

        rug_risk = self.rug_detector.analyze(token)

        viral_base = (
            (coherence * 0.4)
            + (hype_velocity * 0.3)
            + (min(token.holder_count / 500.0, 100.0) * 0.3)
        )
        viral_score = min(100.0, max(0.0, viral_base))

        metrics = MetricScores(
            narrative_coherence=min(100.0, max(0.0, coherence)),
            hype_velocity=min(100.0, max(0.0, hype_velocity)),
            chain_health=min(100.0, max(0.0, chain_health)),
            rug_risk=min(100.0, max(0.0, rug_risk)),
            viral_score=viral_score,
        )

        return self.verdict_agent.verdict(token, metrics)
