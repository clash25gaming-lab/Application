import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="Stock Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Yahoo Finance Stock Dashboard")

st.write("Enter any Yahoo Finance ticker.")

st.sidebar.header("Settings")

ticker = st.sidebar.text_input(
    "Ticker",
    value="RELIANCE.NS"
).upper()

period = st.sidebar.selectbox(
    "Time Period",
    (
        "1mo",
        "3mo",
        "6mo",
        "1y",
        "2y",
        "5y",
        "10y",
        "max"
    )
)

if st.sidebar.button("Fetch Data"):

    try:

        data = yf.download(
            ticker,
            period=period,
            auto_adjust=True,
            progress=False,
            threads=False
        )

        if data.empty:
            st.error("No data found. Please check the ticker symbol.")
            st.stop()

        # Handle MultiIndex columns if present
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        required = ["Open", "High", "Low", "Close"]

        for col in required:
            if col not in data.columns:
                st.error(f"'{col}' column not found.")
                st.stop()

        latest_price = data["Close"].iloc[-1]
        highest_price = data["High"].max()
        lowest_price = data["Low"].min()

        # Convert safely to scalar
        latest_price = latest_price.item() if hasattr(latest_price, "item") else latest_price
        highest_price = highest_price.item() if hasattr(highest_price, "item") else highest_price
        lowest_price = lowest_price.item() if hasattr(lowest_price, "item") else lowest_price

        c1, c2, c3 = st.columns(3)

        c1.metric("Latest Price", f"{latest_price:.2f}")
        c2.metric("Highest", f"{highest_price:.2f}")
        c3.metric("Lowest", f"{lowest_price:.2f}")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["Close"],
                mode="lines",
                name="Close",
                line=dict(width=2)
            )
        )

        fig.update_layout(
            title=f"{ticker} Closing Price",
            xaxis_title="Date",
            yaxis_title="Price",
            hovermode="x unified",
            template="plotly_white",
            height=600
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Historical Data")
        st.dataframe(data)

    except Exception as e:
        st.error("An error occurred while fetching data.")
        st.exception(e)
