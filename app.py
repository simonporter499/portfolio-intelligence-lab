import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="📊 AI-Assisted Portfolio Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ----------------- TOP BRAND BAR -----------------
st.markdown(
    """
    <div id="top-brand-bar">
        <div class="brand-main">
            <div class="brand-icon">📈</div>
            <div>
                <div class="brand-title">Portfolio Intelligence Lab</div>
                <div class="brand-subtitle">
                    Scenario analysis and risk in one view.
                </div>
            </div>
        </div>
        <div class="brand-badge">v2</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --------------- GLOBAL DARK THEME (CSS) ---------------
DASHBOARD_CSS = """
<style>
:root {
    --bg-color: #050509;
    --card-bg: #050509;

    --text-main: #FFFFFF;
    --text-muted: #A3A3A3;

    --accent-blue: #1E6CFF;
    --accent-blue-soft: #4DA4FF;
    --accent-red: #FF4B5C;
    --border-subtle: rgba(255,255,255,0.06);

    /* override Streamlit theme primary so radios/sliders stop being red */
    --primary-color: #1E6CFF;
}

/* ------------------------------------------------ */
/* SIDEBAR                                          */
/* ------------------------------------------------ */
[data-testid="stSidebar"] {
    background-color: #050509 !important;
    border-right: 1px solid var(--border-subtle);
    padding: 1.2rem 1.4rem !important;
}
[data-testid="stSidebar"] * {
    color: var(--text-main);
}

/* Make sidebar permanent: hide collapse control */
[data-testid="collapsedControl"] {
    display: none !important;
}

/* ------------------------------------------------ */
/* FIX MULTISELECT TAG COLORS (remove red chips)    */
/* ------------------------------------------------ */

[data-baseweb="tag"] {
    background-color: rgba(30,108,255,0.18) !important;   /* soft blue glass */
    border-radius: 12px !important;
    border: 1px solid rgba(30,108,255,0.35) !important;
    color: #FFFFFF !important;
    padding: 4px 8px !important;
    font-weight: 500 !important;
}

/* Tag text */
[data-baseweb="tag"] span {
    color: #FFFFFF !important;
}

/* Close (X) icon on tag */
[data-baseweb="tag"] svg {
    fill: rgba(255,255,255,0.85) !important;
}

/* Hover effect */
[data-baseweb="tag"]:hover {
    background-color: rgba(30,108,255,0.32) !important;
    border-color: rgba(30,108,255,0.65) !important;
}

/* ------------------------------------------------ */
/* FIX: Streamlit's top header bar overlap          */
/* ------------------------------------------------ */
header[data-testid="stHeader"] {
    height: 3.5rem !important;
    background-color: #050509 !important;
}

/* Push all content further down so the banner is not hidden */
.block-container {
    padding-top: 5.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* ------------------------------------------------ */
/* GLOBAL BACKGROUND – match chart background       */
/* ------------------------------------------------ */
html, body,
[data-testid="stAppViewContainer"],
.main,
.block-container {
    background-color: var(--bg-color) !important;
}

/* ------------------------------------------------ */
/* TOP BRAND BANNER                                 */
/* ------------------------------------------------ */
#top-brand-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: radial-gradient(circle at top left, rgba(30,108,255,0.25), transparent 55%),
                linear-gradient(135deg, #0A0B11, #050509);
    border-radius: 18px;
    border: 1px solid var(--border-subtle);
    padding: 1.1rem 1.4rem;
    margin-bottom: 1.6rem;
    box-shadow: 0 18px 45px rgba(0,0,0,0.55);
}

#top-brand-bar .brand-main {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

#top-brand-bar .brand-icon {
    font-size: 1.9rem;
    display: flex;
    align-items: center;
    justify-content: center;
}

#top-brand-bar .brand-title {
    font-size: 1.35rem;
    font-weight: 600;
    color: var(--text-main);
}

#top-brand-bar .brand-subtitle {
    font-size: 0.9rem;
    color: var(--text-muted);
    margin-top: 0.1rem;
}

#top-brand-bar .brand-badge {
    font-size: 0.8rem;
    padding: 0.25rem 0.7rem;
    border-radius: 999px;
    border: 1px solid rgba(255,255,255,0.25);
    color: var(--accent-blue-soft);
    background: rgba(15, 23, 42, 0.8);
}

/* ------------------------------------------------ */
/* SIDEBAR                                          */
/* ------------------------------------------------ */
[data-testid="stSidebar"] {
    background-color: #050509 !important;
    border-right: 1px solid var(--border-subtle);
    padding: 1.2rem 1.4rem !important;
}
[data-testid="stSidebar"] * {
    color: var(--text-main);
}

/* ------------------------------------------------ */
/* TEXT STYLING                                     */
/* ------------------------------------------------ */
h1, h2, h3, h4, h5, h6 {
    color: var(--text-main);
}

body, .stMarkdown, .stText, label, p, span {
    color: var(--text-main);
}

small, .markdown-text-container p {
    color: var(--text-muted);
}

/* ------------------------------------------------ */
/* METRICS / CARDS – raised glossy tiles            */
/* ------------------------------------------------ */
div[data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at top left, rgba(30,108,255,0.16), transparent 58%),
        linear-gradient(145deg, #0C0F18, #050509);
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.06);
    padding: 0.9rem 1.15rem;
    box-shadow:
        0 20px 45px rgba(0,0,0,0.80),
        0 0 0 1px rgba(255,255,255,0.015);
}

div[data-testid="stMetric"]::before {
    content: "";
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at top left, rgba(255,255,255,0.10), transparent 65%);
    opacity: 0.25;
    pointer-events: none;
}

div[data-testid="stMetric"] > div {
    background: transparent;
}

