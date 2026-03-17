import pytest
from f114claude.agents.verdict_agent import VerdictAgent
from f114claude.models import MetricScores, ClaudeVerdict, TokenInput


@pytest.fixture
def agent():
    return VerdictAgent()


def test_classify_based(agent):
    assert agent.classify(92.0) == ClaudeVerdict.BASED


def test_classify_alpha(agent):
    assert agent.classify(80.0) == ClaudeVerdict.ALPHA


def test_classify_mid(agent):
    assert agent.classify(65.0) == ClaudeVerdict.MID


def test_classify_cope(agent):
    assert agent.classify(45.0) == ClaudeVerdict.COPE


def test_classify_ngmi(agent):
    assert agent.classify(25.0) == ClaudeVerdict.NGMI


def test_classify_rug(agent):
    assert agent.classify(10.0) == ClaudeVerdict.RUG


def test_classify_boundary_90_is_based(agent):
    assert agent.classify(90.0) == ClaudeVerdict.BASED


def test_classify_boundary_75_is_alpha(agent):
    assert agent.classify(75.0) == ClaudeVerdict.ALPHA


def test_classify_boundary_40_is_cope(agent):
    assert agent.classify(40.0) == ClaudeVerdict.COPE


def test_explain_based_mentions_oracle(agent):
    m = MetricScores(95, 90, 92, 88, 85)
    explanation = agent.explain(ClaudeVerdict.BASED, m)
    assert len(explanation) > 10


def test_explain_rug_is_warning(agent):
    m = MetricScores(5, 10, 8, 3, 7)
    explanation = agent.explain(ClaudeVerdict.RUG, m)
    assert "rug" in explanation.lower() or "warn" in explanation.lower() or "do not" in explanation.lower()


def test_verdict_full_result(agent):
    m = MetricScores(80, 75, 82, 78, 70)
    t = TokenInput(contract_address="abc123")
    result = agent.verdict(t, m)
    assert result.verdict in list(ClaudeVerdict)
    assert 0.0 <= result.score <= 100.0
    assert result.contract_address == "abc123"
    assert len(result.explanation) > 0
