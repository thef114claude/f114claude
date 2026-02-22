from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from f114claude.models import TokenInput


class RugDetector:
    def analyze(self, token: "TokenInput") -> float:
        risk = 0.0

        if token.dev_wallet_pct > 20:
            risk += 30.0
        elif token.dev_wallet_pct > 10:
            risk += 15.0

        if token.lp_locked_pct < 50:
            risk += 25.0
        elif token.lp_locked_pct < 80:
            risk += 10.0

        if not token.has_audit:
            risk += 15.0

        if token.mint_authority_active:
            risk += 20.0

        if token.age_days < 7:
            risk += 10.0
        elif token.age_days < 30:
            risk += 5.0

        if token.top10_holder_pct > 80:
            risk += 15.0
        elif token.top10_holder_pct > 60:
            risk += 8.0

        return max(0.0, 100.0 - risk)