/* Dataframes / tables                              */
div[data-testid="stDataFrame"],
div[data-testid="stTable"] {
    background-color: var(--card-bg);
    border-radius: 16px;
    border: 1px solid var(--border-subtle);
    padding: 0;
    overflow: hidden;
    box-shadow: 0 12px 35px rgba(0,0,0,0.45);
}

div[data-testid="stDataFrame"] table,
div[data-testid="stTable"] table {
    width: 100%;
    border-collapse: collapse;
    background-color: var(--card-bg);
}

div[data-testid="stDataFrame"] thead tr th,
div[data-testid="stTable"] thead tr th {
    background-color: #151822;
    color: var(--text-main);
    font-weight: 500;
    border-bottom: 1px solid rgba(255,255,255,0.08);
}

div[data-testid="stDataFrame"] tbody tr td,
div[data-testid="stTable"] tbody tr td {
    border-top: 1px solid rgba(255,255,255,0.06);
    color: var(--text-main);
}

div[data-testid="stDataFrame"] tbody tr:hover,
div[data-testid="stTable"] tbody tr:hover {
    background-color: rgba(255,255,255,0.02);
}

/* ------------------------------------------------ */
/* BUTTONS                                          */
/* ------------------------------------------------ */
.stButton > button {
    background-color: var(--accent-blue);
    color: #FFFFFF;
    border-radius: 999px;
    border: none;
    padding: 0.4rem 1.1rem;
    font-weight: 500;
}
.stButton > button:hover {
    background-color: #2A7BFF;
}

/* ------------------------------------------------ */
/* INPUT FIELDS                                     */
/* ------------------------------------------------ */
.stTextInput input,
.stNumberInput input,
textarea,
input,
select {
    background-color: #050509 !important;
    color: var(--text-main) !important;
    border-radius: 10px !important;
    border: 1px solid var(--border-subtle) !important;
}

div[data-baseweb="select"] > div {
    background-color: #050509;
    color: var(--text-main);
    border-radius: 10px;
    border: 1px solid var(--border-subtle);
}

/* Use blue accent for basic native controls */
input[type="radio"],
input[type="checkbox"],
input[type="range"] {
    accent-color: var(--accent-blue);
}

/* ------------------------------------------------ */
/* RADIO – make dots match theme (no red)           */
/* ------------------------------------------------ */
.stRadio [data-baseweb="radio"] > div:first-child {
    /* outer circle */
    border-color: var(--accent-blue) !important;
}
.stRadio [data-baseweb="radio"] > div:first-child > div {
    /* inner dot when selected */
    background-color: var(--accent-blue) !important;
}

/* ------------------------------------------------ */
/* SLIDERS – thumb and active track blue            */
/* ------------------------------------------------ */
[data-testid="stSlider"] [role="slider"] {
    background-color: var(--accent-blue) !important;
}

/* left (active) track */
[data-testid="stSlider"] div[data-baseweb="slider"] > div > div:nth-child(1) {
    background: var(--accent-blue) !important;
}

/* ------------------------------------------------ */
/* TABS – minimal line tabs                         */
/* ------------------------------------------------ */
div[data-testid="stTabs"] {
    margin-bottom: 1.4rem;
}

div[data-testid="stTabs"] > div:first-child {
    border-bottom: 1px solid var(--border-subtle);
    padding-bottom: 0.25rem;
}

button[role="tab"] {
    background: transparent;
    color: var(--text-muted);
    border-radius: 0;
    padding: 0.4rem 0.9rem 0.55rem;
    border: none;
    font-size: 0.95rem;
    font-weight: 500;
    cursor: pointer;
}

button[role="tab"]:hover {
    color: var(--text-main);
}

button[role="tab"][aria-selected="true"] {
    color: var(--text-main);
}

div[data-testid="stTabs"] div[data-baseweb="tab-highlight"] {
    background-color: var(--accent-blue) !important;
    height: 2px !important;
    bottom: 0 !important;
    box-shadow: 0 0 10px rgba(30,108,255,0.65);
}

button[role="tab"]:focus {
    outline: none !important;
    box-shadow: none !important;
}

/* ------------------------------------------------ */
/* FROSTED GLASS SIDEBAR PANEL                      */
/* ------------------------------------------------ */
.sidebar-panel {
    background: radial-gradient(circle at top left, rgba(30,108,255,0.18), transparent 55%),
                linear-gradient(145deg, rgba(10,12,22,0.96), rgba(5,5,9,0.98));
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.12);
    padding: 1.2rem 1.25rem 1.4rem 1.25rem;
    box-shadow:
        0 22px 45px rgba(0,0,0,0.75),
        0 0 0 1px rgba(255,255,255,0.02);
    backdrop-filter: blur(14px);
}

/* Top title row */
.sidebar-title-row {
    display: flex;
    align-items: center;
    gap: 0.45rem;
    margin-bottom: 0.25rem;
}

.sidebar-title-icon {
    font-size: 1.1rem;
}

.sidebar-title-text {
    font-size: 1.1rem;
    font-weight: 600;
    letter-spacing: 0.01em;
}

/* Small description under title */
.sidebar-subtext {
    font-size: 0.8rem;
    color: rgba(255,255,255,0.65);
    margin: 0 0 0.8rem 0;
}

/* Slightly smaller labels to feel “pro mode” */
.sidebar-panel label {
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    color: rgba(255,255,255,0.85) !important;
}

/* ------------------------------------------------ */
/* EXPANDER "BUBBLES" INSIDE SIDEBAR                */
/* ------------------------------------------------ */
.sidebar-panel [data-testid="stExpander"] {
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.12);
    background:
        radial-gradient(circle at top left, rgba(30,108,255,0.18), transparent 65%),
        linear-gradient(145deg, #101322, #050509);
    box-shadow:
        0 18px 35px rgba(0,0,0,0.75),
        0 0 0 1px rgba(255,255,255,0.02);
    margin-top: 1rem;       /* 👈 NEW: adds gap under Control Panel */
    margin-bottom: 0.75rem;
}


