"""
Financial & Geopolitical NLP Sentiment Analyzer
Evaluates news headlines, geopolitical developments, policy announcements,
and social buzz to extract risk polarity, threat vectors, and sentiment divergence.
"""

import re
from typing import Dict, List, Any


# Domain-specific financial, geopolitical, and governance lexicons
GEOPOLITICAL_RISK_TERMS = {
    # High negative / escalation
    "war": -0.85, "invasion": -0.90, "missile": -0.85, "sanction": -0.75, "embargo": -0.75,
    "blockade": -0.80, "conflict": -0.70, "strait": -0.60, "tensions": -0.50, "disruption": -0.65,
    "chokepoint": -0.70, "military": -0.55, "escalation": -0.75, "retaliation": -0.80,
    "tariffs": -0.60, "trade war": -0.80, "export ban": -0.85, "national security": -0.40,
    # Positive / de-escalation
    "peace treaty": 0.80, "ceasefire": 0.75, "diplomacy": 0.60, "trade pact": 0.70,
    "defense procurement": 0.65, "alliance": 0.50, "bilateral accord": 0.60
}

MACRO_POLICY_TERMS = {
    "rate hike": -0.70, "inflation spike": -0.75, "tightening": -0.60, "recession": -0.85,
    "liquidity squeeze": -0.75, "currency plunge": -0.80, "stagflation": -0.90, "capital flight": -0.80,
    "rate cut": 0.60, "stimulus": 0.70, "easing": 0.55, "soft landing": 0.65, "economic rebound": 0.75,
    "fdi surge": 0.70, "tax incentive": 0.65, "subsidy approval": 0.60
}

GOVERNANCE_TERMS = {
    "fraud": -0.95, "investigation": -0.85, "scandal": -0.90, "resigned": -0.65, "whistleblower": -0.80,
    "litigation": -0.70, "sebi probe": -0.90, "sec probe": -0.90, "promoter pledge": -0.75,
    "siphoning": -0.95, "related party": -0.65, "accounting irregularity": -0.90, "conflict of interest": -0.75,
    "clean audit": 0.80, "board independence": 0.70, "corporate governance award": 0.75,
    "strong leadership": 0.65, "promoter buying": 0.80, "transparent disclosure": 0.70
}

FINANCIAL_SENTIMENT_TERMS = {
    "profit surge": 0.85, "record revenue": 0.80, "margin expansion": 0.75, "ebitda positive": 0.70,
    "debt reduction": 0.75, "cash flow positive": 0.80, "market leader": 0.65, "patent granted": 0.60,
    "cash burn": -0.80, "revenue decline": -0.85, "loss widening": -0.80, "high leverage": -0.75,
    "covenant breach": -0.90, "customer churn": -0.75, "write-down": -0.70, "down-round": -0.75
}

SOCIAL_DEMAND_TERMS = {
    "oversubscribed": 0.85, "bumper listing": 0.80, "gmp surge": 0.75, "multibagger": 0.70,
    "retail frenzy": 0.50, "institutional backing": 0.80, "anchor investors lock-in": 0.75,
    "dump": -0.80, "exit liquidity": -0.85, "overvalued": -0.75, "boycott": -0.80,
    "gmp crash": -0.85, "undersubscribed": -0.90, "hype bubble": -0.70, "bagholders": -0.75
}


