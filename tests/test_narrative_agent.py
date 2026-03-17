import pytest
from f114claude.agents.narrative_agent import NarrativeAgent


@pytest.fixture
def agent():
    return NarrativeAgent()


def test_agent_init_does_not_crash(agent):
    assert agent is not None


def test_heuristic_empty_narratives(agent):
    assert agent._heuristic_score([]) == 50.0


def test_heuristic_high_signal_narrative(agent):
    text = "LP locked 2 years. Full audit by OtterSec. Team doxxed with KYC. Real utility with vesting."
    assert agent._heuristic_score([text]) >= 70.0


def test_heuristic_pure_hype_scores_low(agent):
    text = "moon 100x gem ape lfg send it wagmi pump lambo easy guaranteed"
    assert agent._heuristic_score([text]) < 50.0


def test_heuristic_mixed_narrative(agent):
    text = "team doxxed roadmap locked but also moon ape"
    score = agent._heuristic_score([text])
    assert 0.0 <= score <= 100.0


def test_heuristic_signal_beats_noise(agent):
    signal = "LP locked. Audit done. Team doxxed. Vesting published. Utility verified."
    noise = "\U0001f680\U0001f680 100x moon gem ape LFG WAGMI send it pump lambo easy money"
    assert agent._heuristic_score([signal]) > agent._heuristic_score([noise])


def test_heuristic_score_always_in_range(agent):
    for text in ["solid project", "", "moon moon moon", "audit locked doxxed"]:
        score = agent._heuristic_score([text])
        assert 0.0 <= score <= 100.0


def test_heuristic_multiple_narratives(agent):
    narratives = [
        "LP locked. Audit done.",
        "moon 100x gem ape",
        "team doxxed vesting verified",
    ]
    score = agent._heuristic_score(narratives)
    assert 0.0 <= score <= 100.0


def test_heuristic_whitespace_only(agent):
    score = agent._heuristic_score(["   ", "\t\n"])
    assert 0.0 <= score <= 100.0


def test_heuristic_no_keywords(agent):
    score = agent._heuristic_score(["the quick brown fox jumps over the lazy dog"])
    assert 0.0 <= score <= 100.0
