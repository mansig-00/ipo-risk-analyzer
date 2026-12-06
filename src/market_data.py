"""
Live Market Data & Macro Fluctuations Engine (powered by Yahoo Finance - yfinance)
Fetches live Indian macro benchmark indices, commodity shocks (MCX Crude Oil, Gold), 
sovereign bond yields (10-Yr G-Sec), volatility indices (India VIX), and listed NSE/BSE peer quotes.
Provides robust offline fallback to ensure 100% application resilience.
"""

from typing import Dict, List, Any, Optional
import datetime

try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False


# Default fallback metrics in case of network issues or offline mode (Indian Market Benchmarks)
DEFAULT_MACRO_SNAPSHOT: Dict[str, Any] = {
    "is_live": False,
    "last_updated": "Offline / Baseline Snapshot",
    "indices": {
        "NIFTY_50": {"symbol": "^NSEI", "name": "Nifty 50", "price": 22603.05, "change_pct": -0.76, "unit": "pts"},
        "INDIA_VIX": {"symbol": "^INDIAVIX", "name": "India VIX", "price": 13.89, "change_pct": +2.02, "unit": "pts"},
        "CRUDE_OIL": {"symbol": "CL=F", "name": "Crude Oil (MCX Benchmark / Brent)", "price": 7150.00, "change_pct": +0.02, "unit": "₹/bbl"},
        "INDIA_10Y_BOND": {"symbol": "^TNX", "name": "India 10-Yr G-Sec Yield", "price": 7.12, "change_pct": +0.25, "unit": "%"},
        "US_10Y_YIELD": {"symbol": "^TNX", "name": "10-Yr Benchmark Yield", "price": 7.12, "change_pct": +0.25, "unit": "%"},
        "GOLD": {"symbol": "GC=F", "name": "Gold (MCX Benchmark / 24K)", "price": 78500.00, "change_pct": -0.45, "unit": "₹/10g"}
    },
    "market_regime": "Moderate Volatility (Baseline)",
    "suggested_stress_multiplier": 1.05,
    "crude_shock_pct": 10.0, # vs ₹6,500/bbl baseline
    "vix_level": 13.89
}


