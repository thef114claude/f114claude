import pytest
from f114claude.models import TokenInput, MetricScores, VerdictResult, ClaudeVerdict


def test_token_input_requires_contract_address():
    with pytest.raises(TypeError):
        TokenInput()


def test_token_input_defaults():
    t = TokenInput(contract_address="abc123")
    assert t.narratives == []
    assert t.mention_series == []
    assert t.lp_locked_pct == 0.0
    assert t.holder_count == 0
    assert t.has_audit is False
    assert t.mint_authority_active is True


def test_metric_scores_final_score_all_100():
    m = MetricScores(
        narrative_coherence=100.0,
        hype_velocity=100.0,
        chain_health=100.0,
        rug_risk=100.0,
        viral_score=100.0,
    )
    assert m.final_score() == 100.0


def test_metric_scores_narrative_weight():
    m = MetricScores(
        narrative_coherence=100.0,
        hype_velocity=0.0,
        chain_health=0.0,
        rug_risk=0.0,
        viral_score=0.0,
    )
    assert abs(m.final_score() - 25.0) < 0.01


def test_metric_scores_rug_weight():
    m = MetricScores(
        narrative_coherence=0.0,
        hype_velocity=0.0,
        chain_health=0.0,
        rug_risk=100.0,
        viral_score=0.0,
    )
    assert abs(m.final_score() - 25.0) < 0.01


def test_metric_scores_hype_weight():
    m = MetricScores(0.0, 100.0, 0.0, 0.0, 0.0)
    assert abs(m.final_score() - 15.0) < 0.01


def test_verdict_result_creation():
    m = MetricScores(80, 70, 75, 85, 60)
    r = VerdictResult(
        verdict=ClaudeVerdict.ALPHA,
        score=76.0,
        metrics=m,
        explanation="Strong signal detected.",
        contract_address="abc",
    )
    assert r.verdict == ClaudeVerdict.ALPHA
    assert r.score == 76.0


def test_claude_verdict_enum_values():
    assert ClaudeVerdict.BASED.value == "BASED"
    assert ClaudeVerdict.RUG.value == "RUG"
    assert len(list(ClaudeVerdict)) == 6


def test_metric_scores_all_zero():
    m = MetricScores(0, 0, 0, 0, 0)
    assert m.final_score() == 0.0


def test_metric_weights_sum_to_one():
    weights = [0.25, 0.15, 0.25, 0.25, 0.10]
    assert abs(sum(weights) - 1.0) < 1e-9
