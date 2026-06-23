"""
Stock Market Dashboard
A simple interactive dashboard built with Streamlit + yfinance + plotly.

Run with:
    streamlit run app.py
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import date, timedelta

# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(page_title="Stock Market Dashboard", layout="wide")
st.title("📈 Stock Market Dashboard")

# ----------------------------
# Sidebar — user inputs
# ----------------------------
st.sidebar.header("Settings")

ticker = st.sidebar.text_input("Enter stock ticker (e.g. AAPL, TSLA, MSFT)", value="AAPL").upper()

today = date.today()
default_start = today - timedelta(days=365)

start_date = st.sidebar.date_input("Start date", value=default_start)
end_date = st.sidebar.date_input("End date", value=today)

chart_type = st.sidebar.radio("Chart type", ["Candlestick", "Line"])

show_ma = st.sidebar.checkbox("Show moving averages (20 & 50 day)", value=True)

st.sidebar.markdown("---")
compare_tickers = st.sidebar.text_input(
    "Compare with other tickers (comma separated, optional)", value=""
)

# ----------------------------
# Helper functions
# ----------------------------
@st.cache_data(ttl=300)  # cache for 5 minutes so we don't hit the API too often
def load_data(symbol, start, end):
    df = yf.download(symbol, start=start, end=end)

    # Newer yfinance versions return MultiIndex columns (e.g. ('Close', 'AAPL'))
    # even for a single ticker. Flatten to plain column names so the rest
    # of the app can treat each column as a simple Series.
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.reset_index(inplace=True)
    return df


@st.cache_data(ttl=300)
def load_info(symbol):
    try:
        return yf.Ticker(symbol).info
    except Exception:
        return {}


# ----------------------------
# Main content
# ----------------------------
if not ticker:
    st.info("Enter a ticker symbol in the sidebar to get started.")
    st.stop()

data = load_data(ticker, start_date, end_date)

if data.empty:
    st.error(f"No data found for '{ticker}'. Check the ticker symbol and date range.")
    st.stop()

info = load_info(ticker)

# --- Top metrics row ---
latest_close = float(data["Close"].iloc[-1])
prev_close = float(data["Close"].iloc[-2]) if len(data) > 1 else latest_close
change = latest_close - prev_close
pct_change = (change / prev_close) * 100 if prev_close else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric(
    label=f"{ticker} Price",
    value=f"${latest_close:,.2f}",
    delta=f"{change:,.2f} ({pct_change:.2f}%)",
)
col2.metric("Day High", f"${float(data['High'].iloc[-1]):,.2f}")
col3.metric("Day Low", f"${float(data['Low'].iloc[-1]):,.2f}")
col4.metric("Volume", f"{int(data['Volume'].iloc[-1]):,}")

company_name = info.get("longName", ticker)
st.subheader(f"{company_name} ({ticker})")

# --- Price chart ---
fig = go.Figure()

if chart_type == "Candlestick":
    fig.add_trace(
        go.Candlestick(
            x=data["Date"],
            open=data["Open"],
            high=data["High"],
            low=data["Low"],
            close=data["Close"],
            name=ticker,
        )
    )
else:
    fig.add_trace(
        go.Scatter(x=data["Date"], y=data["Close"], mode="lines", name=ticker)
    )

if show_ma:
    data["MA20"] = data["Close"].rolling(window=20).mean()
    data["MA50"] = data["Close"].rolling(window=50).mean()
    fig.add_trace(go.Scatter(x=data["Date"], y=data["MA20"], mode="lines", name="MA 20"))
    fig.add_trace(go.Scatter(x=data["Date"], y=data["MA50"], mode="lines", name="MA 50"))

fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Price (USD)",
    xaxis_rangeslider_visible=False,
    height=500,
    margin=dict(l=20, r=20, t=30, b=20),
)

st.plotly_chart(fig, use_container_width=True)

# --- Volume chart ---
vol_fig = go.Figure()
vol_fig.add_trace(go.Bar(x=data["Date"], y=data["Volume"], name="Volume"))
vol_fig.update_layout(height=250, margin=dict(l=20, r=20, t=30, b=20))
st.subheader("Volume")
st.plotly_chart(vol_fig, use_container_width=True)

# --- Comparison chart (optional) ---
if compare_tickers.strip():
    st.subheader("Comparison (normalized % change)")
    symbols = [ticker] + [s.strip().upper() for s in compare_tickers.split(",") if s.strip()]
    comp_fig = go.Figure()

    for sym in symbols:
        df = load_data(sym, start_date, end_date)
        if df.empty:
            st.warning(f"No data for '{sym}', skipping.")
            continue
        normalized = (df["Close"] / df["Close"].iloc[0] - 1) * 100
        comp_fig.add_trace(go.Scatter(x=df["Date"], y=normalized, mode="lines", name=sym))

    comp_fig.update_layout(
        yaxis_title="% change since start date",
        height=400,
        margin=dict(l=20, r=20, t=30, b=20),
    )
    st.plotly_chart(comp_fig, use_container_width=True)

# --- Raw data table ---
with st.expander("View raw data"):
    st.dataframe(data.sort_values("Date", ascending=False), use_container_width=True)

# --- Company info ---
if info:
    with st.expander("Company info"):
        st.write(f"**Sector:** {info.get('sector', 'N/A')}")
        st.write(f"**Industry:** {info.get('industry', 'N/A')}")
        st.write(f"**Market Cap:** {info.get('marketCap', 'N/A'):,}" if info.get("marketCap") else "**Market Cap:** N/A")
        st.write(f"**Summary:** {info.get('longBusinessSummary', 'N/A')}")