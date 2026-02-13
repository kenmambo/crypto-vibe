import streamlit as st
import numpy as np  # Explicitly import numpy to avoid potential circular dependency issues in plotly/polars
import polars as pl
import httpx
import time
from datetime import datetime
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import random

# Initialize VADER sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

# Mock headlines for sentiment simulation
MOCK_HEADLINES = [
    "Bitcoin hits new all-time high as institutional interest surges!",
    "Ethereum network upgrade successfully implemented, reducing fees.",
    "Regulatory concerns weigh on crypto markets today.",
    "New DeFi protocol on Ethereum attracts $1B in TVL.",
    "Bitcoin hash rate reaches record levels, securing the network.",
    "Analysts predict a bearish trend for major cryptocurrencies.",
    "Major retailer starts accepting Bitcoin for payments.",
    "Ethereum whale moves 50,000 ETH to exchange, sparking sell-off fears.",
    "Positive sentiment grows as crypto adoption expands in emerging markets.",
    "Market volatility increases ahead of Fed meeting."
]

def fetch_crypto_prices():
    """Fetch real-time BTC and ETH prices from CoinGecko."""
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
    try:
        response = httpx.get(url)
        response.raise_for_status()
        data = response.json()
        return {
            "BTC": data["bitcoin"]["usd"],
            "ETH": data["ethereum"]["usd"],
            "timestamp": datetime.now()
        }
    except Exception as e:
        st.error(f"Error fetching prices: {e}")
        return None

def get_mock_sentiment():
    """Generate a mock sentiment score based on random headlines."""
    headline = random.choice(MOCK_HEADLINES)
    vs = analyzer.polarity_scores(headline)
    # Return the compound score which ranges from -1 to 1
    return vs['compound']

def process_data(history_df, new_data):
    """
    Process data using Polars:
    - Add new data point
    - Calculate rolling average of sentiment
    """
    # Convert new data to Polars DataFrame
    new_row = pl.DataFrame({
        "timestamp": [new_data["timestamp"]],
        "btc_price": [new_data["BTC"]],
        "eth_price": [new_data["ETH"]],
        "sentiment": [new_data["sentiment"]]
    })
    
    # Concatenate with history
    if history_df is None:
        df = new_row
    else:
        # history_df might have the 'rolling_sentiment' column from previous iteration
        # We only want to concatenate the raw data columns
        raw_cols = ["timestamp", "btc_price", "eth_price", "sentiment"]
        df = pl.concat([history_df.select(raw_cols), new_row])
    
    # Perform rolling average of sentiment (window of 5 periods)
    df = df.with_columns([
        pl.col("sentiment").rolling_mean(window_size=5).alias("rolling_sentiment")
    ])
    
    return df

def create_dashboard():
    st.set_page_config(page_title="Crypto Sentiment & Price Dashboard", layout="wide")
    st.title("🚀 Crypto Sentiment & Price Dashboard")
    st.markdown("Real-time BTC/ETH tracking with Polars-powered sentiment analysis.")

    # Initialize session state for history
    if "history" not in st.session_state:
        st.session_state.history = None

    # Containers for live updates
    metric_container = st.empty()
    chart_container = st.empty()

    # Live update loop
    while True:
        data = fetch_crypto_prices()
        if data:
            data["sentiment"] = get_mock_sentiment()
            st.session_state.history = process_data(st.session_state.history, data)
            df = st.session_state.history

            # 1. UI: Metrics
            with metric_container.container():
                col1, col2, col3 = st.columns(3)
                
                # Get latest values
                latest = df.tail(1).to_dicts()[0]
                prev = df.tail(2).head(1).to_dicts()[0] if len(df) > 1 else latest
                
                btc_delta = latest["btc_price"] - prev["btc_price"]
                eth_delta = latest["eth_price"] - prev["eth_price"]
                
                sentiment_val = latest["rolling_sentiment"] if latest["rolling_sentiment"] is not None else latest["sentiment"]
                vibe = "🐂 Bullish" if sentiment_val > 0.05 else "🐻 Bearish" if sentiment_val < -0.05 else "😐 Neutral"
                
                col1.metric("Bitcoin (BTC)", f"${latest['btc_price']:,}", f"{btc_delta:,.2f}")
                col2.metric("Ethereum (ETH)", f"${latest['eth_price']:,}", f"{eth_delta:,.2f}")
                col3.metric("Market Vibe", vibe, f"{sentiment_val:.2f} (Rolling)")

            # 2. UI: Dual-axis Chart
            with chart_container.container():
                # Create plotly figure
                fig = make_subplots(specs=[[{"secondary_y": True}]])

                # Add BTC Price
                fig.add_trace(
                    go.Scatter(x=df["timestamp"], y=df["btc_price"], name="BTC Price (USD)", line=dict(color="#F7931A")),
                    secondary_y=False,
                )

                # Add Rolling Sentiment
                fig.add_trace(
                    go.Scatter(x=df["timestamp"], y=df["rolling_sentiment"], name="Rolling Sentiment", line=dict(color="#00FFA3", dash='dot')),
                    secondary_y=True,
                )

                fig.update_layout(
                    title_text="BTC Price vs. Social Sentiment",
                    template="plotly_dark",
                    xaxis_title="Time",
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
                )

                fig.update_yaxes(title_text="Price (USD)", secondary_y=False)
                fig.update_yaxes(title_text="Sentiment Score", secondary_y=True, range=[-1, 1])

                st.plotly_chart(fig)

        # Wait for 30 seconds
        time.sleep(30)
        # st.rerun() # In a while loop with st.empty, we don't necessarily need st.rerun() if we just update containers, 
        # but for the loop to continue and update the UI correctly in Streamlit, 
        # usually we use st.empty or a loop that triggers a rerun.
        # However, the requirement is "without a full page reload" using st.empty().
        # Streamlit's architecture usually handles container updates well within a loop.

if __name__ == "__main__":
    create_dashboard()
