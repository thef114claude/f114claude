import pytest
from f114claude.engine import F114Engine
from f114claude.models import TokenInput, VerdictResult, ClaudeVerdict


@pytest.fixture
def engine():
    return F114Engine()


def test_engine_initializes(engine):
    assert engine.narrative_agent is not None
    assert engine.chain_agent is not None
    assert engine.verdict_agent is not None


def test_engine_returns_verdict_result(engine, basic_token):
    result = engine.analyze(basic_token)
    assert isinstance(result, VerdictResult)


def test_engine_verdict_is_valid_enum(engine, basic_token):
    result = engine.analyze(basic_token)
    assert result.verdict in list(ClaudeVerdict)


def test_engine_score_in_range(engine, basic_token):
    result = engine.analyze(basic_token)
    assert 0.0 <= result.score <= 100.0


def test_engine_good_token_scores_higher_than_rug(engine, good_token, rug_token):
    good = engine.analyze(good_token)
    rug = engine.analyze(rug_token)
    assert good.score > rug.score


def test_engine_rug_token_verdict_is_cope_or_worse(engine, rug_token):
    result = engine.analyze(rug_token)
    assert result.verdict in {ClaudeVerdict.COPE, ClaudeVerdict.NGMI, ClaudeVerdict.RUG}


def test_engine_metrics_all_in_range(engine, good_token):
    result = engine.analyze(good_token)
    for attr in ["narrative_coherence", "hype_velocity", "chain_health", "rug_risk", "viral_score"]:
        val = getattr(result.metrics, attr)
        assert 0.0 <= val <= 100.0, f"{attr} = {val} out of range"


def test_engine_empty_narratives(engine):
    t = TokenInput(contract_address="abc", narratives=[], lp_locked_pct=80.0, has_audit=True, dev_wallet_pct=5.0, mint_authority_active=False, age_days=60)
    result = engine.analyze(t)
    assert isinstance(result, VerdictResult)


def test_engine_no_holders(engine):
    t = TokenInput(contract_address="abc", holder_count=0)
    result = engine.analyze(t)
    assert result.metrics.chain_health >= 0.0


def test_engine_locked_lp_increases_rug_score(engine):
    locked = TokenInput(contract_address="a", lp_locked_pct=100.0, dev_wallet_pct=2.0, mint_authority_active=False, has_audit=True, age_days=60)
    unlocked = TokenInput(contract_address="a", lp_locked_pct=0.0, dev_wallet_pct=2.0, mint_authority_active=False, has_audit=True, age_days=60)
    assert engine.analyze(locked).metrics.rug_risk > engine.analyze(unlocked).metrics.rug_risk


def test_engine_high_volume_improves_chain_health(engine):
    high = TokenInput(contract_address="a", volume_24h=1_000_000.0, market_cap=2_000_000.0, lp_locked_pct=80.0)
    low = TokenInput(contract_address="a", volume_24h=100.0, market_cap=2_000_000.0, lp_locked_pct=80.0)
    assert engine.analyze(high).metrics.chain_health > engine.analyze(low).metrics.chain_health


def test_engine_contract_address_preserved(engine):
    t = TokenInput(contract_address="UNIQUE_CA_12345")
    result = engine.analyze(t)
    assert result.contract_address == "UNIQUE_CA_12345"


def test_engine_explanation_non_empty(engine, basic_token):
    result = engine.analyze(basic_token)
    assert len(result.explanation) > 10


def test_engine_mint_authority_active_hurts_rug_score(engine):
    safe = TokenInput(contract_address="a", mint_authority_active=False, lp_locked_pct=80.0, dev_wallet_pct=2.0, has_audit=True, age_days=60)
    risky = TokenInput(contract_address="a", mint_authority_active=True, lp_locked_pct=80.0, dev_wallet_pct=2.0, has_audit=True, age_days=60)
    assert engine.analyze(safe).metrics.rug_risk > engine.analyze(risky).metrics.rug_risk


def test_engine_high_signal_narrative_improves_coherence(engine):
    good = TokenInput(contract_address="a", narratives=["LP locked. Audit done. Team doxxed. Vesting published. Utility verified."])
    bad = TokenInput(contract_address="a", narratives=["\U0001f680\U0001f680 100x moon gem ape LFG WAGMI send it pump lambo"])
    assert engine.analyze(good).metrics.narrative_coherence > engine.analyze(bad).metrics.narrative_coherence
