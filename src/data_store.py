"""
IPO Benchmark Data Store & Case Studies
Pre-populated realistic market profiles representing critical IPO archetypes:
1. NeuralFlow AI Cloud (High valuation, semiconductor supply chain & tech-war sensitivity)
2. IronShield Defense Dynamics (Defense contractor, direct war & geopolitical tailwinds, single-client risk)
3. QuickBite Express (92% OFS VC cash-out, negative EBITDA, euphoric retail sentiment trap)
4. Solaris Clean Energy (Capital intensive, high debt load, interest rate & government policy sensitive)
5. HealthPulse Diagnostics (Profitable compounder, clean promoter record, modest debt, low risk)
"""

from typing import Dict, Any, List

BENCHMARK_IPOS: Dict[str, Dict[str, Any]] = {
    "NeuralFlow AI Cloud": {
        "ticker": "NFLOW",
        "sector": "Enterprise AI & Cloud Infrastructure",
        "description": "Provider of distributed AI training clusters, LLM inference endpoints, and GPU cloud infrastructure.",
        "issue_size_cr": 4800,
        "price_band": "₹820 - ₹865",
        # Pillar 1: Macro & Geopolitical
        "macro": {
            "war_exposure_level": "Moderate",
            "supply_chain_disruption": 7.5, # Heavy reliance on Taiwan semiconductor foundry & export permits
            "interest_rate_sensitivity": "High", # Unprofitable tech takes valuation hits during rate hikes
            "regulatory_subsidy_risk": 5.0,
            "news_headlines": [
                "Geopolitical tensions escalate around semiconductor shipping straits; supply chain disruption feared.",
                "US and allied trade sanctions place new export controls on high-end AI accelerator chips.",
                "Central bank indicates interest rate cuts postponed due to sticky inflation.",
                "Cloud infrastructure spending hits record quarterly highs across Fortune 500 enterprises."
            ]
        },
        # Pillar 2: Founder & Governance
        "governance": {
            "founder_name": "Dr. Aarav Mehta (Ex-Stanford AI Lab, 2nd venture)",
            "ofs_percentage": 35.0, # Healthy: 65% is fresh issue funding GPU procurement
            "promoter_post_holding": 46.5,
            "founder_reputation_score": 8.5,
            "past_controversies": False,
            "related_party_transactions": 2.5
        },
        # Pillar 3: Financials & Valuation
        "financials": {
            "revenue_cagr_3yr": 84.0, # Rapid revenue growth
            "net_profit_margin": -8.5, # Slightly unprofitable / reinvesting
            "debt_to_equity": 0.45,
            "cash_runway_months": 28.0,
            "pe_ratio": -1.0, # Loss-making
            "ps_ratio": 16.5,
            "peer_median_pe": 45.0,
            "peer_median_ps": 9.2,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 320, "ebitda_cr": -95},
                {"year": "FY23", "revenue_cr": 680, "ebitda_cr": -60},
                {"year": "FY24", "revenue_cr": 1250, "ebitda_cr": -35}
            ]
        },
        # Pillar 4: TAM & Moat
        "tam_moat": {
            "tam_growth_rate": 28.5,
            "top3_client_concentration": 34.0,
            "competitive_moat_level": "Strong Network/Patents",
            "pricing_power": "High Pricing Power"
        },
        # Pillar 5: Sentiment & Demand
        "sentiment": {
            "gmp_percentage": 52.0, # Strong listing expectation
            "qib_subscription": 38.5,
            "retail_subscription": 24.0,
            "social_buzz": [
                "Next NVIDIA of the emerging markets? Huge hype around NeuralFlow IPO.",
                "Oversubscription numbers surging on Day 2 as mutual funds line up.",
                "Retail frenzy kicking off on investor Telegram channels.",
                "Watch out for GPU supply chain bottlenecks if Taiwan tensions heat up."
            ]
        },
        "peer_comparison": [
            {"company": "NeuralFlow (IPO)", "ev_sales": 16.5, "rev_growth": 84.0, "net_margin": -8.5},
            {"company": "Datacore Tech (Snowflake)", "ev_sales": 11.2, "rev_growth": 42.0, "net_margin": 6.2, "yf_ticker": "SNOW"},
            {"company": "CloudMatrix (NVIDIA)", "ev_sales": 8.5, "rev_growth": 25.0, "net_margin": 14.5, "yf_ticker": "NVDA"},
            {"company": "Synapse Compute (Palantir)", "ev_sales": 13.0, "rev_growth": 55.0, "net_margin": 2.0, "yf_ticker": "PLTR"}
        ]
    },

    "IronShield Defense Dynamics": {
        "ticker": "ISHIELD",
        "sector": "Aerospace & Defense Equipment",
        "description": "Manufacturer of autonomous counter-drone systems, missile guidance sub-assemblies, and tactical electronic warfare pods.",
        "issue_size_cr": 2200,
        "price_band": "₹440 - ₹465",
        # Pillar 1: Macro & Geopolitical
        "macro": {
            "war_exposure_level": "None", # War is actually a revenue catalyst (tailwind) for defense!
            "supply_chain_disruption": 4.0,
            "interest_rate_sensitivity": "Low",
            "regulatory_subsidy_risk": 3.0,
            "news_headlines": [
                "Ongoing global conflicts spark unprecedented spike in military defense budgets worldwide.",
                "National government approves new multi-billion defense modernization procurement program.",
                "Export approvals granted to domestic defense systems manufacturer for friendly nations.",
                "Raw titanium and aerospace alloy prices stabilize after bilateral trade accord."
            ]
        },
        # Pillar 2: Founder & Governance
        "governance": {
            "founder_name": "Maj. Gen. (Retd.) K. R. Nambiar & Tech Consortium",
            "ofs_percentage": 20.0, # 80% fresh issue to build new testing facility
            "promoter_post_holding": 58.0,
            "founder_reputation_score": 9.2,
            "past_controversies": False,
            "related_party_transactions": 1.2
        },
        # Pillar 3: Financials & Valuation
        "financials": {
            "revenue_cagr_3yr": 42.0,
            "net_profit_margin": 17.5, # Highly profitable
            "debt_to_equity": 0.22,
            "cash_runway_months": 99.0, # Cash positive
            "pe_ratio": 38.0,
            "ps_ratio": 6.8,
            "peer_median_pe": 44.0,
            "peer_median_ps": 7.5,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 450, "ebitda_cr": 95},
                {"year": "FY23", "revenue_cr": 680, "ebitda_cr": 155},
                {"year": "FY24", "revenue_cr": 920, "ebitda_cr": 218}
            ]
        },
        # Pillar 4: TAM & Moat
        "tam_moat": {
            "tam_growth_rate": 22.0,
            "top3_client_concentration": 78.0, # KEY RED FLAG: 78% revenue from Ministry of Defense
            "competitive_moat_level": "Strong Network/Patents",
            "pricing_power": "Moderate"
        },
        # Pillar 5: Sentiment & Demand
        "sentiment": {
            "gmp_percentage": 34.0,
            "qib_subscription": 52.0, # Very high institutional backing
            "retail_subscription": 18.5,
            "social_buzz": [
                "Defense sector is the strongest structural multi-year theme right now.",
                "Massive order book visibility of 3.8x FY24 revenues.",
                "Top QIB funds putting maximum bids in anchor book.",
                "Risk factor: Monopsony buyer risk if defense budget shifts."
            ]
        },
        "peer_comparison": [
            {"company": "IronShield (IPO)", "ev_sales": 6.8, "rev_growth": 42.0, "net_margin": 17.5},
            {"company": "Bharat Dynamics Ltd", "ev_sales": 9.2, "rev_growth": 22.0, "net_margin": 19.0, "yf_ticker": "BDL.NS"},
            {"company": "Hindustan Aeronautics", "ev_sales": 8.0, "rev_growth": 18.0, "net_margin": 22.5, "yf_ticker": "HAL.NS"},
            {"company": "Bharat Electronics", "ev_sales": 5.5, "rev_growth": 35.0, "net_margin": 14.0, "yf_ticker": "BEL.NS"}
        ]
    },

    "QuickBite Express Delivery": {
        "ticker": "QBITE",
        "sector": "Consumer Internet / Quick Commerce",
        "description": "10-minute grocery and electronics delivery platform operating 950 dark stores in metropolitan cities.",
        "issue_size_cr": 6500,
        "price_band": "₹120 - ₹128",
        # Pillar 1: Macro & Geopolitical
        "macro": {
            "war_exposure_level": "Low",
            "supply_chain_disruption": 3.0,
            "interest_rate_sensitivity": "High", # Severe sensitivity to cheap venture capital drought
            "regulatory_subsidy_risk": 6.5, # Gig worker minimum wage litigation and traffic regulations
            "news_headlines": [
                "Central bank maintains tight monetary liquidity; unprofitable startups face valuation discounts.",
                "Government committee proposes mandatory pension and social security levy on delivery platforms.",
                "Consumer discretionary spending cools down slightly in urban centers.",
                "Intense price-war between three instant delivery apps leads to heavy customer subsidies."
            ]
        },
        # Pillar 2: Founder & Governance (CRITICAL RED FLAG CASE)
        "governance": {
            "founder_name": "Rohan Saxena (Early VC syndicate backed)",
            "ofs_percentage": 92.0, # 92% OFFER FOR SALE: Early investors dumping their bags!
            "promoter_post_holding": 14.2, # Founder holds only 14.2%
            "founder_reputation_score": 6.0,
            "past_controversies": True, # Conflict of interest probe in logistics vendor contracts
            "related_party_transactions": 6.8
        },
        # Pillar 3: Financials & Valuation
        "financials": {
            "revenue_cagr_3yr": 68.0,
            "net_profit_margin": -28.5, # Severe cash burn (-28.5% margin)
            "debt_to_equity": 0.85,
            "cash_runway_months": 11.0, # Only 11 months of cash left before IPO
            "pe_ratio": -1.0,
            "ps_ratio": 7.4,
            "peer_median_pe": 55.0,
            "peer_median_ps": 3.2,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 850, "ebitda_cr": -420},
                {"year": "FY23", "revenue_cr": 1650, "ebitda_cr": -680},
                {"year": "FY24", "revenue_cr": 2400, "ebitda_cr": -610}
            ]
        },
        # Pillar 4: TAM & Moat
        "tam_moat": {
            "tam_growth_rate": 35.0,
            "top3_client_concentration": 4.0, # B2C fragmented
            "competitive_moat_level": "Weak / None", # Highly commoditized; customers switch for 5-rupee discounts
            "pricing_power": "Price Taker"
        },
        # Pillar 5: Sentiment & Demand (DIVERGENCE TRAP)
        "sentiment": {
            "gmp_percentage": 14.0,
            "qib_subscription": 1.2, # QIB institutional smart money is almost boycotting (<1.2x)
            "retail_subscription": 28.5, # Retail frenzy (>28x)
            "social_buzz": [
                "Everyone is using QuickBite every day, guaranteed multibagger listing!",
                "Look at the influencer ads everywhere on Instagram for the IPO.",
                "Financial analysts warn: 92% OFS is VC exit liquidity at peak retail euphoria.",
                "Dark store unit economics still deeply negative in tier-2 expansion."
            ]
        },
        "peer_comparison": [
            {"company": "QuickBite (IPO)", "ev_sales": 7.4, "rev_growth": 68.0, "net_margin": -28.5},
            {"company": "Zomato Ltd", "ev_sales": 8.8, "rev_growth": 65.0, "net_margin": 3.5, "yf_ticker": "ZOMATO.NS"},
            {"company": "Swiggy Ltd", "ev_sales": 5.2, "rev_growth": 45.0, "net_margin": -6.5, "yf_ticker": "SWIGGY.NS"},
            {"company": "Delhivery Logistics", "ev_sales": 7.1, "rev_growth": 72.0, "net_margin": -2.0, "yf_ticker": "DELHIVERY.NS"}
        ]
    },

    "Solaris Clean Infra": {
        "ticker": "SOLARIS",
        "sector": "Renewable Utilities & Green Hydrogen",
        "description": "Utility-scale solar park developer and EPC contractor with 4.2 GW operational generation assets.",
        "issue_size_cr": 3100,
        "price_band": "₹310 - ₹328",
        # Pillar 1: Macro & Geopolitical
        "macro": {
            "war_exposure_level": "Moderate",
            "supply_chain_disruption": 6.5, # Chinese polysilicon and solar wafer import duty risks
            "interest_rate_sensitivity": "High", # Heavy debt financing makes profit sensitive to bond yields
            "regulatory_subsidy_risk": 8.0, # Dependent on state distribution utility DISCOM power purchase agreements
            "news_headlines": [
                "Government introduces new tariff protections on imported photovoltaic solar cells.",
                "State electricity distribution companies delay power purchase payments by 90 days.",
                "Bond yields rise, elevating refinancing costs for utility infrastructure debt.",
                "National green hydrogen mission announces ₹19,000 Cr financial incentives."
            ]
        },
        # Pillar 2: Founder & Governance
        "governance": {
            "founder_name": "Vikramaditya Singhania & Infrastructure Holdings",
            "ofs_percentage": 42.0,
            "promoter_post_holding": 52.0,
            "founder_reputation_score": 7.2,
            "past_controversies": False,
            "related_party_transactions": 4.5
        },
        # Pillar 3: Financials & Valuation
        "financials": {
            "revenue_cagr_3yr": 29.0,
            "net_profit_margin": 7.8,
            "debt_to_equity": 2.85, # High Debt: 2.85x D/E ratio
            "cash_runway_months": 99.0,
            "pe_ratio": 34.0,
            "ps_ratio": 3.1,
            "peer_median_pe": 28.0,
            "peer_median_ps": 2.6,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 1100, "ebitda_cr": 480},
                {"year": "FY23", "revenue_cr": 1450, "ebitda_cr": 610},
                {"year": "FY24", "revenue_cr": 1820, "ebitda_cr": 790}
            ]
        },
        # Pillar 4: TAM & Moat
        "tam_moat": {
            "tam_growth_rate": 18.0,
            "top3_client_concentration": 54.0, # State utilities concentration
            "competitive_moat_level": "Moderate",
            "pricing_power": "Price Taker"
        },
        # Pillar 5: Sentiment & Demand
        "sentiment": {
            "gmp_percentage": 18.0,
            "qib_subscription": 8.5,
            "retail_subscription": 6.2,
            "social_buzz": [
                "Green energy is a secular multi-decade theme for developing nations.",
                "Debt load is quite heavy, but long-term 25-year PPAs provide steady cash flow.",
                "Retail interest is moderate; not an explosive listing gainer.",
                "Watch out for payment delays from state DISCOMs."
            ]
        },
        "peer_comparison": [
            {"company": "Solaris (IPO)", "ev_sales": 4.8, "rev_growth": 29.0, "net_margin": 7.8},
            {"company": "Tata Power", "ev_sales": 3.6, "rev_growth": 14.0, "net_margin": 8.2, "yf_ticker": "TATAPOWER.NS"},
            {"company": "Adani Green Energy", "ev_sales": 8.5, "rev_growth": 33.0, "net_margin": 9.5, "yf_ticker": "ADANIGREEN.NS"},
            {"company": "NTPC Ltd", "ev_sales": 4.2, "rev_growth": 22.0, "net_margin": 11.0, "yf_ticker": "NTPC.NS"}
        ]
    },

    "HealthPulse Diagnostics": {
        "ticker": "HPULSE",
        "sector": "Healthcare & Pathology Laboratories",
        "description": "Pan-regional diagnostic chain with 180 reference labs, 2,200 collection centers, and specialized genomic testing capabilities.",
        "issue_size_cr": 1650,
        "price_band": "₹680 - ₹715",
        # Pillar 1: Macro & Geopolitical
        "macro": {
            "war_exposure_level": "None", # Immune to war; local non-discretionary healthcare demand
            "supply_chain_disruption": 1.5,
            "interest_rate_sensitivity": "Low",
            "regulatory_subsidy_risk": 2.0,
            "news_headlines": [
                "Preventive wellness health checkups post 24% annual volume growth.",
                "National healthcare policy encourages tier-2 accreditation and quality standards.",
                "Domestic rupee stability preserves medical reagent import margins.",
                "Low geopolitical sensitivity ensures resilient operating cash flows."
            ]
        },
        # Pillar 2: Founder & Governance (QUALITY BENCHMARK)
        "governance": {
            "founder_name": "Dr. Sunita Varma (MD Pathology, 26 years industry tenure)",
            "ofs_percentage": 22.0, # 78% fresh capital used to expand genomic centers
            "promoter_post_holding": 61.5, # Strong skin in the game
            "founder_reputation_score": 9.5,
            "past_controversies": False,
            "related_party_transactions": 0.8
        },
        # Pillar 3: Financials & Valuation (PROFITABLE COMPOUNDER)
        "financials": {
            "revenue_cagr_3yr": 24.5,
            "net_profit_margin": 19.8, # High net margin
            "debt_to_equity": 0.12, # Virtually debt-free
            "cash_runway_months": 99.0, # Highly cash flow positive
            "pe_ratio": 29.5,
            "ps_ratio": 4.9,
            "peer_median_pe": 42.0, # Discounted compared to peers!
            "peer_median_ps": 6.8,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 580, "ebitda_cr": 145},
                {"year": "FY23", "revenue_cr": 720, "ebitda_cr": 188},
                {"year": "FY24", "revenue_cr": 900, "ebitda_cr": 248}
            ]
        },
        # Pillar 4: TAM & Moat
        "tam_moat": {
            "tam_growth_rate": 15.0,
            "top3_client_concentration": 6.0, # Heavily diversified retail B2C walk-in customers
            "competitive_moat_level": "Strong Network/Patents",
            "pricing_power": "High Pricing Power"
        },
        # Pillar 5: Sentiment & Demand
        "sentiment": {
            "gmp_percentage": 26.0,
            "qib_subscription": 32.0,
            "retail_subscription": 12.5,
            "social_buzz": [
                "Cleanest balance sheet IPO of the quarter with reasonable valuation.",
                "Institutional anchor book packed with domestic and foreign mutual funds.",
                "Solid B2C compounding story with zero debt and high ROE.",
                "Listing gains may be modest (+25-30%), but excellent for 3-5 year compounding."
            ]
        },
        "peer_comparison": [
            {"company": "HealthPulse (IPO)", "ev_sales": 4.9, "rev_growth": 24.5, "net_margin": 19.8},
            {"company": "Dr Lal PathLabs", "ev_sales": 8.4, "rev_growth": 14.0, "net_margin": 16.5, "yf_ticker": "LALPATHLAB.NS"},
            {"company": "Metropolis Healthcare", "ev_sales": 6.8, "rev_growth": 16.5, "net_margin": 15.0, "yf_ticker": "METROPOLIS.NS"},
            {"company": "Thyrocare Technologies", "ev_sales": 6.1, "rev_growth": 18.0, "net_margin": 17.2, "yf_ticker": "THYROCARE.NS"}
        ]
    },
    "Reliance Jio Infocomm": {
        "ticker": "JIO",
        "sector": "Digital Ecosystem & 5G Telecom",
        "description": "India's largest digital and telecommunications enterprise with over 475 million subscribers, PAN-India standalone 5G network, JioFiber broadband, enterprise cloud, and native digital platforms.",
        "issue_size_cr": 52000,
        "price_band": "₹480 - ₹510",
        # Pillar 1: Macro & Geopolitical
        "macro": {
            "war_exposure_level": "Low", # Domestic market focus, highly essential consumer infrastructure
            "supply_chain_disruption": 3.0, # Indigenous 5G stack, optical fiber manufactured in India
            "interest_rate_sensitivity": "Low", # Strong domestic cash flows, debt backed by Reliance Industries
            "regulatory_subsidy_risk": 2.0, # High regulatory clarity via TRAI and DoT
            "news_headlines": [
                "Reliance Jio 5G subscriber base crosses 160 million, driving industry-leading ARPU expansion.",
                "TRAI reports uninterrupted mobile subscriber market share gains for Jio across all 22 telecom circles.",
                "Telecom tariff hikes boost operating EBITDA margins and cash flow visibility across sector.",
                "Global technology leaders reaffirm multi-year cloud and enterprise AI collaborations with Jio."
            ]
        },
        # Pillar 2: Founder & Governance
        "governance": {
            "founder_name": "Mukesh D. Ambani & Reliance Industries Ltd (Promoter Group)",
            "ofs_percentage": 18.0, # Very clean: 82% fresh issue funding 5G & AI data centers, minor OFS for early PE funds
            "promoter_post_holding": 67.2, # Very high promoter skin-in-the-game
            "founder_reputation_score": 9.6, # Flagship conglomerate leadership track record
            "past_controversies": False,
            "related_party_transactions": 3.2
        },
        # Pillar 3: Financials & Valuation (MEGA TELECOM COMPOUNDER)
        "financials": {
            "revenue_cagr_3yr": 17.8,
            "net_profit_margin": 18.5, # Highly profitable with expanding operating leverage
            "debt_to_equity": 0.38, # Healthy leverage, high interest coverage ratio (>5.5x)
            "cash_runway_months": 99.0, # High recurring operational cash flows
            "pe_ratio": 36.5,
            "ps_ratio": 6.2,
            "peer_median_pe": 46.0, # Attractively valued relative to global/domestic telecom peers
            "peer_median_ps": 7.4,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 95800, "ebitda_cr": 37600},
                {"year": "FY23", "revenue_cr": 115000, "ebitda_cr": 45300},
                {"year": "FY24", "revenue_cr": 134000, "ebitda_cr": 54200}
            ]
        },
        # Pillar 4: TAM & Moat
        "tam_moat": {
            "tam_growth_rate": 15.5,
            "top3_client_concentration": 1.2, # 475+ million retail consumers, minimal client concentration
            "competitive_moat_level": "High / Monopoly", # Duopoly structure alongside Bharti Airtel
            "pricing_power": "Price Setter" # Industry price setter driving mobile tariff hikes
        },
        # Pillar 5: Sentiment & Demand
        "sentiment": {
            "gmp_percentage": 28.0, # Strong expected listing day demand
            "qib_subscription": 26.5, # Massive sovereign wealth fund and global anchor interest
            "retail_subscription": 16.0, # High retail demand without irrational bull-trap divergence
            "social_buzz": [
                "Anticipated as India's landmark mega-IPO with solid operating profits and cash generation.",
                "Duopoly market structure with Bharti Airtel secures long-term pricing power and ARPU growth.",
                "Massive 475M+ consumer base provides an unmatched distribution highway for cloud, 5G, and AI services.",
                "Institutional QIB allocation heavily oversubscribed by sovereign funds and domestic mutual funds."
            ]
        },
        "peer_comparison": [
            {"company": "Reliance Jio (IPO)", "ev_sales": 6.2, "rev_growth": 17.8, "net_margin": 18.5},
            {"company": "Bharti Airtel", "ev_sales": 7.8, "rev_growth": 14.2, "net_margin": 12.4, "yf_ticker": "BHARTIARTL.NS"},
            {"company": "Tata Communications", "ev_sales": 4.1, "rev_growth": 12.5, "net_margin": 6.8, "yf_ticker": "TATACOMM.NS"},
            {"company": "Vodafone Idea", "ev_sales": 3.2, "rev_growth": 1.8, "net_margin": -26.5, "yf_ticker": "IDEA.NS"}
        ]
    },
    "Lenskart Solutions": {
        "ticker": "LENSKART",
        "sector": "Omnichannel Retail & D2C Eyewear",
        "description": "India's premier vertically integrated omnichannel eyewear brand operating over 2,200 retail stores across India, Southeast Asia, and the Middle East, supported by automated robotic lens manufacturing facilities.",
        "issue_size_cr": 7800,
        "price_band": "₹420 - ₹445",
        # Pillar 1: Macro & Geopolitical
        "macro": {
            "war_exposure_level": "Low", # Domestic consumer retail focus with growing Southeast Asian presence
            "supply_chain_disruption": 4.5, # Optical raw materials and specialized frame procurement
            "interest_rate_sensitivity": "Moderate", # High store rollout capex funded through operating cash flow
            "regulatory_subsidy_risk": 2.0, # Standard retail commercial compliance, zero subsidy reliance
            "news_headlines": [
                "Lenskart expands store network past 2,200 optical centers, reporting robust same-store sales growth.",
                "Consolidation of Japanese retailer Owndays strengthens Southeast Asian operating footprint.",
                "Domestic eyewear sector transition from unorganized opticians to organized branded retail accelerates.",
                "Automated mega-manufacturing plant in Rajasthan drives vertical integration and domestic cost advantages."
            ]
        },
        # Pillar 2: Founder & Governance
        "governance": {
            "founder_name": "Peyush Bansal, Neha Bansal & Amit Chaudhary",
            "ofs_percentage": 38.0, # Balanced: 62% fresh issue for international growth, 38% secondary exit for early venture funds
            "promoter_post_holding": 28.5, # Venture-backed cap table; founders retain active board & operational control
            "founder_reputation_score": 8.8, # Strong entrepreneurial track record and respected consumer brand equity
            "past_controversies": False,
            "related_party_transactions": 2.4
        },
        # Pillar 3: Financials & Valuation (HIGH-GROWTH RETAIL COMPOUNDER)
        "financials": {
            "revenue_cagr_3yr": 42.0, # Rapid revenue expansion across offline stores and digital channels
            "net_profit_margin": 4.2, # Turned EBITDA positive, expanding margins post-Owndays integration
            "debt_to_equity": 0.28, # Minimal debt leverage, strong net cash balance
            "cash_runway_months": 99.0, # Self-sustaining operating cash flows
            "pe_ratio": 65.0, # Premium growth retail multiple
            "ps_ratio": 7.8,
            "peer_median_pe": 55.0,
            "peer_median_ps": 6.8,
            "revenue_history": [
                {"year": "FY22", "revenue_cr": 1618, "ebitda_cr": 169},
                {"year": "FY23", "revenue_cr": 3788, "ebitda_cr": 403},
                {"year": "FY24", "revenue_cr": 5420, "ebitda_cr": 680}
            ]
        },
        # Pillar 4: TAM & Moat
        "tam_moat": {
            "tam_growth_rate": 14.5, # Huge underpenetrated Indian vision correction market (>500M requiring spectacles)
            "top3_client_concentration": 2.0, # Highly diversified B2C retail consumers across India
            "competitive_moat_level": "Strong Brand & Supply Chain", # Vertically integrated lens labs + 2,200 retail stores
            "pricing_power": "Moderate" # Strong brand equity allows tiered pricing (Vincent Chase, John Jacobs)
        },
        # Pillar 5: Sentiment & Demand
        "sentiment": {
            "gmp_percentage": 22.0, # Healthy listing day premium demand
            "qib_subscription": 19.5, # Strong institutional participation from consumer & tech mutual funds
            "retail_subscription": 14.0, # Balanced retail subscription without speculative frenzy
            "social_buzz": [
                "Strong consumer brand recall driven by extensive nationwide retail store presence.",
                "Secular shift from unorganized opticians to organized branded eyewear provides a multi-decade runway.",
                "Valuation is premium, but supported by consistent 40%+ revenue CAGR and positive operating EBITDA.",
                "International operations across Japan and Singapore diversify geographic revenue base."
            ]
        },
        "peer_comparison": [
            {"company": "Lenskart (IPO)", "ev_sales": 7.8, "rev_growth": 42.0, "net_margin": 4.2},
            {"company": "Titan Company (Eyewear/Jewelry)", "ev_sales": 6.9, "rev_growth": 22.0, "net_margin": 8.5, "yf_ticker": "TITAN.NS"},
            {"company": "Trent Ltd (Westside/Zudio)", "ev_sales": 11.2, "rev_growth": 48.0, "net_margin": 6.8, "yf_ticker": "TRENT.NS"},
            {"company": "Nykaa (FSN E-Commerce)", "ev_sales": 5.8, "rev_growth": 24.0, "net_margin": 1.8, "yf_ticker": "NYKAA.NS"}
        ]
    }

}
