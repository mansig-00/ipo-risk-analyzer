"""
IPOSentry - IPO Risk Analyzer & Decision Intelligence System
Data Science & AI Web Application built with Streamlit, Plotly, Seaborn, and Financial NLP.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import matplotlib.pyplot as plt

# Internal Data Science modules
from src.nlp_analyzer import FinancialNLPAnalyzer
from src.risk_engine import IPORiskEngine
import importlib
import src.data_store
importlib.reload(src.data_store)
from src.data_store import BENCHMARK_IPOS
from src.market_data import fetch_live_macro_indicators, fetch_live_peer_quotes
from src.charts import (
    create_risk_gauge,
    create_radar_chart,
    create_peer_valuation_bar,
    create_subscription_chart,
    create_seaborn_correlation_heatmap,
    create_monte_carlo_distribution_curve
)
from src.memo_generator import generate_investment_memo

# Set Streamlit page configuration
st.set_page_config(
    page_title="IPOSentry - AI IPO Risk Analyzer",
    page_icon="IPOSentry",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom High-End Financial Dashboard CSS
st.markdown("""
<style>
    /* Dark Obsidian Theme & Typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background-color: #070B14;
        color: #F1F5F9;
    }
    
    /* Header Container */
    .header-banner {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 20px 24px;
        margin-bottom: 14px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
    }
    
    /* Live Market Pulse Indicator */
    @keyframes pulse-green {
        0% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
        70% { box-shadow: 0 0 0 8px rgba(16, 185, 129, 0); }
        100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
    }
    .live-dot {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #10B981;
        animation: pulse-green 2s infinite;
        margin-right: 6px;
        vertical-align: middle;
    }
    .ticker-card {
        background: #0B0F19;
        border: 1px solid #334155;
        border-radius: 8px;
        padding: 8px 12px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .ticker-card:hover {
        border-color: #38BDF8;
        transform: translateY(-2px);
    }
    
    .regime-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        background: rgba(239, 68, 68, 0.15);
        color: #F87171;
        border: 1px solid rgba(239, 68, 68, 0.4);
    }
    
    /* Metric Cards */
    .metric-card {
        background: #0F172A;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 16px;
        text-align: center;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .metric-card:hover {
        border-color: #38BDF8;
        transform: translateY(-2px);
    }
    .metric-value {
        font-size: 26px;
        font-weight: 700;
        margin-top: 4px;
    }
    .metric-label {
        font-size: 11px;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }

    /* Red Flag Alert Callouts */
    .alert-card-red {
        background: rgba(239, 68, 68, 0.1);
        border-left: 4px solid #EF4444;
        padding: 12px 16px;
        border-radius: 6px;
        margin-bottom: 10px;
        font-size: 13.5px;
        color: #FECACA;
    }
    .alert-card-green {
        background: rgba(16, 185, 129, 0.1);
        border-left: 4px solid #10B981;
        padding: 12px 16px;
        border-radius: 6px;
        margin-bottom: 10px;
        font-size: 13.5px;
        color: #A7F3D0;
    }
    
    /* Custom Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #0F172A;
        border-radius: 8px 8px 0px 0px;
        padding: 10px 18px;
        color: #94A3B8;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1E293B !important;
        color: #38BDF8 !important;
        border-bottom: 2px solid #38BDF8 !important;
    }
</style>
""", unsafe_allow_html=True)


# Initialize AI Models & Engines
@st.cache_resource
def load_engines():
    nlp = FinancialNLPAnalyzer()
    risk_engine = IPORiskEngine()
    return nlp, risk_engine

@st.cache_data(ttl=180)
def load_live_macro_snapshot():
    return fetch_live_macro_indicators()

@st.cache_data(ttl=180)
def load_live_peer_quotes(peers):
    return fetch_live_peer_quotes(peers)

nlp_engine, risk_engine = load_engines()
macro_snap = load_live_macro_snapshot()


# ---------------------------------------------------------------------------------
# SIDEBAR CONTROLS & SCENARIO SIMULATOR
# ---------------------------------------------------------------------------------
st.sidebar.markdown("## **IPOSentry Console**")
st.sidebar.caption("IPO Risk & Geopolitical Intelligence")

benchmark_keys = [k for k in BENCHMARK_IPOS.keys() if k != "Reliance Jio Infocomm"]
if "Reliance Jio Infocomm" in BENCHMARK_IPOS:
    ipo_choices = ["Reliance Jio Infocomm"] + benchmark_keys + ["[+] Analyze Custom IPO"]
else:
    ipo_choices = benchmark_keys + ["[+] Analyze Custom IPO"]
selected_ipo_name = st.sidebar.selectbox("Select Target IPO to Analyze", ipo_choices, index=0)

# Investor Profile Preset
st.sidebar.markdown("---")
st.sidebar.markdown("### **Investor Profile**")
investor_profile = st.sidebar.radio(
    "Evaluation Persona",
    ["Conservative Wealth Preservation", "Growth & Moderate Risk", "Listing Gain Speculator"],
    index=1
)

# Interactive Geopolitical & Macro Shock Simulator
st.sidebar.markdown("---")
st.sidebar.markdown("### **Geopolitical & Macro Stress Test**")
st.sidebar.caption("Simulate external shocks to test IPO resilience:")

sync_live_market = st.sidebar.toggle(
    "[SYNC] Auto-Sync with Live yfinance Feeds",
    value=True,
    help="Automatically derives crude oil shock, volatility, and bond yield pressure from live Yahoo Finance quotes."
)

if sync_live_market:
    live_oil_shock = int(macro_snap.get("crude_shock_pct", 0.0))
    yield_val = macro_snap.get("indices", {}).get("US_10Y_YIELD", {}).get("price", 5.0)
    live_rate_bps = max(0, int((yield_val - 4.5) * 100))
    
    st.sidebar.markdown(f"""
    <div style="background: rgba(16, 185, 129, 0.1); border: 1px solid #10B981; border-radius: 6px; padding: 8px 12px; font-size: 11.5px; margin-bottom: 10px;">
        <span class="live-dot"></span><b>Live yfinance Sync Active</b><br>
        • Crude Oil Shock: <b>+{live_oil_shock}%</b> (vs ₹6,500/bbl baseline)<br>
        • 10Y G-Sec Yield Pressure: <b>+{live_rate_bps} bps</b><br>
        • Volatility Regime: <b>{macro_snap.get('market_regime', 'Normal')}</b>
    </div>
    """, unsafe_allow_html=True)

    war_escalation_choice = st.sidebar.select_slider(
        "War & Conflict Escalation",
        options=["Baseline", "Regional Tensions", "Major War / Trade Blockade"],
        value="Baseline"
    )
    oil_shock = live_oil_shock
    rate_hike_bps = live_rate_bps
    retail_hype_shift = st.sidebar.slider("Market Sentiment Shift", min_value=-30, max_value=30, value=0, step=5, help="Simulate panic selling or retail bubble")
else:
    war_escalation_choice = st.sidebar.select_slider(
        "War & Conflict Escalation",
        options=["Baseline", "Regional Tensions", "Major War / Trade Blockade"],
        value="Baseline"
    )
    oil_shock = st.sidebar.slider("Crude Oil / Energy Spike (%)", min_value=0, max_value=50, value=0, step=5)
    rate_hike_bps = st.sidebar.slider("Central Bank Rate Hike (bps)", min_value=0, max_value=150, value=0, step=25)
    retail_hype_shift = st.sidebar.slider("Market Sentiment Shift", min_value=-30, max_value=30, value=0, step=5, help="Simulate panic selling or retail bubble")

# Calculate stress multiplier
war_mult_map = {"Baseline": 1.0, "Regional Tensions": 1.15, "Major War / Trade Blockade": 1.35}
stress_multiplier = war_mult_map[war_escalation_choice] * (1.0 + (oil_shock * 0.004) + (rate_hike_bps * 0.001) - (retail_hype_shift * 0.003))


# ---------------------------------------------------------------------------------
# DATA PREPARATION (Benchmark or Custom)
# ---------------------------------------------------------------------------------
if selected_ipo_name != "[+] Analyze Custom IPO":
    ipo_data = BENCHMARK_IPOS[selected_ipo_name]
    is_custom = False
else:
    is_custom = True
    # Default initial skeleton for custom input
    ipo_data = {
        "ticker": "CUSTOM",
        "sector": "Technology / Consumer",
        "description": "User-defined custom IPO analysis profile.",
        "issue_size_cr": 2500,
        "price_band": "₹500 - ₹525",
        "macro": {
            "war_exposure_level": "Moderate",
            "supply_chain_disruption": 5.0,
            "interest_rate_sensitivity": "Medium",
            "regulatory_subsidy_risk": 4.0,
            "news_headlines": [
                "Geopolitical stability remains under watch as market tests new listings.",
                "Inflation indicators show signs of moderation this fiscal quarter."
            ]
        },
        "governance": {
            "founder_name": "Founding Promoters & Team",
            "ofs_percentage": 45.0,
            "promoter_post_holding": 48.0,
            "founder_reputation_score": 7.5,
            "past_controversies": False,
            "related_party_transactions": 3.0
        },
        "financials": {
            "revenue_cagr_3yr": 35.0,
            "net_profit_margin": 12.0,
            "debt_to_equity": 0.5,
            "cash_runway_months": 36.0,
            "pe_ratio": 35.0,
            "ps_ratio": 6.0,
            "peer_median_pe": 32.0,
            "peer_median_ps": 5.5,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 400, "ebitda_cr": 80},
                {"year": "FY23", "revenue_cr": 600, "ebitda_cr": 120},
                {"year": "FY24", "revenue_cr": 850, "ebitda_cr": 180}
            ]
        },
        "tam_moat": {
            "tam_growth_rate": 20.0,
            "top3_client_concentration": 28.0,
            "competitive_moat_level": "Moderate",
            "pricing_power": "Moderate"
        },
        "sentiment": {
            "gmp_percentage": 25.0,
            "qib_subscription": 15.0,
            "retail_subscription": 12.0,
            "social_buzz": [
                "New issue entering subscription window with moderate investor attention.",
                "Valuation appears reasonable compared to historical peer offerings."
            ]
        },
        "peer_comparison": [
            {"company": "Custom IPO", "ev_sales": 6.0, "rev_growth": 35.0, "net_margin": 12.0},
            {"company": "Industry Peer A", "ev_sales": 5.2, "rev_growth": 20.0, "net_margin": 14.0},
            {"company": "Industry Peer B", "ev_sales": 7.1, "rev_growth": 28.0, "net_margin": 10.5}
        ]
    }


# Run NLP on News & Social Buzz
nlp_macro_res = nlp_engine.analyze_news_stream(ipo_data["macro"]["news_headlines"])
nlp_social_res = nlp_engine.analyze_social_buzz(
    ipo_data["sentiment"]["social_buzz"],
    ipo_data["sentiment"]["qib_subscription"],
    ipo_data["sentiment"]["retail_subscription"]
)

# Run 5-Pillar Risk Engine
macro_eval = risk_engine.evaluate_macro_geopolitical(
    war_exposure_level=ipo_data["macro"]["war_exposure_level"],
    supply_chain_disruption=ipo_data["macro"]["supply_chain_disruption"],
    interest_rate_sensitivity=ipo_data["macro"]["interest_rate_sensitivity"],
    regulatory_subsidy_risk=ipo_data["macro"]["regulatory_subsidy_risk"],
    news_macro_threat_index=nlp_macro_res["macro_threat_index"]
)

gov_eval = risk_engine.evaluate_founder_governance(
    ofs_percentage=ipo_data["governance"]["ofs_percentage"],
    promoter_post_holding=ipo_data["governance"]["promoter_post_holding"],
    founder_reputation_score=ipo_data["governance"]["founder_reputation_score"],
    past_controversies=ipo_data["governance"]["past_controversies"],
    related_party_transactions=ipo_data["governance"]["related_party_transactions"]
)

fin_eval = risk_engine.evaluate_financial_valuation(
    revenue_cagr_3yr=ipo_data["financials"]["revenue_cagr_3yr"],
    net_profit_margin=ipo_data["financials"]["net_profit_margin"],
    debt_to_equity=ipo_data["financials"]["debt_to_equity"],
    cash_runway_months=ipo_data["financials"]["cash_runway_months"],
    pe_ratio=ipo_data["financials"]["pe_ratio"],
    peer_median_pe=ipo_data["financials"]["peer_median_pe"]
)

tam_eval = risk_engine.evaluate_tam_moat(
    tam_growth_rate=ipo_data["tam_moat"]["tam_growth_rate"],
    top3_client_concentration=ipo_data["tam_moat"]["top3_client_concentration"],
    competitive_moat_level=ipo_data["tam_moat"]["competitive_moat_level"],
    pricing_power=ipo_data["tam_moat"]["pricing_power"]
)

sent_eval = risk_engine.evaluate_sentiment_demand(
    gmp_percentage=ipo_data["sentiment"]["gmp_percentage"] + retail_hype_shift,
    qib_subscription=ipo_data["sentiment"]["qib_subscription"],
    retail_subscription=ipo_data["sentiment"]["retail_subscription"],
    social_buzz_sentiment=nlp_social_res["retail_sentiment_score"]
)

# Compute Composite Risk with Stress Multiplier
composite_res = risk_engine.compute_composite_risk(
    macro_eval, gov_eval, fin_eval, tam_eval, sent_eval, scenario_multiplier=stress_multiplier
)


# ---------------------------------------------------------------------------------
# HEADER & MARKET REGIME BANNER
# ---------------------------------------------------------------------------------
st.markdown(f"""
<div class="header-banner">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
        <div>
            <h1 style="margin: 0; font-size: 26px; font-weight: 800; color: #FFFFFF; letter-spacing: -0.5px;">
                 IPOSentry <span style="font-size: 16px; font-weight: 500; color: #38BDF8;">| IPO Risk & Geopolitical Intelligence</span>
            </h1>
            <div style="font-size: 13px; color: #94A3B8; margin-top: 4px;">
                Evaluating: <b style="color: #F8FAFC;">{selected_ipo_name}</b> ({ipo_data['ticker']}) &bull; {ipo_data['sector']} &bull; Issue: ₹{ipo_data['issue_size_cr']} Cr
            </div>
        </div>
        <div style="text-align: right;">
            <div class="regime-badge">[ALERT] WAR & GEOPOLITICAL WATCH ACTIVE</div>
            <div style="font-size: 11px; color: #64748B; margin-top: 4px;">
                Macro Threat Index: <b style="color: #F87171;">{nlp_macro_res['macro_threat_index']}/100</b> | Stress: <b>{stress_multiplier:.2f}x</b>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------------
# LIVE FINANCIAL MARKET PULSE (yfinance Stream)
# ---------------------------------------------------------------------------------
idx_data = macro_snap.get("indices", {})
live_status_txt = "LIVE YFINANCE STREAM" if macro_snap.get("is_live") else "BASELINE MARKET SNAPSHOT"

st.markdown(f"""
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; font-size: 11.5px; color: #94A3B8;">
    <div><span class="live-dot"></span><b style="color: #38BDF8;">{live_status_txt}</b> &bull; Last Synced: <span style="color: #CBD5E1;">{macro_snap.get('last_updated')}</span> &bull; Volatility Regime: <span style="color: #F8FAFC; font-weight: 600;">{macro_snap.get('market_regime')}</span></div>
    <div>Live Derived Macro Stress: <b style="color: #F59E0B;">{macro_snap.get('suggested_stress_multiplier', 1.0)}x</b></div>
</div>
""", unsafe_allow_html=True)

ticker_items = [
    ("Nifty 50", idx_data.get("NIFTY_50", {})),
    ("India VIX", idx_data.get("INDIA_VIX", {})),
    ("Crude Oil (MCX Benchmark)", idx_data.get("CRUDE_OIL", {})),
    ("India 10-Yr G-Sec Yield", idx_data.get("INDIA_10Y_BOND", idx_data.get("US_10Y_YIELD", {}))),
    ("Gold (COMEX)", idx_data.get("GOLD", {}))
]

t_cols = st.columns(5)
for i, (t_label, t_dict) in enumerate(ticker_items):
    with t_cols[i]:
        chg = t_dict.get("change_pct", 0.0)
        if t_label == "India VIX":
            chg_col = "#EF4444" if chg > 0 else "#10B981"
        else:
            chg_col = "#10B981" if chg > 0 else ("#EF4444" if chg < 0 else "#94A3B8")
        
        st.markdown(f"""
        <div class="ticker-card">
            <div style="font-size: 10.5px; color: #94A3B8; text-transform: uppercase; font-weight: 500;">{t_label}</div>
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-top: 3px;">
                <span style="font-size: 15px; font-weight: 700; color: #FFFFFF;">{t_dict.get('price', 0):,.2f}</span>
                <span style="font-size: 11px; font-weight: 600; color: {chg_col};">{chg:+.2f}%</span>
            </div>
            <div style="font-size: 9.5px; color: #64748B; margin-top: 2px;">{t_dict.get('symbol', '')} &bull; {t_dict.get('unit', '')}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------------
# TAB NAVIGATION
# ---------------------------------------------------------------------------------
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Executive AI Verdict",
    "Geopolitical & War News",
    "Founder & OFS Audit",
    "Financials & Valuation",
    "Public & GMP Pulse",
    "Custom IPO & Memo Export"
])


# =================================================================================
# TAB 1: EXECUTIVE AI VERDICT & SCORECARD
# =================================================================================
with tab1:
    col_kpi1, col_kpi2, col_kpi3, col_kpi4 = st.columns(4)
    with col_kpi1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Composite Risk Index</div>
            <div class="metric-value" style="color: {composite_res['badge_color']};">{composite_res['composite_score']} / 100</div>
            <div style="font-size: 11px; color: {composite_res['badge_color']}; font-weight: 600;">{composite_res['risk_category']}</div>
        </div>
        """, unsafe_allow_html=True)

    with col_kpi2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Actionable Stance</div>
            <div class="metric-value" style="font-size: 18px; color: #F8FAFC; margin-top: 8px;">{composite_res['verdict']}</div>
            <div style="font-size: 10px; color: #94A3B8;">Algorithmic Recommendation</div>
        </div>
        """, unsafe_allow_html=True)

    with col_kpi3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Listing Day Pop Prob.</div>
            <div class="metric-value" style="color: #38BDF8;">{composite_res['listing_pop_probability']}%</div>
            <div style="font-size: 11px; color: #94A3B8;">Short-term flip probability</div>
        </div>
        """, unsafe_allow_html=True)

    with col_kpi4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">3-Year Compounder Rating</div>
            <div class="metric-value" style="color: #A855F7;">{composite_res['long_term_compounder_score']}%</div>
            <div style="font-size: 11px; color: #94A3B8;">Long-term fundamental quality</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # Risk Gauge & Radar Chart
    chart_col1, chart_col2 = st.columns([1, 1])
    with chart_col1:
        st.plotly_chart(create_risk_gauge(composite_res['composite_score'], composite_res['risk_category'], composite_res['badge_color']), use_container_width=True)
    with chart_col2:
        st.plotly_chart(create_radar_chart(composite_res['pillar_breakdown']), use_container_width=True)

    # Red Flag Warning Banner
    st.markdown("### **AI Audit Alerts & Red Flag Triggers**")
    if composite_res["red_flags"]:
        for flag in composite_res["red_flags"]:
            st.markdown(f'<div class="alert-card-red"><b>[RISK ALERT]:</b> {flag}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="alert-card-green"><b>[CLEAN AUDIT]:</b> No critical red flags detected under baseline conditions.</div>', unsafe_allow_html=True)

    # Investor Persona Fit
    st.info(f"**Persona Alignment ({investor_profile}):** {composite_res['suitability']}")


# =================================================================================
# TAB 2: GEOPOLITICAL & WAR NEWS IMPACT
# =================================================================================
with tab2:
    st.markdown("### **Geopolitical Conflicts, War News & Policy Headwinds**")
    st.markdown("""
    Global conflicts, maritime trade chokepoints, export bans, and central bank actions directly impact IPO listing valuations.
    Our Financial NLP engine parses live headlines, scoring polarity and threat vectors.
    """)

    col_geo1, col_geo2 = st.columns([1, 1])
    with col_geo1:
        st.metric(
            label="Macro & War Threat Index",
            value=f"{nlp_macro_res['macro_threat_index']} / 100",
            delta=f"{nlp_macro_res['sentiment_label']}",
            delta_color="inverse"
        )
        st.markdown(f"""
        - **War Exposure Rating:** `{ipo_data['macro']['war_exposure_level']}`
        - **Supply Chain Disruption:** `{ipo_data['macro']['supply_chain_disruption']} / 10`
        - **Interest Rate Vulnerability:** `{ipo_data['macro']['interest_rate_sensitivity']}`
        - **Regulatory / Subsidy Reliance:** `{ipo_data['macro']['regulatory_subsidy_risk']} / 10`
        """)

    with col_geo2:
        st.markdown("#### **NLP Headline Polarity Breakdown**")
        for item in nlp_macro_res["breakdown"]:
            pol = item["polarity"]
            badge_color = "#EF4444" if pol < -0.1 else ("#10B981" if pol > 0.1 else "#94A3B8")
            st.markdown(f"""
            <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 8px; padding: 10px 14px; margin-bottom: 8px;">
                <div style="font-size: 13px; color: #F1F5F9;">{item['text']}</div>
                <div style="font-size: 11px; margin-top: 4px; display: flex; justify-content: space-between;">
                    <span style="color: {badge_color}; font-weight: 600;">Polarity: {pol:+.2f} ({item['risk_label']})</span>
                    <span style="color: #64748B;">Tags: {', '.join(item['categories'])}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Live Commodity & Macro Friction Sensors
    st.markdown("---")
    st.markdown("#### **Live Macro & Commodity Friction Sensors (yfinance)**")
    st.caption("Real-time commodities and volatility benchmarks tracking geopolitical risk propagation:")
    c_col1, c_col2, c_col3 = st.columns(3)
    c_oil = idx_data.get("CRUDE_OIL", {})
    c_gold = idx_data.get("GOLD", {})
    c_vix = idx_data.get("INDIA_VIX", {})

    with c_col1:
        st.metric("Crude Oil (MCX Benchmark)", f"₹{c_oil.get('price', 0):,.2f}/bbl", f"{c_oil.get('change_pct', 0):+.2f}%")
        st.caption("Energy spikes elevate supply chain costs and compress operating margins.")

    with c_col2:
        st.metric("Gold Futures (MCX / 24K)", f"₹{c_gold.get('price', 0):,.2f}/10g", f"{c_gold.get('change_pct', 0):+.2f}%")
        st.caption("Surges in gold signal heightened flight-to-safety capital rotation.")

    with c_col3:
        st.metric("India VIX (Equity Volatility)", f"{c_vix.get('price', 0):.2f} pts", f"{c_vix.get('change_pct', 0):+.2f}%")
        st.caption("Elevated volatility diminishes retail appetite for aggressive IPO bids.")

    # Interactive News Headline Simulator
    st.markdown("---")
    st.markdown("#### **Interactive News Impact Tester**")
    st.caption("Paste or test any geopolitical or national news headline to analyze its risk score in real time:")
    user_test_headline = st.text_input(
        "Enter simulated headline:",
        value="Trade sanctions slapped on company raw materials as geopolitical tensions escalate."
    )
    if user_test_headline:
        test_res = nlp_engine.analyze_headline(user_test_headline)
        col_t1, col_t2, col_t3 = st.columns(3)
        col_t1.metric("NLP Polarity", f"{test_res['polarity']:+.2f}")
        col_t2.metric("Threat Level", test_res['risk_label'])
        col_t3.metric("Detected Categories", ", ".join(test_res['categories']) or "General")


# =================================================================================
# TAB 3: FOUNDER INTEGRITY & OFS DILUTION AUDIT
# =================================================================================
with tab3:
    st.markdown("### **Promoter Integrity, Governance & Capital Dilution**")
    st.caption("A critical pitfall in IPOs is the **Offer For Sale (OFS)** trap, where existing venture capitalists and founders cash out without injecting fresh capital into the company.")

    col_gov1, col_gov2 = st.columns([1, 1])
    with col_gov1:
        st.markdown(f"**Lead Founder / Promoter:** `{ipo_data['governance']['founder_name']}`")
        st.markdown(f"**Founder Reputation Score:** `{ipo_data['governance']['founder_reputation_score']} / 10`")
        st.markdown(f"**Past Legal / Regulatory Controversies:** `{'YES ' if ipo_data['governance']['past_controversies'] else 'NO (Clean Record) '}`")
        st.markdown(f"**Related Party Transactions:** `{ipo_data['governance']['related_party_transactions']} / 10`")

    with col_gov2:
        ofs_pct = ipo_data["governance"]["ofs_percentage"]
        fresh_pct = 100.0 - ofs_pct
        st.markdown(f"#### **Capital Issue Structure: Fresh vs OFS**")
        st.progress(fresh_pct / 100.0)
        st.markdown(f"""
        <div style="display: flex; justify-content: space-between; font-size: 12px;">
            <span style="color: #10B981;"><b>Fresh Capital (Company Growth):</b> {fresh_pct:.1f}%</span>
            <span style="color: #EF4444;"><b>Offer For Sale (VC Cash-out):</b> {ofs_pct:.1f}%</span>
        </div>
        """, unsafe_allow_html=True)
        if ofs_pct >= 75:
            st.error(f"**[CRITICAL CASH-OUT ALERT]:** {ofs_pct}% of this IPO is existing investors dumping shares. Company retains little to no fresh capital!")
        elif ofs_pct <= 25:
            st.success(f"**[GROWTH-ORIENTED ISSUE]:** {fresh_pct}% of funds will be deployed directly for balance sheet expansion or debt reduction.")

    st.markdown(f"**Post-IPO Promoter Holding:** `{ipo_data['governance']['promoter_post_holding']}%` (Skin in the Game)")
    if ipo_data['governance']['promoter_post_holding'] < 25:
        st.warning("[CAUTION]: Low promoter holding post-listing (<25%) exposes the company to agency risk and hostile takeovers.")


# =================================================================================
# TAB 4: FINANCIALS & PEER VALUATION
# =================================================================================
with tab4:
    st.markdown("### **Financial Fundamentals & Peer Valuation Multiples**")
    
    col_fin1, col_fin2, col_fin3, col_fin4 = st.columns(4)
    col_fin1.metric("3-Yr Revenue CAGR", f"{ipo_data['financials']['revenue_cagr_3yr']}%")
    col_fin2.metric("Net Profit Margin", f"{ipo_data['financials']['net_profit_margin']}%")
    col_fin3.metric("Debt-to-Equity", f"{ipo_data['financials']['debt_to_equity']}x")
    col_fin4.metric(
        "Cash Runway",
        f"{int(ipo_data['financials']['cash_runway_months'])} mos" if ipo_data['financials']['net_profit_margin'] < 0 else "Profitable"
    )

    # Peer Valuation Chart
    st.plotly_chart(
        create_peer_valuation_bar(ipo_data["peer_comparison"], ipo_data["ticker"]),
        use_container_width=True
    )

    # Live Listed Peer Tracker (yfinance)
    live_peers = load_live_peer_quotes(ipo_data["peer_comparison"])
    st.markdown("#### **Live Listed Peer Tracking & Market Fluctuations (yfinance)**")
    st.caption("Real-time trading prices and intraday fluctuations for listed sector competitors:")
    
    p_cols = st.columns(len(live_peers))
    for p_idx, p_data in enumerate(live_peers):
        with p_cols[p_idx]:
            if p_data.get("is_live") and p_data.get("live_price") is not None:
                curr = p_data.get("currency", "₹")
                l_price = p_data["live_price"]
                l_chg = p_data.get("live_change_pct", 0.0)
                chg_col = "#10B981" if l_chg >= 0 else "#EF4444"
                status_badge = f"<span class='live-dot'></span><b style='color: {chg_col};'>{l_chg:+.2f}%</b>"
                price_display = f"{curr}{l_price:,.2f}"
            else:
                price_display = "Pre-IPO / Unlisted" if "IPO" in p_data["company"] else "N/A"
                status_badge = "<span style='color: #38BDF8; font-size: 11px;'>Target Candidate</span>" if "IPO" in p_data["company"] else "<span style='color: #64748B;'>Offline</span>"

            st.markdown(f"""
            <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 8px; padding: 12px; text-align: center;">
                <div style="font-size: 12px; font-weight: 600; color: #E2E8F0; min-height: 28px;">{p_data['company']}</div>
                <div style="font-size: 18px; font-weight: 700; color: #38BDF8; margin-top: 4px;">{price_display}</div>
                <div style="font-size: 11px; margin-top: 4px;">{status_badge}</div>
                <div style="font-size: 10.5px; color: #94A3B8; margin-top: 6px; border-top: 1px solid #1E293B; padding-top: 6px;">
                    EV/Sales: <b style="color: #F8FAFC;">{p_data.get('ev_sales', 'N/A')}x</b> | Margin: <b style="color: #F8FAFC;">{p_data.get('net_margin', 'N/A')}%</b>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

    # Seaborn & Matplotlib Data Science Section
    st.markdown("---")
    st.markdown("#### **Data Science Risk Factor Correlation Heatmap (Seaborn)**")
    st.caption("Empirical correlation between IPO risk indicators and 1st-year post-listing investor alpha:")
    heatmap_fig = create_seaborn_correlation_heatmap()
    st.pyplot(heatmap_fig, use_container_width=True)
    plt.close(heatmap_fig)


# =================================================================================
# TAB 5: PUBLIC REACTION & DEMAND (GMP & SOCIAL BUZZ)
# =================================================================================
with tab5:
    st.markdown("### **Public Reaction, Grey Market Premium (GMP) & Demand Divergence**")

    col_sub1, col_sub2 = st.columns([1, 1])
    with col_sub1:
        st.metric(
            label="Grey Market Premium (GMP)",
            value=f"+{ipo_data['sentiment']['gmp_percentage'] + retail_hype_shift}%",
            delta=f"Expected Listing Price: ~₹{int(float(ipo_data['price_band'].split('-')[-1].replace('₹', '').strip()) * (1 + (ipo_data['sentiment']['gmp_percentage'] + retail_hype_shift)/100))}"
        )
        st.plotly_chart(
            create_subscription_chart(
                ipo_data['sentiment']['qib_subscription'],
                ipo_data['sentiment']['retail_subscription']
            ),
            use_container_width=True
        )

    with col_sub2:
        st.markdown("#### **Retail vs Institutional Divergence Signal**")
        if nlp_social_res["divergence_flag"]:
            st.error(f"**[DIVERGENCE ALERT]:** {nlp_social_res['divergence_message']}")
        else:
            st.success(f"**[HEALTHY DEMAND]:** {nlp_social_res['divergence_message']}")

        st.markdown("#### **Social Sentiment & Buzz Feed**")
        for item in nlp_social_res["buzz_breakdown"]:
            st.markdown(f"- *\"{item['text']}\"* &rarr; `{item['risk_label']}` (Polarity: {item['polarity']:+.2f})")


# =================================================================================
# TAB 6: CUSTOM IPO SIMULATOR & MEMO EXPORT
# =================================================================================
with tab6:
    st.markdown("### **Custom IPO Input & Institutional Investment Memo Export**")
    st.caption("Analyze any upcoming IPO by configuring its parameters, or download the comprehensive research memo.")

    # Monte Carlo Listing Outcome Simulation
    st.markdown("#### **Monte Carlo Listing Day Outcome Simulation (Matplotlib)**")
    monte_carlo_fig = create_monte_carlo_distribution_curve(
        base_gmp=ipo_data["sentiment"]["gmp_percentage"],
        war_intensity_multiplier=1.5 if war_escalation_choice != "Baseline" else 0.5,
        interest_rate_multiplier=rate_hike_bps / 50.0
    )
    st.pyplot(monte_carlo_fig, use_container_width=True)
    plt.close(monte_carlo_fig)

    # Generate Investment Memo
    st.markdown("---")
    st.markdown("### **AI Institutional Investment Memo**")
    memo_text = generate_investment_memo(
        company_name=selected_ipo_name,
        ticker=ipo_data["ticker"],
        sector=ipo_data["sector"],
        composite_res=composite_res,
        macro_data=ipo_data["macro"],
        gov_data=ipo_data["governance"],
        fin_data=ipo_data["financials"],
        tam_data=ipo_data["tam_moat"],
        sent_data=ipo_data["sentiment"],
        scenario_notes=f"War Mode: {war_escalation_choice}, Oil Spike: +{oil_shock}%, Rate Hike: +{rate_hike_bps} bps"
    )

    st.text_area("Investment Dossier Preview", memo_text, height=300)

    # Download Button
    st.download_button(
        label="Download Complete AI Investment Memo (.md)",
        data=memo_text,
        file_name=f"{ipo_data['ticker']}_IPO_Risk_Dossier.md",
        mime="text/markdown"
    )
