import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.set_page_config(
    page_title="Stock Price Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Yahoo Finance Stock Dashboard")

st.write("Enter any Yahoo Finance ticker.")

st.info(
    """
Examples

• Reliance → RELIANCE.NS
• TCS → TCS.NS
• Infosys → INFY.NS
• Apple → AAPL
• Microsoft → MSFT
"""
)

ticker = st.text_input("Ticker", "RELIANCE.NS")

period = st.selectbox(
    "Select Time Period",
    [
        "1mo",
        "3mo",
        "6mo",
        "1y",
        "2y",
        "5y",
        "10y",
        "max"
    ]
)

if st.button("Fetch Data"):

    data = yf.download(
        ticker,
        period=period,
        progress=False,
        auto_adjust=True
    )

    if data.empty:
        st.error("No data found. Please check the ticker.")
    else:

        latest_price = float(data["Close"].iloc[-1])
        highest = float(data["High"].max())
        lowest = float(data["Low"].min())

        c1, c2, c3 = st.columns(3)

        c1.metric("Latest Price", f"{latest_price:.2f}")
        c2.metric("Highest", f"{highest:.2f}")
        c3.metric("Lowest", f"{lowest:.2f}")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["Close"],
                mode="lines",
                name="Close Price"
            )
        )

        fig.update_layout(
            title=f"{ticker} Closing Price",
            xaxis_title="Date",
            yaxis_title="Price",
            hovermode="x unified",
            height=600
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Data")

        st.dataframe(data)