/* extra space between Control Panel text and first bubble */
.sidebar-panel [data-testid="stExpander"]:first-of-type {
    margin-top: 1rem;
}

/* Expander header text */
.sidebar-panel [data-testid="stExpander"] > details > summary {
    font-size: 0.9rem;
    font-weight: 600;
}

/* Tighten spacing between widgets inside bubbles */
.sidebar-panel .stTextInput,
.sidebar-panel .stSelectbox,
.sidebar-panel .stNumberInput,
.sidebar-panel .stRadio,
.sidebar-panel .stFileUploader,
.sidebar-panel .stSlider {
    margin-bottom: 0.55rem;
}

/* RADIO – match site theme (blue) */
.stRadio [data-baseweb="radio"] > label > div:first-child {
    border-color: var(--accent-blue) !important;  /* outer circle */
}

.stRadio [data-baseweb="radio"] > label > div:first-child > div {
    background-color: var(--accent-blue) !important;  /* filled dot */
}

.stRadio label span {
    color: var(--text-main) !important;
}

/* SLIDERS – thumb + active track blue */
[data-testid="stSlider"] [role="slider"] {
    background-color: var(--accent-blue) !important;   /* thumb */
}
[data-testid="stSlider"] [data-baseweb="slider"] > div > div:nth-child(1) {
    background-color: var(--accent-blue) !important;
}

/* ------------------------------------------------ */
/* HARD OVERRIDE: replace Streamlit default pink    */
/* (rgb(246, 51, 102)) with our blue everywhere     */
/* ------------------------------------------------ */
*[style*="rgb(246, 51, 102)"] {
    background-color: var(--accent-blue) !important;
    border-color: var(--accent-blue) !important;
    color: var(--accent-blue) !important;
}

