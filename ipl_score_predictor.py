import numpy as np
from typing import Dict, Any, List

def predict_win_probability(
    runs_required: int,
    balls_remaining: int,
    wickets_remaining: int,
    target: int,
    current_run_rate: float,
    verbose: bool = False
) -> Dict[str, Any]:
    """
    Predicts the win probability of the chasing team in an IPL match
    using an explainable resource-based heuristic model.
    
    Args:
        runs_required: Runs needed to win.
        balls_remaining: Deliveries left in the innings.
        wickets_remaining: Batters still available.
        target: Total runs to chase.
        current_run_rate: Runs scored per over so far.
        verbose: Whether to include debugging/logic components.
    """
    
    # 0. Edge Cases & Boundary Logic
    if runs_required <= 0:
        return {"Win Probability (%)": 100.0, "Match State": "Victory Achieved", "Status": "Finished"}
    
    if balls_remaining <= 0:
        return {"Win Probability (%)": 0.0, "Match State": "Defeat", "Status": "Finished"}
    
    if wickets_remaining <= 0:
        return {"Win Probability (%)": 0.0, "Match State": "All Out", "Status": "Finished"}

    # 1. Core Metrics
    rrr = (runs_required * 6) / balls_remaining
    crr = current_run_rate
    
    # 2. Dynamic Phase Weighting
    # The pressure amplifies as the death overs approach.
    if balls_remaining > 84:   # Powerplay/Early Middle
        phase_weight = 0.85
    elif balls_remaining > 36: # Middle Overs
        phase_weight = 1.0
    elif balls_remaining > 12: # Death Overs Start
        phase_weight = 1.25
    else:                      # Final 2 Overs
        phase_weight = 1.6
        
    # 3. Pressure Index (0 to 1 scale roughly)
    # Increases with RRR, decreases with resources (wickets/balls)
    pressure = (
        (rrr / 20.0) * 0.4 + 
        (1 - wickets_remaining / 10.0) * 0.4 + 
        (1 - balls_remaining / 120.0) * 0.2
    )

    # 4. Momentum Factor
    # Ratio of current performance vs required performance
    # Stronger momentum bonus for maintaining CRR > RRR
    momentum_factor = (crr / rrr) if rrr > 0 else 2.0
    momentum_bonus = max(-0.5, min(0.5, (momentum_factor - 1.0) * 0.7))
    
    # 5. Resource Score
    # How much "gas" is in the tank vs how much is "needed"
    # Weighted heavily towards wickets in T20
    resource_score = (wickets_remaining / 10.0) * 0.75 + (balls_remaining / 120.0) * 0.25
    
    # 6. Combined Win Probability Score (The Heuristic)
    # Balanced at 0.5. Positive favors chasing team, negative favors bowling team.
    win_score = (
        (resource_score - 0.4) # Chasers start with slight resource advantage usually
        + momentum_bonus
        - (pressure * 0.5)
    )
    
    # Normalize with phase intensity
    win_score *= phase_weight
    
    # Sigmoid-like mapping to [0, 1]
    probability = np.clip(0.5 + (win_score / 2.0), 0.01, 0.99)
    
    # 7. Match State Interpretation
    if probability > 0.85:
        state = "Total Command"
    elif probability > 0.70:
        state = "Strongly Favouring Chasers"
    elif probability > 0.55:
        state = "Slight Edge to Chasers"
    elif probability > 0.45:
        state = "Dead Even / Balanced"
    elif probability > 0.30:
        state = "Bowling Side Favourites"
    elif probability > 0.15:
        state = "Crisis for Chasers"
    else:
        state = "Near Impossible"

    result = {
        "Win Probability (%)": round(float(probability * 100), 2),
        "Match State": state,
        "Status": "Live"
    }

    if verbose:
        result.update({
            "Required Run Rate": round(rrr, 2),
            "Pressure Index": round(float(pressure), 3),
            "Momentum Factor": round(float(momentum_factor), 3),
            "Resource Balance": round(float(resource_score), 3)
        })

    return result

if __name__ == "__main__":
    # Internal CLI for demonstration
    print("--- IPL SCORE PREDICTOR v2.0 ---")
    demo_scenarios = [
        (40, 30, 7, 180, 8.5),   # Moderate chase
        (15, 6, 2, 160, 6.0),    # High pressure finale
        (120, 90, 9, 200, 9.0),  # Early middle overs, steady
        (5, 0, 10, 160, 8.0),    # Match ended (Balls used up)
    ]
    
    for r, b, w, t, crr in demo_scenarios:
        pred = predict_win_probability(r, b, w, t, crr, verbose=True)
        print(f"\nScenario: {r} needed off {b} balls ({w} wkts left)")
        print(f"Result: {pred['Win Probability (%)']}% | {pred['Match State']}")
