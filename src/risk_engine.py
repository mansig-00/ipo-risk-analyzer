"""
IPO Multi-Factor Quantitative & Qualitative Risk Engine
Integrates Macro/Geopolitical, Governance, Financial, Moat, and Sentiment metrics
to synthesize a Composite Risk Score (0-100) and actionable investor recommendations.
"""

from typing import Dict, List, Any


class IPORiskEngine:
    """
    Evaluates IPO risk through 5 specialized pillar scoring models:
    Pillar 1: Macro & Geopolitical Headwinds (20%)
    Pillar 2: Founder & Corporate Governance (25%)
    Pillar 3: Financial Health & Valuation (25%)
    Pillar 4: TAM & Competitive Moat (15%)
    Pillar 5: Public Sentiment & Demand Divergence (15%)
    """

    def __init__(self, weights: Dict[str, float] = None):
        self.weights = weights or {
            "macro_geopolitical": 0.20,
            "founder_governance": 0.25,
            "financial_valuation": 0.25,
            "tam_moat": 0.15,
            "sentiment_demand": 0.15,
        }

    def evaluate_macro_geopolitical(
        self,
        war_exposure_level: str,       # "None", "Low", "Moderate", "Severe"
        supply_chain_disruption: float, # 0 to 10
        interest_rate_sensitivity: str, # "Low", "Medium", "High"
        regulatory_subsidy_risk: float, # 0 to 10
        news_macro_threat_index: float  # 0 to 100 from NLP
    ) -> Dict[str, Any]:
        """
        Scores macro, war, and political exposure. Higher score = Higher Risk (0 to 100).
        """
        war_map = {"None": 10.0, "Low": 30.0, "Moderate": 65.0, "Severe": 95.0}
        rate_map = {"Low": 15.0, "Medium": 45.0, "High": 85.0}

        w_score = war_map.get(war_exposure_level, 40.0)
        s_score = supply_chain_disruption * 10.0
        r_score = rate_map.get(interest_rate_sensitivity, 45.0)
        p_score = regulatory_subsidy_risk * 10.0
        n_score = news_macro_threat_index

        # Weighted calculation
        score = (w_score * 0.30) + (s_score * 0.20) + (r_score * 0.20) + (p_score * 0.15) + (n_score * 0.15)
        score = round(max(0.0, min(100.0, score)), 1)

        insights = []
        if war_exposure_level in ["Moderate", "Severe"]:
            insights.append(f"Significant geopolitical exposure: Raw material routes or key markets vulnerable to active conflict zones.")
        if rate_map.get(interest_rate_sensitivity, 0) >= 80:
            insights.append("High sensitivity to central bank interest rate hikes; unprofitable growth or high debt multiple compression danger.")
        if regulatory_subsidy_risk >= 7:
            insights.append("High regulatory dependency: Earnings vulnerable to shifts in government subsidies or political policy changes.")

        return {
            "score": score,
            "level": self._classify_score(score),
            "insights": insights
        }

    def evaluate_founder_governance(
        self,
        ofs_percentage: float,         # 0 to 100 (% of IPO that is Offer for Sale)
        promoter_post_holding: float,  # 0 to 100 (% retained post IPO)
        founder_reputation_score: float, # 0 to 10 (10 is immaculate, 0 is tainted)
        past_controversies: bool,
        related_party_transactions: float # 0 to 10 (10 is high volume)
    ) -> Dict[str, Any]:
        """
        Evaluates promoter skin in the game, integrity, and capital allocation.
        Higher score = Higher Risk (0 to 100).
        """
        # OFS risk: >75% OFS is heavy promoter cash-out (red flag); <20% means fresh capital entering company
        if ofs_percentage >= 85:
            ofs_risk = 95.0
        elif ofs_percentage >= 65:
            ofs_risk = 75.0
        elif ofs_percentage >= 40:
            ofs_risk = 50.0
        else:
            ofs_risk = 20.0

        # Promoter holding post IPO: <25% is high risk (promoter loss of control), >51% is solid
        if promoter_post_holding < 20:
            promoter_risk = 90.0
        elif promoter_post_holding < 40:
            promoter_risk = 60.0
        elif promoter_post_holding < 55:
            promoter_risk = 35.0
        else:
            promoter_risk = 15.0

        # Founder reputation & controversies
        rep_risk = (10.0 - founder_reputation_score) * 10.0
        if past_controversies:
            rep_risk = min(100.0, rep_risk + 25.0)

        rpt_risk = related_party_transactions * 10.0

        score = (ofs_risk * 0.35) + (promoter_risk * 0.25) + (rep_risk * 0.25) + (rpt_risk * 0.15)
        score = round(max(0.0, min(100.0, score)), 1)

        insights = []
        if ofs_percentage >= 80:
            insights.append(f"CRITICAL: {ofs_percentage}% Offer For Sale. Existing VCs/Promoters are cashing out rather than funding business growth.")
        if promoter_post_holding < 30:
            insights.append(f"Low promoter skin in the game ({promoter_post_holding}% post-issue). Potential governance alignment risk.")
        if past_controversies:
            insights.append("Historical regulatory or founder legal controversies present on track record.")

        return {
            "score": score,
            "level": self._classify_score(score),
            "insights": insights
        }

    def evaluate_financial_valuation(
        self,
        revenue_cagr_3yr: float,       # % (e.g. 35.0)
        net_profit_margin: float,      # % (e.g. -12.5 or +18.0)
        debt_to_equity: float,         # ratio (e.g. 0.4 or 2.8)
        cash_runway_months: float,     # months (e.g. 14.0 or 99.0 if profitable)
        pe_ratio: float,               # Price to Earnings (e.g. 45.0)
        peer_median_pe: float          # Industry benchmark P/E (e.g. 30.0)
    ) -> Dict[str, Any]:
        """
        Evaluates balance sheet resilience, profitability, and valuation pricing.
        Higher score = Higher Risk (0 to 100).
        """
        # Revenue Growth Risk (Negative or low growth = high risk)
        if revenue_cagr_3yr <= 0:
            rev_risk = 90.0
        elif revenue_cagr_3yr < 10:
            rev_risk = 70.0
        elif revenue_cagr_3yr < 25:
            rev_risk = 40.0
        else:
            rev_risk = 15.0

        # Profitability Risk
        if net_profit_margin < -25:
            profit_risk = 95.0
        elif net_profit_margin < 0:
            profit_risk = 75.0
        elif net_profit_margin < 10:
            profit_risk = 40.0
        else:
            profit_risk = 15.0

        # Debt / Balance Sheet Risk
        if debt_to_equity > 2.5:
            debt_risk = 90.0
        elif debt_to_equity > 1.2:
            debt_risk = 60.0
        elif debt_to_equity > 0.5:
            debt_risk = 35.0
        else:
            debt_risk = 10.0

        # Runway Risk (Only for unprofitable firms)
        if net_profit_margin < 0:
            if cash_runway_months < 12:
                runway_risk = 95.0
            elif cash_runway_months < 24:
                runway_risk = 65.0
            else:
                runway_risk = 40.0
        else:
            runway_risk = 10.0

        # Valuation Premium vs Industry Median
        if peer_median_pe > 0 and pe_ratio > 0:
            premium_pct = ((pe_ratio - peer_median_pe) / peer_median_pe) * 100.0
            if premium_pct > 80:
                val_risk = 90.0
            elif premium_pct > 40:
                val_risk = 70.0
            elif premium_pct > 10:
                val_risk = 50.0
            elif premium_pct > -15:
                val_risk = 35.0
            else:
                val_risk = 15.0
        elif pe_ratio < 0: # Negative earnings (loss making)
            val_risk = 80.0
        else:
            val_risk = 50.0

        score = (rev_risk * 0.20) + (profit_risk * 0.25) + (debt_risk * 0.20) + (runway_risk * 0.15) + (val_risk * 0.20)
        score = round(max(0.0, min(100.0, score)), 1)

        insights = []
        if net_profit_margin < 0:
            insights.append(f"Company is loss-making (Net Margin {net_profit_margin}%). Runway estimated at ~{int(cash_runway_months)} months.")
        if debt_to_equity > 2.0:
            insights.append(f"High leverage (D/E {debt_to_equity}x): Elevated interest burden risks diluting future earnings.")
        if pe_ratio > 0 and peer_median_pe > 0 and pe_ratio > (peer_median_pe * 1.4):
            insights.append(f"Demanding valuation: Priced at {pe_ratio}x P/E vs industry median of {peer_median_pe}x (priced for perfection).")

        return {
            "score": score,
            "level": self._classify_score(score),
            "insights": insights
        }

    def evaluate_tam_moat(
        self,
        tam_growth_rate: float,        # Industry TAM annual growth %
        top3_client_concentration: float, # % revenue from top 3 clients
        competitive_moat_level: str,   # "Weak / None", "Moderate", "Strong Network/Patents"
        pricing_power: str             # "Price Taker", "Moderate", "High Pricing Power"
    ) -> Dict[str, Any]:
        """
        Evaluates market size runway, client dependency, and competitive moat.
        Higher score = Higher Risk (0 to 100).
        """
        tam_risk = 80.0 if tam_growth_rate < 8 else (45.0 if tam_growth_rate < 18 else 15.0)

        # Concentration risk (>40% from top 3 is serious client dependency)
        if top3_client_concentration > 60:
            conc_risk = 90.0
        elif top3_client_concentration > 40:
            conc_risk = 70.0
        elif top3_client_concentration > 25:
            conc_risk = 45.0
        else:
            conc_risk = 15.0

        moat_map = {"Weak / None": 85.0, "Moderate": 45.0, "Strong Network/Patents": 15.0}
        power_map = {"Price Taker": 85.0, "Moderate": 45.0, "High Pricing Power": 15.0}

        moat_risk = moat_map.get(competitive_moat_level, 50.0)
        power_risk = power_map.get(pricing_power, 50.0)

        score = (tam_risk * 0.20) + (conc_risk * 0.35) + (moat_risk * 0.25) + (power_risk * 0.20)
        score = round(max(0.0, min(100.0, score)), 1)

        insights = []
        if top3_client_concentration > 45:
            insights.append(f"High client concentration: Top 3 clients generate {top3_client_concentration}% of total revenue.")
        if competitive_moat_level == "Weak / None":
            insights.append("Low technological or brand barrier: Susceptible to aggressive commoditization by competitors.")

        return {
            "score": score,
            "level": self._classify_score(score),
            "insights": insights
        }

    def evaluate_sentiment_demand(
        self,
        gmp_percentage: float,         # Grey Market Premium % (e.g. +45% or -5%)
        qib_subscription: float,       # Times subscribed (e.g. 42.5x)
        retail_subscription: float,    # Times subscribed (e.g. 18.2x)
        social_buzz_sentiment: float   # 0 to 100 (from NLP)
    ) -> Dict[str, Any]:
        """
        Evaluates market demand, GMP momentum, and retail vs institutional divergence.
        Higher score = Higher Risk (0 to 100).
        """
        # GMP Risk (Negative or sub-5% GMP means weak listing interest; extreme >100% GMP can be speculative bubble)
        if gmp_percentage < 0:
            gmp_risk = 95.0
        elif gmp_percentage < 10:
            gmp_risk = 70.0
        elif gmp_percentage <= 60:
            gmp_risk = 25.0
        else:
            gmp_risk = 50.0 # Extreme frenzy has volatility risk

        # Subscription demand risk
        if qib_subscription < 1.0:
            sub_risk = 90.0
        elif qib_subscription < 5.0:
            sub_risk = 60.0
        elif qib_subscription < 20.0:
            sub_risk = 30.0
        else:
            sub_risk = 15.0

        # Divergence Trap (Retail high, Institutional zero)
        divergence_penalty = 0.0
        if retail_subscription > 15.0 and qib_subscription < 2.0:
            divergence_penalty = 30.0

        # Sentiment inverse (low public sentiment = higher risk)
        sentiment_risk = 100.0 - social_buzz_sentiment

        score = (gmp_risk * 0.35) + (sub_risk * 0.35) + (sentiment_risk * 0.30) + divergence_penalty
        score = round(max(0.0, min(100.0, score)), 1)

        insights = []
        if gmp_percentage < 5:
            insights.append(f"Subdued Grey Market Premium ({gmp_percentage}%): Indicates weak listing day demand.")
        if divergence_penalty > 0:
            insights.append("Severe Demand Divergence: Retail is overbidding while Institutional (QIB) smart money has shown reluctance.")

        return {
            "score": score,
            "level": self._classify_score(score),
            "insights": insights
        }

    def compute_composite_risk(
        self,
        macro_eval: Dict[str, Any],
        gov_eval: Dict[str, Any],
        fin_eval: Dict[str, Any],
        tam_eval: Dict[str, Any],
        sent_eval: Dict[str, Any],
        scenario_multiplier: float = 1.0 # Stress test adjustment
    ) -> Dict[str, Any]:
        """
        Aggregates all 5 pillars into an institutional Composite Risk Score (0-100),
        predicts listing pop probability, 3-yr compounder viability, and issues the investment verdict.
        """
        raw_composite = (
            (macro_eval["score"] * self.weights["macro_geopolitical"]) +
            (gov_eval["score"] * self.weights["founder_governance"]) +
            (fin_eval["score"] * self.weights["financial_valuation"]) +
            (tam_eval["score"] * self.weights["tam_moat"]) +
            (sent_eval["score"] * self.weights["sentiment_demand"])
        )

        composite_score = round(min(100.0, max(0.0, raw_composite * scenario_multiplier)), 1)

        # Decision classification
        if composite_score <= 28:
            risk_category = "LOW RISK"
            badge_color = "#10B981" # Emerald Green
            verdict = "STRONG SUBSCRIBE (High Fundamental Conviction)"
            suitability = "Suitable for Conservative, Long-Term, and Quality Compounder Investors."
        elif composite_score <= 48:
            risk_category = "MODERATE RISK"
            badge_color = "#F59E0B" # Amber
            verdict = "SUBSCRIBE WITH DISCIPLINE (Growth with Manageable Risks)"
            suitability = "Suitable for Growth and Balanced Risk Portfolios."
        elif composite_score <= 68:
            risk_category = "HIGH RISK"
            badge_color = "#F97316" # Coral / Orange
            verdict = "LISTING GAINS ONLY / CAUTION ADVISED"
            suitability = "Strictly for agile momentum traders; avoid holding long-term without margin of safety."
        else:
            risk_category = "EXTREME SPECULATIVE RISK"
            badge_color = "#EF4444" # Red
            verdict = "AVOID / PASS (Capital Preservation Danger)"
            suitability = "Not recommended; elevated probability of capital destruction post-listing."

        # Compute Listing Day Pop Probability vs 3-Year Compounder Potential
        # Listing day pop is heavily driven by Sentiment & GMP (low sent_risk = high pop)
        listing_pop_prob = round(max(5.0, min(95.0, 100.0 - (sent_eval["score"] * 0.70) - (fin_eval["score"] * 0.30))), 1)
        
        # 3-Year compounder depends fundamentally on Governance, Financials, and Moat
        compounder_score = round(max(5.0, min(95.0, 100.0 - (gov_eval["score"] * 0.40) - (fin_eval["score"] * 0.40) - (tam_eval["score"] * 0.20))), 1)

        # Collect Red Flags and Green Flags across pillars
        all_insights = (
            macro_eval.get("insights", []) +
            gov_eval.get("insights", []) +
            fin_eval.get("insights", []) +
            tam_eval.get("insights", []) +
            sent_eval.get("insights", [])
        )

        return {
            "composite_score": composite_score,
            "risk_category": risk_category,
            "badge_color": badge_color,
            "verdict": verdict,
            "suitability": suitability,
            "listing_pop_probability": listing_pop_prob,
            "long_term_compounder_score": compounder_score,
            "pillar_breakdown": {
                "Macro & Geopolitical": macro_eval["score"],
                "Founder & Governance": gov_eval["score"],
                "Financials & Valuation": fin_eval["score"],
                "TAM & Competitive Moat": tam_eval["score"],
                "Public Sentiment & Demand": sent_eval["score"]
            },
            "red_flags": all_insights
        }

    def _classify_score(self, score: float) -> str:
        if score <= 30:
            return "Low Risk"
        elif score <= 55:
            return "Moderate Risk"
        elif score <= 75:
            return "Elevated Risk"
        else:
            return "Extreme Risk"
