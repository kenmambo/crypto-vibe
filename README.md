# 🚀 Crypto Vibe: Sentiment & Price Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)
[![Polars](https://img.shields.io/badge/Processed%20by-Polars-orange.svg)](https://pola.rs/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🌟 Overview
**Crypto Vibe** is a high-performance, real-time dashboard that tracks the pulse of the crypto market. Built with **Polars** for lightning-fast data processing and **Streamlit** for a sleek, reactive UI, it visualizes the relationship between Bitcoin/Ethereum prices and social sentiment.

---

## ✨ Features
- **🔥 Real-Time Prices**: Live BTC & ETH data directly from the CoinGecko API.
- **🧠 Vibe Engine**: Automated sentiment analysis using `vaderSentiment`.
- **⚡ Polars Powered**: Rolling averages and data joins handled by the world's fastest DataFrame library.
- **📊 Dual-Axis Charts**: Beautiful Plotly visualizations showing Price vs. Rolling Sentiment.
- **🔄 Live Updates**: In-place dashboard refreshing every 30 seconds—no full page reloads!

---

## 🛠️ Tech Stack
| Technology | Role |
| :--- | :--- |
| [**Polars**](https://pola.rs/) | Data Manipulation & Rolling Analytics |
| [**Streamlit**](https://streamlit.io/) | Reactive Frontend & Dashboarding |
| [**Plotly**](https://plotly.com/) | Interactive Financial Charts |
| [**VADER**](https://github.com/cjhutto/vaderSentiment) | Sentiment Analysis Engine |
| [**uv**](https://github.com/astral-sh/uv) | Python Package & Project Management |

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/crypto-vibe.git
cd crypto-vibe
```

### 2. Run the Dashboard
Using `uv` for a seamless experience:
```bash
uv run streamlit run main.py
```

---

## 📸 Dashboard Preview
- **Bitcoin (BTC)**: Real-time USD price with live deltas.
- **Ethereum (ETH)**: Real-time USD price with live deltas.
- **Market Vibe**: A "Bullish" 🐂 or "Bearish" 🐻 indicator based on rolling sentiment scores.

---

## 🛡️ License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

*Built with ❤️ and Polars.*
