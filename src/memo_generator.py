"""
AI Investment Memo & Risk Dossier Generator
Synthesizes all quantitative metrics, NLP threat analysis, governance audits,
and scenario sensitivities into an institutional-grade investment report.
Standardized for Indian equity markets (INR / ₹) with zero emojis.
"""

from typing import Dict, Any
from datetime import datetime


def generate_investment_memo(
    company_name: str,
    ticker: str,
    sector: str,
    composite_res: Dict[str, Any],
    macro_data: Dict[str, Any],
    gov_data: Dict[str, Any],
    fin_data: Dict[str, Any],
    tam_data: Dict[str, Any],
    sent_data: Dict[str, Any],
    scenario_notes: str = "Standard Indian Market Conditions"
) -> str:
    """
    Generates a structured, professional markdown memo ready for export or download.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    score = composite_res["composite_score"]
    category = composite_res["risk_category"]
    verdict = composite_res["verdict"]
    suitability = composite_res["suitability"]
    pop_prob = composite_res["listing_pop_probability"]
    compounder_score = composite_res["long_term_compounder_score"]
    pillars = composite_res["pillar_breakdown"]
    red_flags = composite_res.get("red_flags", [])

    memo = f"""# INSTITUTIONAL IPO RISK DOSSIER & INVESTMENT MEMO
**Company:** {company_name} ({ticker})  
**Sector:** {sector}  
**Evaluation Date:** {timestamp}  
**Stress Scenario:** {scenario_notes}  

---

## 1. EXECUTIVE VERDICT & RISK RATING

| Metric | Score / Status | Assessment |
| :--- | :--- | :--- |
| **Composite Risk Index** | **{score} / 100** | **{category}** |
| **Primary Recommendation** | **{verdict}** | Actionable Investment Stance |
| **Listing Day Pop Probability** | **{pop_prob}%** | Short-Term Subscription Gain Probability |
| **3-Year Compounder Potential** | **{compounder_score}%** | Long-Term Balance Sheet Compounding Rating |
| **Investor Suitability** | *{suitability}* | Portfolio Alignment |

---

## 2. FIVE-PILLAR RISK BREAKDOWN (0 = Safe, 100 = Critical Risk)

1. **Macro & Geopolitical Friction:** `{pillars.get('Macro & Geopolitical', 'N/A')}/100`  
   - War Zone Exposure: `{macro_data.get('war_exposure_level', 'N/A')}`  
   - Supply Chain Disruption Index: `{macro_data.get('supply_chain_disruption', 'N/A')}/10`  
   - Interest Rate Sensitivity: `{macro_data.get('interest_rate_sensitivity', 'N/A')}`  

2. **Founder & Governance Quality:** `{pillars.get('Founder & Governance', 'N/A')}/100`  
   - Offer For Sale (OFS): `{gov_data.get('ofs_percentage', 'N/A')}%` (Cash-out vs Fresh Capital)  
   - Post-IPO Promoter Holding: `{gov_data.get('promoter_post_holding', 'N/A')}%`  
   - Founder Track Record & Integrity: `{gov_data.get('founder_reputation_score', 'N/A')}/10`  

3. **Financial Health & Valuation:** `{pillars.get('Financials & Valuation', 'N/A')}/100`  
   - 3-Year Revenue CAGR: `{fin_data.get('revenue_cagr_3yr', 'N/A')}%`  
   - Net Profit Margin: `{fin_data.get('net_profit_margin', 'N/A')}%`  
   - Debt-to-Equity: `{fin_data.get('debt_to_equity', 'N/A')}x`  
   - P/E Ratio: `{fin_data.get('pe_ratio', 'N/A')}x` (vs Peer Median `{fin_data.get('peer_median_pe', 'N/A')}x`)  

4. **TAM & Competitive Moat:** `{pillars.get('TAM & Competitive Moat', 'N/A')}/100`  
   - TAM Growth Rate: `{tam_data.get('tam_growth_rate', 'N/A')}% per annum`  
   - Top 3 Customer Concentration: `{tam_data.get('top3_client_concentration', 'N/A')}%`  
   - Moat Rating: `{tam_data.get('competitive_moat_level', 'N/A')}`  

5. **Public Sentiment & Demand Divergence:** `{pillars.get('Public Sentiment & Demand', 'N/A')}/100`  
   - Grey Market Premium (GMP): `+{sent_data.get('gmp_percentage', 'N/A')}%`  
   - Institutional (QIB) Subscription: `{sent_data.get('qib_subscription', 'N/A')}x`  
   - Retail Subscription Multiplier: `{sent_data.get('retail_subscription', 'N/A')}x`  

---

## 3. AUDIT RED FLAGS & SENSITIVITY VULNERABILITIES
"""
    if red_flags:
        for idx, flag in enumerate(red_flags, 1):
            memo += f"\n- **Flag {idx}:** {flag}"
    else:
        memo += "\n- *No acute operational or governance red flags identified under current baseline conditions.*"

    memo += f"""

---

## 4. STRATEGIC INVESTOR DECISION FRAMEWORK
- **Listing Gains Strategy:** If listing pop probability is high (>65%) but long-term compounder score is low (<40%), consider booking profits within the first 48 hours post-listing to avoid post-lockup VC selling pressure.
- **Fundamental Compounding Strategy:** If compounder score is high (>65%) with clean governance (<30% OFS, high promoter stake), allocate capital for a multi-year horizon regardless of short-term macroeconomic market gyrations.
- **Capital Preservation Directive:** If composite risk exceeds 68/100, refrain from subscription and wait for price discovery and secondary market earnings stabilization.

*Generated autonomously by IPOSentry / IPO Risk Analyzer (AI & Data Science System).*
"""
    return memo
