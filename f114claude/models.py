from dataclasses import dataclass, field
from enum import Enum


class ClaudeVerdict(str, Enum):
    BASED = "BASED"
    ALPHA = "ALPHA"
    MID = "MID"
    COPE = "COPE"
    NGMI = "NGMI"
    RUG = "RUG"


@dataclass
class TokenInput:
    contract_address: str
    narratives: list = field(default_factory=list)
    mention_series: list = field(default_factory=list)
    lp_locked_pct: float = 0.0
    holder_count: int = 0
    top10_holder_pct: float = 0.0
    volume_24h: float = 0.0
    market_cap: float = 0.0
    age_days: int = 0
    has_audit: bool = False
    dev_wallet_pct: float = 0.0
    mint_authority_active: bool = True


@dataclass
class MetricScores:
    narrative_coherence: float
    hype_velocity: float
    chain_health: float
    rug_risk: float
    viral_score: float

    def final_score(self) -> float:
        return (
            self.narrative_coherence * 0.25
            + self.hype_velocity * 0.15
            + self.chain_health * 0.25
            + self.rug_risk * 0.25
            + self.viral_score * 0.10
        )


@dataclass
class VerdictResult:
    verdict: ClaudeVerdict
    score: float
    metrics: MetricScores
    explanation: str
    contract_address: str