</style>
"""

st.markdown(DASHBOARD_CSS, unsafe_allow_html=True)

# ----------------- SIDEBAR (CONTROL PANEL) -----------------
with st.sidebar:
    # Open frosted panel
    st.markdown(
        """
        <div class="sidebar-panel">
            <div class="sidebar-title-row">
                <span class="sidebar-title-icon">⚙️</span>
                <span class="sidebar-title-text">Control Panel</span>
            </div>
            <p class="sidebar-subtext">
                Adjust inputs and rerun the analysis in real time.
            </p>
        """,
        unsafe_allow_html=True,
    )

    # spacer between Control Panel card and first bubble
    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

    # ---- Portfolio Settings (Bubble + Dropdown) ----
    with st.expander("Portfolio Settings", expanded=False):

        tickers_input = st.text_input(
            "Ticker symbols (comma-separated)",
            value="AAPL, MSFT",
            help="Used if no CSV is uploaded. Example: AAPL, MSFT, TSLA",
        )

        period = st.selectbox(
            "Historical period",
            ["1mo", "3mo", "6mo", "1y", "3y", "5y", "10y", "max"],
            index=3,
        )

        interval = st.selectbox(
            "Data frequency",
            ["1d", "1wk", "1mo"],
            index=0,
        )

        allocation_mode = st.selectbox(
            "Portfolio input mode",
            ["Weights (%)", "Holdings (shares)"],
            index=0,
        )


        uploaded_portfolio = st.file_uploader(
            "Upload portfolio CSV (optional)",
            type=["csv"],
            help=(
                "Weights mode CSV: columns Ticker,Weight\n"
                "Holdings mode CSV: columns Ticker,Shares"
            ),
        )

    # ---- Benchmark Settings (Bubble + Dropdown) ----
    with st.expander("Benchmark Settings", expanded=False):
        benchmark_choice = st.selectbox(
            "Choose benchmark",
            [
                "S&P 500 (^GSPC)",
                "Nasdaq 100 (QQQ)",
                "OMXS30 (^OMX)",
                "Custom...",
            ],
            index=0,
        )

        benchmark_map = {
            "S&P 500 (^GSPC)": "^GSPC",
            "Nasdaq 100 (QQQ)": "QQQ",
            "OMXS30 (^OMX)": "^OMX",
        }

        if benchmark_choice == "Custom...":
            benchmark_ticker = st.text_input(
                "Custom benchmark ticker",
                value="^GSPC",
                help="Enter any valid symbol (e.g., ^GSPC, SPY, QQQ, etc.)",
            )
        else:
            benchmark_ticker = benchmark_map[benchmark_choice]

        risk_free_rate = st.number_input(
            "Risk-free rate (annual, %)",
            value=3.0,
            step=0.25,
        )

    # ---- Monte Carlo Settings (Bubble + Dropdown) ----
    with st.expander("Monte Carlo Settings", expanded=False):
        initial_investment = st.number_input(
            "Initial investment",
            value=10000.0,
            step=500.0,
        )

        years_to_simulate = st.slider(
            "Years to simulate",
            min_value=1,
            max_value=10,
            value=5,
        )

        num_simulations = st.slider(
            "Number of simulations",
            min_value=100,
            max_value=5000,
            value=1000,
            step=100,
        )

    # Close frosted panel div
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------- PARSE TICKERS / CSV -----------------
uploaded_portfolio_df = None

if uploaded_portfolio is not None:
    try:
        uploaded_portfolio_df = pd.read_csv(uploaded_portfolio)

        if "Ticker" not in uploaded_portfolio_df.columns:
            st.error("CSV must contain a 'Ticker' column.")
            st.stop()

        uploaded_portfolio_df["Ticker"] = (
            uploaded_portfolio_df["Ticker"].astype(str).str.upper().str.strip()
        )

        tickers = uploaded_portfolio_df["Ticker"].tolist()

    except Exception as e:
        st.error(f"Could not read CSV file: {e}")
        st.stop()
else:
    tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()]

if not tickers:
    st.error("Please enter at least one valid ticker symbol in the sidebar.")
    st.stop()

# ----------------- DOWNLOAD DATA -----------------
@st.cache_data(show_spinner=True)
def download_data(tickers, period, interval):
    data = yf.download(
        tickers=tickers,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False,
    )
    return data


data = download_data(tickers, period, interval)

if data.empty:
    st.error(
        "No price data found for the selected tickers/period. "
        "Try different symbols or period."
    )
    st.stop()

if isinstance(data.columns, pd.MultiIndex):
    prices = data["Close"]
else:
    prices = data["Close"].to_frame()

prices = prices.dropna(how="all", axis=0)
prices = prices.loc[:, prices.notna().any(axis=0)]

# -------- DATA VALIDATION: FILTER OUT BAD TICKERS --------
available_tickers = [t for t in tickers if t in prices.columns]
missing_tickers = [t for t in tickers if t not in prices.columns]

if missing_tickers:
    st.warning(
        "The following tickers had no usable price data and will be excluded: "
        + ", ".join(missing_tickers)
    )

if not available_tickers:
    st.error(
        "None of the entered tickers returned price data. "
        "Please check the symbols and try again."
    )
    st.stop()

tickers = available_tickers
prices = prices[tickers]

if uploaded_portfolio_df is not None:
    uploaded_portfolio_df = uploaded_portfolio_df[
        uploaded_portfolio_df["Ticker"].isin(tickers)
    ]

# ----------------- RETURNS & PORTFOLIO SERIES -----------------
returns = prices.pct_change().dropna(how="all")
returns = returns[tickers]

# ----------------- PORTFOLIO ALLOCATION (CLEAN) -----------------
st.subheader("🎯 Portfolio Allocation")

if allocation_mode == "Weights (%)":
    default_weight = 1 / len(tickers)

    if uploaded_portfolio_df is not None and "Weight" in uploaded_portfolio_df.columns:
        merged = pd.DataFrame({"Ticker": tickers}).merge(
            uploaded_portfolio_df[["Ticker", "Weight"]],
            on="Ticker",
            how="left",
        )
        merged["Weight"] = merged["Weight"].fillna(default_weight)
        weights_df = merged
    else:
        weights_df = pd.DataFrame(
            {
                "Ticker": tickers,
                "Weight": [default_weight] * len(tickers),
            }
        )

    st.write(
        "Adjust the weights so they roughly sum to 1. "
        "If they don't, the app will normalize them automatically."
    )

    # Single, clean control: one editor inside one expander
    with st.expander("Edit portfolio weights", expanded=False):
        weights_df = st.data_editor(
            weights_df,
            num_rows="fixed",
            disabled=["Ticker"],
            use_container_width=True,
        )

    weights = weights_df["Weight"].values.astype(float)

    if weights.sum() == 0:
        st.error("All weights are zero. Please set at least one positive weight.")
        st.stop()

    # Normalize in the background (not shown as a second table)
    weights = weights / weights.sum()

    # Portfolio series from weights
    portfolio_returns = returns.dot(weights)
    portfolio_value_series = initial_investment * (1 + portfolio_returns).cumprod()
    portfolio_cum_returns = portfolio_value_series / initial_investment - 1

else:
    default_shares = 10.0

    if uploaded_portfolio_df is not None and "Shares" in uploaded_portfolio_df.columns:
        merged = pd.DataFrame({"Ticker": tickers}).merge(
            uploaded_portfolio_df[["Ticker", "Shares"]],
            on="Ticker",
            how="left",
        )
        merged["Shares"] = merged["Shares"].fillna(default_shares)
        holdings_df = merged
    else:
        holdings_df = pd.DataFrame(
            {
                "Ticker": tickers,
                "Shares": [default_shares] * len(tickers),
            }
        )

    st.write("Enter the number of shares you hold for each ticker:")

    with st.expander("Edit holdings (shares)", expanded=False):
        holdings_df = st.data_editor(
            holdings_df,
            num_rows="fixed",
            disabled=["Ticker"],
            use_container_width=True,
        )

    shares = holdings_df["Shares"].values.astype(float)

    if np.all(shares == 0):
        st.error("All share positions are zero. Please enter at least one non-zero position.")
        st.stop()

    # Portfolio series from holdings
    portfolio_value_series = (prices[tickers] * shares).sum(axis=1)
    portfolio_returns = portfolio_value_series.pct_change().dropna()
    portfolio_cum_returns = portfolio_value_series / portfolio_value_series.iloc[0] - 1

# ----------------- RISK-FREE & ANNUALIZATION -----------------
ann_factor = 252 if interval == "1d" else (52 if interval == "1wk" else 12)

rf_annual = risk_free_rate / 100
rf_daily = (1 + rf_annual) ** (1 / ann_factor) - 1

# ----------------- HELPER FUNCTIONS -----------------
def annualized_return(daily_ret: pd.Series, ann_factor: int) -> float:
    mean_daily = daily_ret.mean()
    return (1 + mean_daily) ** ann_factor - 1


def annualized_volatility(daily_ret: pd.Series, ann_factor: int) -> float:
    return daily_ret.std() * np.sqrt(ann_factor)


def sharpe_ratio(daily_ret: pd.Series, rf_daily: float, ann_factor: int) -> float:
    ann_ret = annualized_return(daily_ret, ann_factor)
    ann_vol = annualized_volatility(daily_ret, ann_factor)
    if ann_vol == 0:
        return np.nan
    return (ann_ret - rf_annual) / ann_vol


def max_drawdown(cum_returns_series: pd.Series) -> float:
    cumulative = 1 + cum_returns_series
    running_max = cumulative.cummax()
    dd = cumulative / running_max - 1
    return dd.min()

# ----------------- TABS LAYOUT -----------------
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    [
        "📈 Prices & Candles",
        "📊 Portfolio Risk Metrics",
        "📐 Benchmark Comparison",
        "🎲 Monte Carlo Simulation",
        "📌 Portfolio Optimization",
        "👤 About",
    ]
)



# ----------------- TAB 1: PRICES & INTEGRATED CANDLES -----------------
with tab1:
    def make_dark_line_figure(df, yaxis_title):
        fig = go.Figure()
        for col in df.columns:
            fig.add_trace(
                go.Scatter(
                    x=df.index,
                    y=df[col],
                    mode="lines",
                    name=str(col),
                )
            )

        fig.update_layout(
            title="",
            paper_bgcolor="#050509",
            plot_bgcolor="#050509",
            font=dict(color="#FFFFFF", size=12),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="left",
                x=0,
            ),
            margin=dict(l=10, r=10, t=10, b=0),
        )
        fig.update_xaxes(showgrid=False)
        fig.update_yaxes(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.06)",
            title_text=yaxis_title,
        )
        return fig

    st.markdown(
        """
        <div style="margin-bottom: 1.5rem;">
            <h2 style="font-size: 1.9rem; margin-bottom: 0.25rem;">📈 Market & Portfolio Overview</h2>
            <p style="color: #A3A3A3; font-size: 0.95rem; margin: 0;">
                High-level view of your portfolio value and underlying price dynamics.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    latest_value = float(portfolio_value_series.iloc[-1])
    first_value = float(portfolio_value_series.iloc[0])
    total_return_pct = (latest_value / first_value - 1) * 100 if first_value != 0 else 0.0

    if isinstance(portfolio_returns, pd.Series):
        pr = portfolio_returns.dropna()
        last_period_ret_pct = float(pr.iloc[-1] * 100) if not pr.empty else 0.0
    else:
        last_period_ret_pct = 0.0

    col1, col2, col3 = st.columns(3)
    col1.metric("Current Portfolio Value", f"{latest_value:,.0f}")
    col2.metric("Total Return", f"{total_return_pct:.2f} %")
    col3.metric("Last Period Return", f"{last_period_ret_pct:.2f} %")

    st.markdown("---")

    # ---------- PRICE HISTORY / CANDLESTICK IN ONE BLOCK ----------
    st.markdown("### Price History")

    chart_mode = st.selectbox(
        "Chart style",
        ["Indexed line chart (all tickers)", "Candlestick (single ticker)"],
        index=0,
    )

    if chart_mode.startswith("Indexed"):
        # Indexed line chart
        norm_prices = prices / prices.iloc[0] * 100.0
        price_fig = make_dark_line_figure(norm_prices, "Index (100 = start)")
        st.plotly_chart(price_fig, use_container_width=True)
    else:
        # Candlestick mode
        selected_candle_ticker = st.selectbox(
            "Choose ticker for candlestick view",
            options=tickers,
            index=0,
            key="candle_ticker_select",
        )

        ticker = selected_candle_ticker

        if isinstance(data.columns, pd.MultiIndex):
            ohlc = data.loc[:, (["Open", "High", "Low", "Close", "Volume"], ticker)].copy()
            ohlc.columns = ["Open", "High", "Low", "Close", "Volume"]
        else:
            needed_cols = [c for c in ["Open", "High", "Low", "Close", "Volume"] if c in data.columns]
            ohlc = data[needed_cols].copy()

        ohlc = ohlc.dropna()

        if not ohlc.empty:
            fig = make_subplots(
                rows=2,
                cols=1,
                shared_xaxes=True,
                row_heights=[0.7, 0.3],
                vertical_spacing=0.02,
            )

            fig.add_trace(
                go.Candlestick(
                    x=ohlc.index,
                    open=ohlc["Open"],
                    high=ohlc["High"],
                    low=ohlc["Low"],
                    close=ohlc["Close"],
                    name=ticker,
                    increasing_line_color="#1E6CFF",
                    decreasing_line_color="#FF4B5C",
                    increasing_fillcolor="#1E6CFF",
                    decreasing_fillcolor="#FF4B5C",
                    showlegend=False,
                ),
                row=1,
                col=1,
            )

            fig.add_trace(
                go.Bar(
                    x=ohlc.index,
                    y=ohlc["Volume"],
                    name="Volume",
                    showlegend=False,
                ),
                row=2,
                col=1,
            )

            fig.update_layout(
                paper_bgcolor="#050509",
                plot_bgcolor="#050509",
                font=dict(color="#FFFFFF", size=12),
                xaxis_rangeslider_visible=False,
                height=600,
                margin=dict(l=10, r=10, t=10, b=0),
            )
            fig.update_xaxes(showgrid=False)
            fig.update_yaxes(
                showgrid=True,
                gridcolor="rgba(255,255,255,0.06)",
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info(f"No candlestick data available for {ticker}.")

    # ---------- PORTFOLIO VALUE CHART ----------
    st.markdown("### 💰 Portfolio Value Over Time")
    value_df = pd.DataFrame({"Portfolio Value": portfolio_value_series})
    value_fig = make_dark_line_figure(value_df, "Portfolio Value")
    st.plotly_chart(value_fig, use_container_width=True)

# ----------------- TAB 2: PORTFOLIO RISK METRICS -----------------


# ----------------- TAB 2: PORTFOLIO RISK METRICS -----------------
with tab2:
    st.subheader("Portfolio Performance & Risk")

    risk_options = st.multiselect(
        "Select which risk metrics to display:",
        [
            "Annualized Return",
            "Volatility (Standard Deviation)",
            "Sharpe Ratio",
            "Max Drawdown",
            "Beta vs Benchmark",
            "Value at Risk (95%)",
        ],
        default=[
            "Annualized Return",
            "Volatility (Standard Deviation)",
            "Sharpe Ratio",
            "Max Drawdown",
        ],
        key="risk_metrics_multiselect",
    )

    if portfolio_returns.dropna().empty:
        st.warning("Not enough data to compute portfolio returns.")
    else:
        port_ann_ret = annualized_return(portfolio_returns, ann_factor)
        port_ann_vol = annualized_volatility(portfolio_returns, ann_factor)
        port_sharpe = sharpe_ratio(portfolio_returns, rf_daily, ann_factor)
        port_max_dd = max_drawdown(portfolio_cum_returns)

        var_95 = None
        if "Value at Risk (95%)" in risk_options:
            var_5 = np.percentile(portfolio_returns.dropna(), 5)
            var_95 = -var_5 * 100

        beta = None
        if "Beta vs Benchmark" in risk_options and benchmark_ticker:
            bench_data = yf.download(
                tickers=benchmark_ticker,
                period=period,
                interval=interval,
                auto_adjust=True,
                progress=False,
            )
            if not bench_data.empty:
                if isinstance(bench_data["Close"], pd.DataFrame):
                    bench_prices = bench_data["Close"].iloc[:, 0]
                else:
                    bench_prices = bench_data["Close"]
                bench_returns = bench_prices.pct_change().dropna()

                aligned_beta = pd.concat(
                    [portfolio_returns, bench_returns],
                    axis=1,
                    join="inner",
                )
                aligned_beta.columns = ["Portfolio", "Benchmark"]

                if not aligned_beta.dropna().empty:
                    cov = np.cov(
                        aligned_beta["Portfolio"],
                        aligned_beta["Benchmark"],
                    )[0][1]
                    var_bench = np.var(aligned_beta["Benchmark"])
                    if var_bench != 0:
                        beta = cov / var_bench

        metrics = []

        if "Annualized Return" in risk_options:
            metrics.append(("Annualized Return", f"{port_ann_ret*100:.2f} %"))
        if "Volatility (Standard Deviation)" in risk_options:
            metrics.append(("Volatility", f"{port_ann_vol*100:.2f} %"))
        if "Sharpe Ratio" in risk_options:
            metrics.append(("Sharpe Ratio", f"{port_sharpe:.2f}"))
        if "Max Drawdown" in risk_options:
            metrics.append(("Max Drawdown", f"{port_max_dd*100:.2f} %"))
        if "Beta vs Benchmark" in risk_options and beta is not None:
            metrics.append(("Beta vs Benchmark", f"{beta:.2f}"))
        if "Value at Risk (95%)" in risk_options and var_95 is not None:
            metrics.append(("VaR 95% (1-day)", f"{var_95:.2f} %"))

        if metrics:
            first_row = metrics[:3]
            cols1 = st.columns(len(first_row))
            for i, (label, value) in enumerate(first_row):
                cols1[i].metric(label, value)

            if len(metrics) > 3:
                second_row = metrics[3:]
                cols2 = st.columns(len(second_row))
                for i, (label, value) in enumerate(second_row):
                    cols2[i].metric(label, value)
        else:
            st.info("Select at least one risk metric above to display results.")

        st.markdown("### Cumulative Returns")
        cum_df = pd.DataFrame({"Portfolio": portfolio_cum_returns})
        cum_fig = make_dark_line_figure(cum_df, "Cumulative Return")
        st.plotly_chart(cum_fig, use_container_width=True)

        st.markdown("### Asset Correlation Matrix")
        corr = returns.corr()
        st.dataframe(corr.style.format("{:.2f}"), use_container_width=True)

# ----------------- TAB 3: BENCHMARK COMPARISON -----------------
with tab3:
    st.subheader("Portfolio vs Benchmark")

    if benchmark_ticker:
        bench_data = yf.download(
            tickers=benchmark_ticker,
            period=period,
            interval=interval,
            auto_adjust=True,
            progress=False,
        )

        if bench_data.empty:
            st.error("Could not load data for benchmark. Check the ticker symbol.")
        else:
            bench_prices = bench_data["Close"]
            if isinstance(bench_prices, pd.DataFrame):
                bench_prices = bench_prices.iloc[:, 0]
            bench_returns = bench_prices.pct_change().dropna()
            bench_cum_returns = (1 + bench_returns).cumprod() - 1

            aligned = pd.concat(
                [portfolio_returns, bench_returns],
                axis=1,
                join="inner",
            )
            aligned.columns = ["Portfolio", "Benchmark"]

            port_aligned = aligned["Portfolio"]
            bench_aligned = aligned["Benchmark"]

            if not aligned.empty:
                port_ann_ret_b = annualized_return(port_aligned, ann_factor)
                port_ann_vol_b = annualized_volatility(port_aligned, ann_factor)
                port_sharpe_b = sharpe_ratio(port_aligned, rf_daily, ann_factor)

                bench_ann_ret = annualized_return(bench_aligned, ann_factor)
                bench_ann_vol = annualized_volatility(bench_aligned, ann_factor)
                bench_sharpe = sharpe_ratio(bench_aligned, rf_daily, ann_factor)

                st.markdown("### Annualized Return Comparison (Aligned Period)")
                col1, col2, col3 = st.columns(3)
                col1.metric("Portfolio Return", f"{port_ann_ret_b*100:.2f} %")
                col2.metric("Benchmark Return", f"{bench_ann_ret*100:.2f} %")
                col3.metric("Excess Return", f"{(port_ann_ret_b - bench_ann_ret)*100:.2f} %")

                st.markdown("### Risk & Sharpe Ratios")
                col4, col5, col6 = st.columns(3)
                col4.metric("Portfolio Volatility", f"{port_ann_vol_b*100:.2f} %")
                col5.metric("Benchmark Volatility", f"{bench_ann_vol*100:.2f} %")
                col6.metric("Portfolio Sharpe", f"{port_sharpe_b:.2f}")

                st.markdown("### Cumulative Returns (Indexed to 0%)")
                df_cum = pd.DataFrame(
                    {
                        "Portfolio": (1 + port_aligned).cumprod() - 1,
                        "Benchmark": (1 + bench_aligned).cumprod() - 1,
                    }
                )
                bench_fig = make_dark_line_figure(df_cum, "Cumulative Return")
                st.plotly_chart(bench_fig, use_container_width=True)
            else:
                st.warning("No overlapping dates between portfolio and benchmark data.")
    else:
        st.info("Enter a benchmark ticker in the sidebar to compare performance.")

# ----------------- TAB 4: MONTE CARLO SIMULATION -----------------
with tab4:
    st.subheader("Monte Carlo Simulation of Portfolio Value")

    if portfolio_returns.dropna().empty:
        st.warning("Not enough data to run Monte Carlo simulations.")
    else:
        mu = portfolio_returns.mean()
        sigma = portfolio_returns.std()

        steps = int(ann_factor * years_to_simulate)

        daily_simulated = np.random.normal(
            loc=mu,
            scale=sigma,
            size=(steps, num_simulations),
        )

        growth_paths = (1 + daily_simulated).cumprod(axis=0)
        final_values = initial_investment * growth_paths[-1, :]

        mean_final = final_values.mean()
        median_final = np.median(final_values)
        p5 = np.percentile(final_values, 5)
        p95 = np.percentile(final_values, 95)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Mean Final Value", f"{mean_final:,.0f}")
        col2.metric("Median Final Value", f"{median_final:,.0f}")
        col3.metric("5th Percentile", f"{p5:,.0f}")
        col4.metric("95th Percentile", f"{p95:,.0f}")

        hist_fig = go.Figure()
        hist_fig.add_trace(
            go.Histogram(
                x=final_values,
                nbinsx=50,
                name="Final Portfolio Values",
            )
        )
        hist_fig.update_layout(
            paper_bgcolor="#050509",
            plot_bgcolor="#050509",
            font=dict(color="#FFFFFF", size=12),
            xaxis_title="Final Value",
            yaxis_title="Frequency",
            bargap=0.05,
            margin=dict(l=10, r=10, t=40, b=10),
        )
        hist_fig.update_xaxes(showgrid=True, gridcolor="rgba(255,255,255,0.06)")
        hist_fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.06)")

        st.plotly_chart(hist_fig, use_container_width=True)

        st.markdown(
            f"""
            **Interpretation:**
            - Starting from **{initial_investment:,.0f}**, over **{years_to_simulate} years**  
            - Based on historical mean return ({mu*100:.2f}% per step) and volatility ({sigma*100:.2f}% per step)  
            - There's about a 90% chance (5–95% interval) that your portfolio ends between **{p5:,.0f}** and **{p95:,.0f}**.
            """
        )

