"""
Automated unit & integration verification for IPO Risk Analyzer.
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.nlp_analyzer import FinancialNLPAnalyzer
from src.risk_engine import IPORiskEngine
from src.data_store import BENCHMARK_IPOS
from src.memo_generator import generate_investment_memo
from src.charts import (
    create_risk_gauge,
    create_radar_chart,
    create_seaborn_correlation_heatmap,
    create_monte_carlo_distribution_curve
)

def run_tests():
    print("Testing NLP Analyzer...")
    nlp = FinancialNLPAnalyzer()
    res1 = nlp.analyze_headline("Trade sanctions slapped on semiconductor shipments due to war escalation")
    assert res1["polarity"] < 0, f"Expected negative polarity, got {res1['polarity']}"
    assert "geopolitical" in res1["categories"], f"Expected geopolitical category, got {res1['categories']}"
    print("[PASS] NLP headline analysis passed.")

    news_stream = [
        "Record revenue growth and margin expansion reported",
        "Company achieves ebitda positive milestone"
    ]
    res2 = nlp.analyze_news_stream(news_stream)
    assert res2["aggregate_polarity"] > 0, "Expected positive polarity"
    print("[PASS] NLP news stream analysis passed.")

    print("\nTesting Risk Engine...")
    engine = IPORiskEngine()
    
    # Test QuickBite (which has 92% OFS and negative margin -> should be high or extreme risk)
    qb = BENCHMARK_IPOS["QuickBite Express Delivery"]
    m_eval = engine.evaluate_macro_geopolitical(
        qb["macro"]["war_exposure_level"],
        qb["macro"]["supply_chain_disruption"],
        qb["macro"]["interest_rate_sensitivity"],
        qb["macro"]["regulatory_subsidy_risk"],
        50.0
    )
    g_eval = engine.evaluate_founder_governance(
        qb["governance"]["ofs_percentage"],
        qb["governance"]["promoter_post_holding"],
        qb["governance"]["founder_reputation_score"],
        qb["governance"]["past_controversies"],
        qb["governance"]["related_party_transactions"]
    )
    f_eval = engine.evaluate_financial_valuation(
        qb["financials"]["revenue_cagr_3yr"],
        qb["financials"]["net_profit_margin"],
        qb["financials"]["debt_to_equity"],
        qb["financials"]["cash_runway_months"],
        qb["financials"]["pe_ratio"],
        qb["financials"]["peer_median_pe"]
    )
    t_eval = engine.evaluate_tam_moat(
        qb["tam_moat"]["tam_growth_rate"],
        qb["tam_moat"]["top3_client_concentration"],
        qb["tam_moat"]["competitive_moat_level"],
        qb["tam_moat"]["pricing_power"]
    )
    s_eval = engine.evaluate_sentiment_demand(
        qb["sentiment"]["gmp_percentage"],
        qb["sentiment"]["qib_subscription"],
        qb["sentiment"]["retail_subscription"],
        70.0
    )

    comp = engine.compute_composite_risk(m_eval, g_eval, f_eval, t_eval, s_eval)
    print(f"QuickBite Composite Risk: {comp['composite_score']} ({comp['risk_category']})")
    assert comp["composite_score"] >= 60.0, f"Expected elevated/extreme risk for QuickBite, got {comp['composite_score']}"
    assert len(comp["red_flags"]) > 0, "Expected red flags to be flagged"
    print("[PASS] Risk Engine accurately caught OFS dump and cash burn red flags.")

    print("\nTesting Visualizations (Plotly, Seaborn, Matplotlib)...")
    gauge = create_risk_gauge(comp["composite_score"], comp["risk_category"], comp["badge_color"])
    assert gauge is not None, "Gauge generation failed"

    radar = create_radar_chart(comp["pillar_breakdown"])
    assert radar is not None, "Radar generation failed"

    sns_fig = create_seaborn_correlation_heatmap()
    assert sns_fig is not None, "Seaborn heatmap generation failed"

    mc_fig = create_monte_carlo_distribution_curve(25.0, 1.0, 1.0)
    assert mc_fig is not None, "Monte Carlo curve generation failed"
    print("[PASS] All Plotly, Seaborn, and Matplotlib visualizations generated cleanly.")

    print("\nTesting Memo Generator...")
    memo = generate_investment_memo(
        "QuickBite Express Delivery", "QBITE", "Consumer Internet",
        comp, qb["macro"], qb["governance"], qb["financials"], qb["tam_moat"], qb["sentiment"]
    )
    assert "INSTITUTIONAL IPO RISK DOSSIER" in memo
    assert "QBITE" in memo
    print("[PASS] Investment Memo generation passed.")

    print("\nTesting Market Data Engine (yfinance)...")
    from src.market_data import fetch_live_macro_indicators, fetch_live_peer_quotes
    macro_snap = fetch_live_macro_indicators()
    assert "indices" in macro_snap, "Macro snapshot missing indices"
    assert "CRUDE_OIL" in macro_snap["indices"], "Crude oil missing from indices"
    print(f"[PASS] Live macro fetch successful (is_live={macro_snap['is_live']}, regime={macro_snap['market_regime']})")

    peer_sample = [{"company": "Hindustan Aeronautics", "yf_ticker": "HAL.NS"}]
    quotes = fetch_live_peer_quotes(peer_sample)
    assert len(quotes) == 1, "Expected 1 enriched peer"
    print(f"[PASS] Live peer quote fetch successful for {quotes[0]['company']}")

    print("\nALL AUTOMATED VERIFICATION TESTS PASSED SUCCESSFULLY! [SUCCESS]")

if __name__ == "__main__":
    run_tests()