class FinancialNLPAnalyzer:
    """
    Rule and lexicon-based NLP analyzer specifically calibrated for
    IPO prospectuses, news headlines, and retail sentiment.
    """

    def __init__(self):
        self.all_lexicons = {
            "geopolitical": GEOPOLITICAL_RISK_TERMS,
            "macro": MACRO_POLICY_TERMS,
            "governance": GOVERNANCE_TERMS,
            "financial": FINANCIAL_SENTIMENT_TERMS,
            "sentiment_demand": SOCIAL_DEMAND_TERMS,
        }

    def analyze_headline(self, text: str) -> Dict[str, Any]:
        """
        Analyze an individual headline or snippet.
        Returns sentiment score, dominant category, risk level, and detected keywords.
        """
        text_lower = text.lower()
        words = re.findall(r"\b[a-z0-9\-]+\b", text_lower)
        
        scores = []
        detected_categories = []
        detected_keywords = []

        # Check multi-word phrases first, then single words
        for cat_name, lexicon in self.all_lexicons.items():
            cat_hit = False
            for phrase, weight in lexicon.items():
                if " " in phrase:
                    if phrase in text_lower:
                        scores.append(weight)
                        detected_keywords.append((phrase, weight, cat_name))
                        cat_hit = True
                else:
                    if phrase in words:
                        scores.append(weight)
                        detected_keywords.append((phrase, weight, cat_name))
                        cat_hit = True
            if cat_hit:
                detected_categories.append(cat_name)

        if not scores:
            # Fallback simple polarity heuristics
            base_score = 0.0
            if any(w in text_lower for w in ["gain", "bull", "growth", "high", "success"]):
                base_score += 0.3
            if any(w in text_lower for w in ["loss", "bear", "drop", "fall", "slump", "concern"]):
                base_score -= 0.3
            polarity = base_score
        else:
            polarity = sum(scores) / len(scores)

        # Normalize polarity to [-1.0, 1.0]
        polarity = max(-1.0, min(1.0, polarity))

        # Risk level determination: negative polarity implies higher external risk
        if polarity <= -0.4:
            risk_label = "HIGH RISK"
            badge_color = "red"
        elif polarity <= -0.05:
            risk_label = "MODERATE RISK"
            badge_color = "orange"
        elif polarity < 0.3:
            risk_label = "NEUTRAL"
            badge_color = "gray"
        else:
            risk_label = "TAILWIND / POSITIVE"
            badge_color = "green"

        return {
            "text": text,
            "polarity": round(polarity, 2),
            "risk_label": risk_label,
            "badge_color": badge_color,
            "categories": list(set(detected_categories)),
            "detected_keywords": [k[0] for k in detected_keywords]
        }

    def analyze_news_stream(self, headlines: List[str]) -> Dict[str, Any]:
        """
        Analyze a batch of headlines related to an IPO or macro environment.
        """
        if not headlines:
            return {
                "aggregate_polarity": 0.0,
                "sentiment_label": "Neutral",
                "macro_threat_index": 50,
                "breakdown": []
            }

        analyzed_items = [self.analyze_headline(h) for h in headlines]
        avg_polarity = sum(item["polarity"] for item in analyzed_items) / len(analyzed_items)
        
        # Threat index from 0 to 100 (where 100 is severe negative macro threat)
        # Polarity of -1.0 -> Threat 100, Polarity of +1.0 -> Threat 0
        macro_threat_index = int(np_clip(50 - (avg_polarity * 50), 0, 100))

        if avg_polarity < -0.3:
            sentiment_label = "Strong Bearish / High Headwinds"
        elif avg_polarity < -0.05:
            sentiment_label = "Mild Caution"
        elif avg_polarity < 0.25:
            sentiment_label = "Balanced / Neutral"
        else:
            sentiment_label = "Bullish / Strong Tailwinds"

        return {
            "aggregate_polarity": round(avg_polarity, 2),
            "sentiment_label": sentiment_label,
            "macro_threat_index": macro_threat_index,
            "total_headlines": len(headlines),
            "breakdown": analyzed_items
        }

    def analyze_social_buzz(self, buzz_items: List[str], qib_sub: float, retail_sub: float) -> Dict[str, Any]:
        """
        Calculates social retail sentiment and evaluates divergence with institutional demand.
        Divergence between extreme retail hype and weak institutional interest is a notorious red flag!
        """
        stream_res = self.analyze_news_stream(buzz_items)
        retail_polarity = stream_res["aggregate_polarity"]

        # Institutional vs Retail Divergence Check
        divergence_flag = False
        divergence_message = "Retail and Institutional sentiment are aligned."
        
        if retail_sub > 15.0 and qib_sub < 2.0:
            divergence_flag = True
            divergence_message = "CRITICAL WARNING: Extreme retail frenzy (>15x) but smart money (QIB <2x) is staying away. High risk of retail exit-liquidity trap!"
        elif retail_polarity > 0.4 and qib_sub < 1.5:
            divergence_flag = True
            divergence_message = "CAUTION: Euphoric social media hype contrasts with tepid institutional subscription."
        elif qib_sub > 25.0 and retail_polarity < 0.0:
            divergence_message = "BULLISH ANOMALY: Heavy institutional accumulation despite cautious retail buzz (smart money conviction)."

        return {
            "retail_sentiment_score": round((retail_polarity + 1.0) * 50, 1), # 0 to 100 scale
            "retail_polarity": retail_polarity,
            "divergence_flag": divergence_flag,
            "divergence_message": divergence_message,
            "sentiment_label": stream_res["sentiment_label"],
            "buzz_breakdown": stream_res["breakdown"]
        }


def np_clip(val, min_v, max_v):
    return max(min_v, min(max_v, val))