# ----------------- TAB 5: PORTFOLIO OPTIMIZATION -----------------
with tab5:
    st.subheader("📌 Portfolio Optimization (Mean–Variance)")

    st.write(
        "Use historical returns to explore efficient portfolios, including the "
        "minimum-volatility and maximum-Sharpe portfolios."
    )

    if portfolio_returns.dropna().empty:
        st.warning("Not enough data to perform optimization.")
    else:
        # ----- Controls -----
        opt_tickers = st.multiselect(
            "Assets to include in optimization:",
            options=tickers,
            default=tickers,
        )

        if len(opt_tickers) < 2:
            st.info("Select at least two assets to build a diversified portfolio.")
        else:
            opt_returns = returns[opt_tickers].dropna()

            n_assets = len(opt_tickers)

            col_c1, col_c2 = st.columns(2)
            with col_c1:
                allow_short = st.checkbox(
                    "Allow short selling (weights can be negative)",
                    value=False,
                    help="If checked, weights may be negative but still sum to 1.",
                )
            with col_c2:
                n_portfolios = st.slider(
                    "Number of random portfolios to sample",
                    min_value=500,
                    max_value=10000,
                    value=3000,
                    step=500,
                    help="More portfolios = smoother efficient frontier but slower to compute.",
                )

            # Bounds for weights
            if allow_short:
                min_w = -0.5
                max_w = 1.5
            else:
                min_w = 0.0
                max_w = 1.0

            # ----- Optimization: random search over weights -----
            np.random.seed(42)

            all_weights = []
            all_returns = []
            all_vols = []
            all_sharpes = []

            # Precompute daily stats
            mean_daily_ret = opt_returns.mean()
            cov_daily = opt_returns.cov()

            for _ in range(n_portfolios):
                # Draw random weights in [min_w, max_w], then normalize to sum to 1
                w = np.random.uniform(min_w, max_w, n_assets)
                if w.sum() == 0:
                    continue
                w = w / w.sum()

                # Annualized metrics
                port_daily_ret = float(np.dot(mean_daily_ret, w))
                port_ann_ret = (1 + port_daily_ret) ** ann_factor - 1

                port_var = float(np.dot(w.T, np.dot(cov_daily * ann_factor, w)))
                port_vol = np.sqrt(port_var)

                if port_vol == 0:
                    sharpe = np.nan
                else:
                    sharpe = (port_ann_ret - rf_annual) / port_vol

                all_weights.append(w)
                all_returns.append(port_ann_ret)
                all_vols.append(port_vol)
                all_sharpes.append(sharpe)

            all_weights = np.array(all_weights)
            all_returns = np.array(all_returns)
            all_vols = np.array(all_vols)
            all_sharpes = np.array(all_sharpes)

            # Identify key portfolios
            min_vol_idx = np.nanargmin(all_vols)
            max_sharpe_idx = np.nanargmax(all_sharpes)

            min_vol_w = all_weights[min_vol_idx]
            max_sharpe_w = all_weights[max_sharpe_idx]

            # ----- Display key metrics -----
            col_m1, col_m2, col_m3 = st.columns(3)
            col_m1.metric(
                "Min-Vol Volatility",
                f"{all_vols[min_vol_idx]*100:.2f} %",
            )
            col_m2.metric(
                "Max-Sharpe Return",
                f"{all_returns[max_sharpe_idx]*100:.2f} %",
            )
            col_m3.metric(
                "Max-Sharpe Ratio",
                f"{all_sharpes[max_sharpe_idx]:.2f}",
            )

            # ----- Efficient frontier scatter -----
            ef_fig = go.Figure()

            ef_fig.add_trace(
                go.Scatter(
                    x=all_vols * 100,
                    y=all_returns * 100,
                    mode="markers",
                    name="Random Portfolios",
                    opacity=0.35,
                )
            )

            ef_fig.add_trace(
                go.Scatter(
                    x=[all_vols[min_vol_idx] * 100],
                    y=[all_returns[min_vol_idx] * 100],
                    mode="markers",
                    name="Min-Vol Portfolio",
                    marker=dict(size=10),
                )
            )

            ef_fig.add_trace(
                go.Scatter(
                    x=[all_vols[max_sharpe_idx] * 100],
                    y=[all_returns[max_sharpe_idx] * 100],
                    mode="markers",
                    name="Max-Sharpe Portfolio",
                    marker=dict(size=10),
                )
            )

            ef_fig.update_layout(
                paper_bgcolor="#050509",
                plot_bgcolor="#050509",
                font=dict(color="#FFFFFF", size=12),
                xaxis_title="Volatility (σ, %)",
                yaxis_title="Expected Annual Return (%)",
                margin=dict(l=10, r=10, t=10, b=10),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="left",
                    x=0,
                ),
            )
            ef_fig.update_xaxes(showgrid=True, gridcolor="rgba(255,255,255,0.06)")
            ef_fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.06)")

            st.markdown("### Efficient Frontier (Sampled Portfolios)")
            st.plotly_chart(ef_fig, use_container_width=True)

            # ----- Show compositions -----
            st.markdown("### Key Portfolio Compositions")

            comp_df = pd.DataFrame(
                {
                    "Ticker": opt_tickers,
                    "Min-Vol Weight": min_vol_w,
                    "Max-Sharpe Weight": max_sharpe_w,
                }
            )

            comp_df.set_index("Ticker", inplace=True)
            st.dataframe(
                comp_df.style.format("{:.2%}"),
                use_container_width=True,
            )

            st.caption(
                "Weights are based on historical mean returns and covariance. "
                "Portfolios are sampled randomly under your constraints and the "
                "best combinations are highlighted."
            )

