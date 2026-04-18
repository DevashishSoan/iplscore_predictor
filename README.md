# 🏏 IPL Win Probability Predictor v2.0

> An explainable, resource-based match outcome predictor for the Indian Premier League.

This project delivers a sophisticated win probability engine that models cricket chases using human-like reasoning. Unlike black-box ML models, this predictor uses dynamic heuristics based on pressure, momentum, and resource availability to provide transparent and live match states.

## ✨ Key Features

- **🎯 Resource-Heavy Logic**: Weighs wickets and remaining balls heavily to capture the volatility of T20 cricket.
- **📈 Dynamic Phase Weighting**: Higher stakes in the "Death Overs" (last 5) amplify the impact of every run and delivery.
- **⚡ Momentum Tracking**: Analyzes the ratio of Current Run Rate (CRR) vs. Required Run Rate (RRR).
- **🛡️ Edge-Case Safe**: Robustly handles match endings, "all-out" scenarios, and zero-ball conditions.
- **🔍 Explainable API**: Includes a `verbose` mode that exposes the internal indices (Pressure, Resource Balance, Momentum).

## 🚀 Quick Start

### Installation

```bash
pip install numpy pytest
```

### Usage

```python
from ipl_score_predictor import predict_win_probability

# 40 runs needed from 30 balls, 7 wickets in hand
result = predict_win_probability(
    runs_required=40,
    balls_remaining=30,
    wickets_remaining=7,
    target=180,
    current_run_rate=8.5,
    verbose=True
)

print(f"Probability: {result['Win Probability (%)']}%")
print(f"Match State: {result['Match State']}")
```

## 🧪 Testing

The project includes a comprehensive suite of unit tests covering typical match scenarios and edge cases.

```bash
pytest test_predictor.py
```

## 🧠 How it Works

The predictor calculates an internal `win_score` based on three primary factors:

1.  **Resource Score**: `(Wickets / 10 * 0.75) + (Balls / 120 * 0.25)`
2.  **Pressure Index**: Adjusted for `RRR` and approaching innings closure.
3.  **Momentum Bonus**: Rewarding teams maintaining a `CRR` above the `RRR`.

The result is then normalized through a **Phase Intense Weighting** system to reflect the increasing tension of the match.

---
*Developed as a demonstration for DevCure Autonomous QA Platform.*
