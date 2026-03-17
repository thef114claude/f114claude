import pytest
from f114claude.analyzers.hype_analyzer import HypeAnalyzer
from f114claude.analyzers.signal_analyzer import SignalAnalyzer
from f114claude.analyzers.rug_detector import RugDetector
from f114claude.models import TokenInput


@pytest.fixture
def hype():
    return HypeAnalyzer()


@pytest.fixture
def signal():
    return SignalAnalyzer()


@pytest.fixture
def rug():
    return RugDetector()


def test_hype_insufficient_data_returns_50(hype):
    assert hype.analyze([]) == 50.0
    assert hype.analyze([100.0]) == 50.0


def test_hype_growing_series_scores_high(hype):
    series = [100.0, 150.0, 200.0, 280.0, 350.0]
    assert hype.analyze(series) > 50.0


def test_hype_declining_series_scores_low(hype):
    series = [500.0, 300.0, 150.0, 80.0, 20.0]
    assert hype.analyze(series) < 50.0


def test_hype_stable_series_scores_mid(hype):
    series = [100.0, 102.0, 99.0, 101.0, 100.0]
    score = hype.analyze(series)
    assert 30.0 <= score <= 80.0


def test_hype_score_capped_at_100(hype):
    series = [1.0, 1000.0, 10000.0, 100000.0]
    assert hype.analyze(series) <= 100.0


def test_signal_empty_narratives_returns_50(signal):
    assert signal.analyze_clarity([]) == 50.0


def test_signal_high_signal_beats_pure_hype(signal):
    good = ["LP locked 2 years. Full audit by OtterSec. Team doxxed. Vesting schedule."]
    bad = ["\U0001f680\U0001f680\U0001f680 100x moon gem ape LFG send it WAGMI easy money"]
    assert signal.analyze_clarity(good) > signal.analyze_clarity(bad)


def test_signal_hype_keywords_lower_score(signal):
    pure_hype = ["moon 100x gem ape lfg send it wagmi pump lambo guaranteed easy"]
    assert signal.analyze_clarity(pure_hype) < 50.0


def test_signal_score_always_in_range(signal):
    for text in ["solid project", "", "moon moon moon moon moon", "audit locked doxxed vesting"]:
        score = signal.analyze_clarity([text])
        assert 0.0 <= score <= 100.0


def test_rug_low_risk_token_scores_high(rug):
    t = TokenInput(
        contract_address="abc",
        lp_locked_pct=100.0,
        has_audit=True,
        dev_wallet_pct=2.0,
        mint_authority_active=False,
        age_days=90,
        top10_holder_pct=20.0,
    )
    assert rug.analyze(t) >= 70.0


def test_rug_high_dev_wallet_reduces_score(rug):
    low = TokenInput(contract_address="a", dev_wallet_pct=2.0, lp_locked_pct=100.0, mint_authority_active=False, has_audit=True, age_days=60)
    high = TokenInput(contract_address="a", dev_wallet_pct=40.0, lp_locked_pct=100.0, mint_authority_active=False, has_audit=True, age_days=60)
    assert rug.analyze(low) > rug.analyze(high)


def test_rug_unlocked_lp_reduces_score(rug):
    locked = TokenInput(contract_address="a", lp_locked_pct=100.0, dev_wallet_pct=2.0, mint_authority_active=False, has_audit=True, age_days=60)
    unlocked = TokenInput(contract_address="a", lp_locked_pct=0.0, dev_wallet_pct=2.0, mint_authority_active=False, has_audit=True, age_days=60)
    assert rug.analyze(locked) > rug.analyze(unlocked)


def test_rug_no_audit_reduces_score(rug):
    audited = TokenInput(contract_address="a", has_audit=True, lp_locked_pct=100.0, dev_wallet_pct=2.0, mint_authority_active=False, age_days=60)
    no_audit = TokenInput(contract_address="a", has_audit=False, lp_locked_pct=100.0, dev_wallet_pct=2.0, mint_authority_active=False, age_days=60)
    assert rug.analyze(audited) > rug.analyze(no_audit)


def test_rug_full_risk_near_zero(rug):
    worst = TokenInput(
        contract_address="rug",
        lp_locked_pct=0.0,
        has_audit=False,
        dev_wallet_pct=50.0,
        mint_authority_active=True,
        age_days=1,
        top10_holder_pct=99.0,
    )
    assert rug.analyze(worst) <= 10.0


def test_rug_young_token_penalized(rug):
    old = TokenInput(contract_address="a", age_days=90, lp_locked_pct=80.0, has_audit=True, dev_wallet_pct=5.0, mint_authority_active=False)
    young = TokenInput(contract_address="a", age_days=2, lp_locked_pct=80.0, has_audit=True, dev_wallet_pct=5.0, mint_authority_active=False)
    assert rug.analyze(old) > rug.analyze(young)