# ----------------- TAB 6: ABOUT -----------------
with tab6:
    st.subheader("👤 About Me & This Project")

    # Intro text
    st.markdown(
        """
        I’m **Simon Porter**, a second-year International Business Management student at
        Mälardalen University with a strong interest in financial markets, portfolio
        analysis, and data-driven decision making.

        I enjoy building practical tools that sit between finance and technology, and I
        created this dashboard to go beyond theory and work with real market data, risk,
        and portfolio dynamics.
        """
    )

    st.markdown("---")

    col_left, col_right = st.columns([2, 1])

    # ---------------- LEFT COLUMN ----------------
    with col_left:
        st.markdown("### 📚 About This Project")
        st.markdown(
            """
            This app was built to replicate the core analytics used by professional
            portfolio managers in a simplified, transparent way.

            It combines:

            - **Return & risk measurement**  
            - **Benchmark comparison**  
            - **Monte Carlo simulation** for future scenario exploration  
            - **Mean–variance optimization** (efficient frontier, min-vol & max-Sharpe portfolios)  

            The goal is not just to display numbers, but to help understand how
            allocations, volatility, and correlation shape portfolio behaviour over time.
            """
        )

        st.markdown("### 🎯 What this project demonstrates")
        st.markdown(
            """
            - Applying **portfolio theory** (risk–return trade-offs, diversification, Sharpe ratio, drawdowns).  
            - Using **Python** and real market data to build decision-support tools.  
            - Working with **time series, simulations, and optimization** in a practical context.  
            - Designing a **clean, modern UI** that makes complex analytics easier to explore.  
            """
        )

    # ---------------- RIGHT COLUMN ----------------
    with col_right:
        st.markdown("### 📬 Connect with me")

        st.markdown(
            """
            - 📧 **Email:** [spr24003@mdu.student.se](mailto:spr24003@mdu.student.se)  
            - 🔗 **LinkedIn:** [linkedin.com/in/simon-porter-76090532b](https://www.linkedin.com/in/simon-porter-76090532b)  
            """
        )

        st.markdown("### 📄 CV")

        cv_clicked = st.button("Download my CV (coming soon)")

        if cv_clicked:
            st.info(
                "CV download will be available once the PDF is added to the project repository."
            )

        st.caption(
            "Once your CV PDF is in the repo, this can be replaced with a real download button."
        )

    st.markdown("---")