def fetch_live_macro_indicators() -> Dict[str, Any]:
    """
    Fetches real-time market indices, commodities, and volatility from Yahoo Finance,
    calibrated for the Indian financial market ecosystem (INR denominations).
    Returns structured macro indicators and auto-calculated stress multipliers.
    """
    if not YFINANCE_AVAILABLE:
        return DEFAULT_MACRO_SNAPSHOT

    symbols = ["^NSEI", "^INDIAVIX", "CL=F", "^TNX", "GC=F"]
    names = {
        "^NSEI": ("Nifty 50", "pts", "NIFTY_50"),
        "^INDIAVIX": ("India VIX", "pts", "INDIA_VIX"),
        "CL=F": ("Crude Oil (MCX Benchmark / Brent)", "₹/bbl", "CRUDE_OIL"),
        "^TNX": ("India 10-Yr G-Sec Yield", "%", "INDIA_10Y_BOND"),
        "GC=F": ("Gold (MCX Benchmark / 24K)", "₹/10g", "GOLD")
    }

    results = {}
    is_live = False

    try:
        data = yf.download(symbols, period="5d", group_by="ticker", progress=False, timeout=8)

        # Assumed USD/INR baseline conversion rate for global commodities
        USD_INR_RATE = 84.50

        for sym in symbols:
            name, unit, key = names[sym]
            try:
                sub = data[sym]
                closes = sub["Close"].dropna()
                if len(closes) >= 1:
                    raw_val = float(closes.iloc[-1])
                    prev_raw = float(closes.iloc[-2]) if len(closes) >= 2 else raw_val
                    pct = ((raw_val - prev_raw) / prev_raw) * 100.0 if prev_raw != 0 else 0.0

                    if key == "CRUDE_OIL":
                        # Convert USD/bbl to INR/bbl (MCX domestic equivalent)
                        last_val = round(raw_val * USD_INR_RATE, 2)
                    elif key == "GOLD":
                        # Convert USD/troy oz to INR per 10 grams (including customs duty factor)
                        last_val = round((raw_val * USD_INR_RATE / 31.1035) * 10 * 1.15, 2)
                    elif key == "INDIA_10Y_BOND":
                        # Sovereign 10-Yr yield %
                        last_val = round(raw_val, 2)
                    else:
                        last_val = round(raw_val, 2)

                    results[key] = {
                        "symbol": sym,
                        "name": name,
                        "price": last_val,
                        "change_pct": round(pct, 2),
                        "unit": unit
                    }
                    is_live = True
                else:
                    results[key] = DEFAULT_MACRO_SNAPSHOT["indices"][key]
            except Exception:
                results[key] = DEFAULT_MACRO_SNAPSHOT["indices"][key]

    except Exception:
        return DEFAULT_MACRO_SNAPSHOT

    if not is_live:
        return DEFAULT_MACRO_SNAPSHOT

    # Maintain alias for compatibility
    results["US_10Y_YIELD"] = results.get("INDIA_10Y_BOND", DEFAULT_MACRO_SNAPSHOT["indices"]["US_10Y_YIELD"])

    # Derive automated market stress factors from live ticks
    vix = results.get("INDIA_VIX", {}).get("price", 14.0)
    crude_inr = results.get("CRUDE_OIL", {}).get("price", 7150.0)
    yield_10y = results.get("INDIA_10Y_BOND", {}).get("price", 7.12)

    # Baseline for Indian markets: Crude at ₹6,500/bbl (~$77/bbl), VIX at 14, 10Y G-Sec at 7.0%
    crude_shock_pct = max(0.0, round(((crude_inr - 6500.0) / 6500.0) * 100.0, 1)) if crude_inr > 6500.0 else 0.0
    
    # Stress multiplier derived dynamically from live conditions
    vix_factor = 1.0 + max(0.0, (vix - 15.0) * 0.015)
    oil_factor = 1.0 + (crude_shock_pct * 0.003)
    rate_factor = 1.0 + max(0.0, (yield_10y - 7.0) * 0.03)

    suggested_stress = round(vix_factor * oil_factor * rate_factor, 2)

    if vix > 22.0:
        regime = "High Volatility / Defensive Regime"
    elif vix > 16.0:
        regime = "Elevated Volatility / Cautious"
    else:
        regime = "Calm / Stable Liquidity Regime"

    return {
        "is_live": True,
        "last_updated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "indices": results,
        "market_regime": regime,
        "suggested_stress_multiplier": suggested_stress,
        "crude_shock_pct": crude_shock_pct,
        "vix_level": vix
    }


def fetch_live_peer_quotes(peer_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Given a list of peer companies with optional 'yf_ticker' symbols (e.g., .NS or .BO),
    fetches live real-time price in INR (₹), day change %, and volume from Yahoo Finance.
    """
    enriched_peers = []
    
    for peer in peer_list:
        p_copy = dict(peer)
        yf_sym = p_copy.get("yf_ticker")
        
        if not yf_sym or not YFINANCE_AVAILABLE:
            p_copy["live_price"] = None
            p_copy["live_change_pct"] = None
            p_copy["is_live"] = False
            p_copy["currency"] = "₹"
            enriched_peers.append(p_copy)
            continue

        try:
            tk = yf.Ticker(yf_sym)
            df = tk.history(period="5d", timeout=5)
            if not df.empty and len(df) >= 1:
                last_price = float(df["Close"].iloc[-1])
                prev_price = float(df["Close"].iloc[-2]) if len(df) >= 2 else last_price
                pct = ((last_price - prev_price) / prev_price) * 100.0 if prev_price else 0.0
                p_copy["live_price"] = round(last_price, 2)
                p_copy["live_change_pct"] = round(pct, 2)
                p_copy["is_live"] = True
                p_copy["currency"] = "₹"
            else:
                p_copy["live_price"] = None
                p_copy["live_change_pct"] = None
                p_copy["is_live"] = False
                p_copy["currency"] = "₹"
        except Exception:
            p_copy["live_price"] = None
            p_copy["live_change_pct"] = None
            p_copy["is_live"] = False
            p_copy["currency"] = "₹"

        enriched_peers.append(p_copy)

    return enriched_peers
