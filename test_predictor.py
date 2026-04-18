import pytest
from ipl_score_predictor import predict_win_probability

def test_typical_scenario():
    # 40 runs in 30 balls with 7 wickets is very doable
    result = predict_win_probability(40, 30, 7, 180, 8.5)
    assert result["Win Probability (%)"] > 50
    assert result["Status"] == "Live"

def test_zero_balls_remaining():
    # Should be 0% even if only 1 run needed
    result = predict_win_probability(1, 0, 10, 160, 8.0)
    assert result["Win Probability (%)"] == 0
    assert result["Status"] == "Finished"

def test_victory_achieved():
    # Should be 100% if runs required is 0
    result = predict_win_probability(0, 10, 10, 160, 8.0)
    assert result["Win Probability (%)"] == 100
    assert result["Status"] == "Finished"

def test_all_out():
    # Should be 0% if 0 wickets left
    result = predict_win_probability(10, 10, 0, 160, 8.0)
    assert result["Win Probability (%)"] == 0
    assert result["Status"] == "Finished"

def test_verbose_mode():
    result = predict_win_probability(30, 18, 5, 170, 7.5, verbose=True)
    assert "Pressure Index" in result
    assert "Momentum Factor" in result
    assert isinstance(result["Win Probability (%)"], float)
