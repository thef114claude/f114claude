import pytest
from f114claude.models import TokenInput


@pytest.fixture
def basic_token():
    return TokenInput(contract_address="So11111111111111111111111111111111111111112")


@pytest.fixture
def good_token():
    return TokenInput(
        contract_address="So11111111111111111111111111111111111111112",
        narratives=["LP locked. Audit done. Team doxxed. Real utility."],
        mention_series=[100.0, 120.0, 145.0, 160.0, 180.0],
        lp_locked_pct=95.0,
        holder_count=5000,
        top10_holder_pct=25.0,
        volume_24h=500_000.0,
        market_cap=2_000_000.0,
        age_days=45,
        has_audit=True,
        dev_wallet_pct=3.0,
        mint_authority_active=False,
    )


@pytest.fixture
def rug_token():
    return TokenInput(
        contract_address="RUG1111111111111111111111111111111111111111",
        narratives=["\U0001f680\U0001f680\U0001f680 100x moon gem ape now LFG send it WAGMI"],
        mention_series=[10.0, 500.0, 20.0, 5.0],
        lp_locked_pct=0.0,
        holder_count=50,
        top10_holder_pct=95.0,
        volume_24h=1000.0,
        market_cap=50_000.0,
        age_days=1,
        has_audit=False,
        dev_wallet_pct=45.0,
        mint_authority_active=True,
    )
