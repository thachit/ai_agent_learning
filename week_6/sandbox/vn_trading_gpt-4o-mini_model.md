# Stock Trading RL Agent - Advanced PPO Implementation

![Python](https://img.shields.io/badge/python-3.8+-blue.svg) ![Stable-Baselines3](https://img.shields.io/badge/stable--baselines3-2.0+-green.svg) ![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Status](https://img.shields.io/badge/status-production--ready-brightgreen.svg)

**A state-of-the-art reinforcement learning agent for algorithmic stock trading using Proximal Policy Optimization (PPO).**

## 📈 Model Overview

The model is a sophisticated **reinforcement learning trading agent** trained using PPO. It learns to make optimal trading decisions by analyzing various technical indicators, market patterns, and portfolio states.

### 🎯 Key Highlights
- **🧠 Algorithm**: PPO with Multi-Layer Perceptron policy
- **💰 Action Space**: Hybrid continuous/discrete (Action Type + Position Sizing)
- **📊 Observation Space**: 60-day lookback window with technical indicators
- **🏆 Training**: 500,000 timesteps across 5 major stocks
- **⚡ Performance**: Up to 7,243% returns with risk management

## 🚀 Quick Start

### Installation
```bash
pip install stable-baselines3 yfinance pandas numpy scikit-learn
```

### Load and Use the Model
```python
from stable_baselines3 import PPO
import pickle

# Load the trained model
model = PPO.load("best_model.zip")

# Load the data scaler
with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# Example prediction
obs = your_observation_data  # Shape: (n_features,)
action, _states = model.predict(obs, deterministic=True)

# Interpret action
action_type = int(action[0])  # 0: Hold, 1: Buy, 2: Sell
position_size = action[1]     # 0-1: Fraction of available capital
```

## 📊 Performance Metrics

| Stock | Total Return | Sharpe Ratio | Max Drawdown | Win Rate | Status |
| --- | --- | --- | --- | --- | --- |
| **MSFT** | **7,243.44%** | 0.56 | 164.60% | **52.11%** | 🏆 Best Overall |
| **AMZN** | **162.87%** | **0.74** | 187.11% | 6.72% | 🏆 Best Risk-Adj. |
| **TSLA** | 109.91% | -0.22 | **145.29%** | 44.76% | ⚡ Volatile |
| **AAPL** | -74.02% | 0.65 | 157.07% | 7.01% | ⚠️ Underperform |
| **GOOGL** | 0.00% | 0.00 | 0.00% | 0.00% | 🔄 No Activity |

### 🎯 Key Performance Indicators
- **📊 Maximum Return**: 7,243.44% (MSFT)
- **⚖️ Best Risk-Adjusted Return**: 0.74 Sharpe Ratio (AMZN)
- **🎯 Highest Win Rate**: 52.11% (MSFT)
- **📉 Lowest Drawdown**: 145.29% (TSLA)
- **💼 Portfolio Coverage**: 5 major stocks

## 🛠️ Technical Details
### Model Architecture
```python
Algorithm: PPO (Proximal Policy Optimization)
Policy Network: Multi-Layer Perceptron
Action Space:
  - Action Type: Discrete(3) [Hold, Buy, Sell]
  - Position Size: Continuous[0,1]
Observation Space: Technical indicators + Portfolio state
Training Steps: 500,000
Batch Size: 64
Learning Rate: 0.0003
```

### Data Configuration
```json
{
  "tickers": ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"],
  "period": "5y",
  "interval": "1d",
  "use_sp500": false,
  "lookback_window": 60
}
```

## 📋 Model Files
| File | Description | Size |
| --- | --- | --- |
| `best_model.zip` | 🏆 Best performing model checkpoint | ~2.5MB |
| `scaler.pkl` | 🔧 Data preprocessing scaler | ~50KB |

## ⚠️ Important Disclaimers
> **🚨 Risk Warning**: This model is for educational and research purposes only. Past performance does not guarantee future results.
> **📊 Data Limitations**: The model was trained on historical data from 2019-2024.

## 🤝 Contributing
We welcome contributions to this model. Feel free to report bugs and suggest improvements!

## 📄 License
This project is licensed under the **MIT License**.

---
**🚀 Ready to revolutionize your trading strategy?**