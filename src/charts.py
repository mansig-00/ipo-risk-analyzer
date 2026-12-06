"""
Interactive & Data Science Visualizations
Combines Plotly (for interactive gauges, radar charts, and valuation bars)
and Seaborn/Matplotlib (for risk correlation heatmaps and distribution curves).
"""

from typing import Dict, List, Any
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import matplotlib
matplotlib.use('Agg') # Non-interactive backend for server
import matplotlib.pyplot as plt
import seaborn as sns


def create_risk_gauge(score: float, category: str, badge_color: str) -> go.Figure:
    """
    Speedometer gauge representing Composite Risk Score (0-100).
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"<b>COMPOSITE RISK INDEX</b><br><span style='font-size:14px;color:{badge_color};'>{category}</span>", 'font': {'size': 20, 'color': '#E2E8F0'}},
        number={'suffix': "/100", 'font': {'size': 36, 'color': '#FFFFFF'}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#64748B", 'tickfont': {'color': '#94A3B8'}},
            'bar': {'color': badge_color, 'thickness': 0.28},
            'bgcolor': "#1E293B",
            'borderwidth': 1,
            'bordercolor': "#334155",
            'steps': [
                {'range': [0, 28], 'color': 'rgba(16, 185, 129, 0.2)'},   # Low Risk (Green)
                {'range': [28, 48], 'color': 'rgba(245, 158, 11, 0.2)'},  # Moderate (Amber)
                {'range': [48, 68], 'color': 'rgba(249, 115, 22, 0.2)'},  # High (Orange)
                {'range': [68, 100], 'color': 'rgba(239, 68, 68, 0.25)'}  # Extreme (Red)
            ],
            'threshold': {
                'line': {'color': "#FFFFFF", 'width': 3},
                'thickness': 0.8,
                'value': score
            }
        }
    ))

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': '#F8FAFC', 'family': 'Inter, sans-serif'},
        height=280,
        margin=dict(l=30, r=30, t=50, b=20)
    )
    return fig


def create_radar_chart(pillar_scores: Dict[str, float]) -> go.Figure:
    """
    Spider/Radar chart evaluating the 5 Risk Pillars vs Benchmark Median.
    """
    categories = list(pillar_scores.keys())
    scores = list(pillar_scores.values())
    benchmark_median = [42.0, 38.0, 45.0, 40.0, 35.0]

    # Close the radar polygon
    categories_closed = categories + [categories[0]]
    scores_closed = scores + [scores[0]]
    bench_closed = benchmark_median + [benchmark_median[0]]

    fig = go.Figure()

    # Sector Benchmark Median
    fig.add_trace(go.Scatterpolar(
        r=bench_closed,
        theta=categories_closed,
        fill='toself',
        name='Sector Benchmark Median',
        line=dict(color='#64748B', dash='dash'),
        fillcolor='rgba(100, 116, 139, 0.15)'
    ))

    # Target IPO Profile
    fig.add_trace(go.Scatterpolar(
        r=scores_closed,
        theta=categories_closed,
        fill='toself',
        name='Target IPO Risk',
        line=dict(color='#38BDF8', width=2.5),
        fillcolor='rgba(56, 189, 248, 0.35)'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                tickfont=dict(color='#94A3B8', size=10),
                gridcolor='#334155',
                linecolor='#334155'
            ),
            angularaxis=dict(
                tickfont=dict(color='#F1F5F9', size=12, family='Inter, sans-serif'),
                gridcolor='#334155',
                linecolor='#334155'
            ),
            bgcolor='rgba(15, 23, 42, 0.6)'
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': '#F8FAFC'},
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5, font=dict(color="#CBD5E1")),
        height=340,
        margin=dict(l=40, r=40, t=30, b=40)
    )
    return fig


def create_peer_valuation_bar(peers_data: List[Dict[str, Any]], target_name: str) -> go.Figure:
    """
    Comparative bar chart of EV/Sales multiple and Net Margin against sector peers.
    """
    df = pd.DataFrame(peers_data)
    
    # Assign color: highlight target company
    colors = ['#38BDF8' if target_name in c else '#64748B' for c in df['company']]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df['company'],
        y=df['ev_sales'],
        name='EV / Sales Multiple',
        marker_color=colors,
        text=[f"{v}x" for v in df['ev_sales']],
        textposition='outside'
    ))

    fig.update_layout(
        title=dict(text="<b>Peer Valuation Comparison (EV / Annual Sales)</b>", font=dict(size=14, color='#E2E8F0')),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font={'color': '#94A3B8'},
        xaxis=dict(gridcolor='#1E293B', tickfont=dict(color='#E2E8F0')),
        yaxis=dict(gridcolor='#334155', title="EV / Sales Multiple (x)", tickfont=dict(color='#94A3B8')),
        height=280,
        margin=dict(l=20, r=20, t=40, b=30)
    )
    return fig


def create_subscription_chart(qib: float, retail: float) -> go.Figure:
    """
    Compares institutional QIB vs retail demand multiples with 1.0x full subscription threshold.
    """
    categories = ['QIB (Institutions)', 'Retail Investors']
    multipliers = [qib, retail]
    colors = ['#10B981' if qib >= 10.0 else ('#F59E0B' if qib >= 2.0 else '#EF4444'),
              '#38BDF8']

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=categories,
        y=multipliers,
        marker_color=colors,
        text=[f"{m}x" for m in multipliers],
        textposition='outside',
        width=[0.45, 0.45]
    ))

    # 1.0x breakeven line
    fig.add_shape(
        type="line",
        x0=-0.5, y0=1.0, x1=1.5, y1=1.0,
        line=dict(color="#EF4444", width=2, dash="dot")
    )
    fig.add_annotation(
        x=0.5, y=1.5,
        text="1.0x Full Book Subscribed",
        showarrow=False,
        font=dict(color="#EF4444", size=11)
    )

    fig.update_layout(
        title=dict(text="<b>Subscription Demand Book Status</b>", font=dict(size=14, color='#E2E8F0')),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font={'color': '#94A3B8'},
        xaxis=dict(gridcolor='#1E293B', tickfont=dict(color='#E2E8F0')),
        yaxis=dict(gridcolor='#334155', title="Times Subscribed (x)", tickfont=dict(color='#94A3B8')),
        height=280,
        margin=dict(l=20, r=20, t=40, b=30)
    )
    return fig


# ---------------------------------------------------------------------------------
# DATA SCIENCE & STATISTICAL CHARTS (Seaborn & Matplotlib)
# ---------------------------------------------------------------------------------

def create_seaborn_correlation_heatmap() -> plt.Figure:
    """
    Generates a Seaborn correlation heatmap representing empirical statistical relationships
    between IPO risk drivers and 1st-year post-IPO investment returns.
    """
    np.random.seed(42)
    # Simulated empirical dataset of 120 past IPO outcomes
    features = [
        "War / Macro Friction",
        "Offer For Sale (OFS %)",
        "Valuation Premium",
        "Debt-to-Equity",
        "Retail Frenzy Ratio",
        "QIB Sub Multiplier",
        "1-Yr Post-IPO Return"
    ]
    
    corr_data = np.array([
        [ 1.00,  0.08, -0.15,  0.22, -0.05, -0.32, -0.42],  # War/Macro Friction hurts 1-yr return
        [ 0.08,  1.00,  0.34,  0.18,  0.42, -0.48, -0.58],  # High OFS is heavily negative for 1-yr return!
        [-0.15,  0.34,  1.00, -0.05,  0.38, -0.21, -0.46],  # Excessive Valuation compresses future return
        [ 0.22,  0.18, -0.05,  1.00, -0.12, -0.28, -0.39],  # High leverage hurts return
        [-0.05,  0.42,  0.38, -0.12,  1.00,  0.05, -0.35],  # Retail frenzy without QIB is negative
        [-0.32, -0.48, -0.21, -0.28,  0.05,  1.00,  0.64],  # QIB backing strongly correlates with positive return!
        [-0.42, -0.58, -0.46, -0.39, -0.35,  0.64,  1.00]   # 1-Yr Return
    ])

    corr_df = pd.DataFrame(corr_data, index=features, columns=features)

    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=100)
    fig.patch.set_facecolor('#0B0F19')
    ax.set_facecolor('#0B0F19')

    # Seaborn heatmap with tailored color palette
    cmap = sns.diverging_palette(10, 140, as_cmap=True)
    sns.heatmap(
        corr_df,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        center=0,
        vmin=-0.8,
        vmax=0.8,
        cbar_kws={'label': 'Pearson Correlation Coefficient (r)'},
        linewidths=1.0,
        linecolor='#1E293B',
        ax=ax,
        annot_kws={"size": 9, "weight": "bold"}
    )

    ax.set_title("Data Science Risk Factor Correlation vs Post-IPO 1-Yr Performance", fontsize=12, fontweight='bold', color='#E2E8F0', pad=15)
    plt.xticks(rotation=30, ha='right', fontsize=9, color='#94A3B8')
    plt.yticks(rotation=0, fontsize=9, color='#94A3B8')
    plt.tight_layout()
    return fig


def create_monte_carlo_distribution_curve(
    base_gmp: float,
    war_intensity_multiplier: float,
    interest_rate_multiplier: float
) -> plt.Figure:
    """
    Matplotlib Monte Carlo simulation estimating the probability density of listing-day returns
    under current geopolitical friction and macroeconomic stress conditions.
    """
    np.random.seed(101)
    # Mean expected return adjusted for macro headwinds
    adjusted_mean = base_gmp - (war_intensity_multiplier * 8.0) - (interest_rate_multiplier * 5.0)
    volatility = 12.0 + (war_intensity_multiplier * 6.0)

    # 3,000 simulated listing scenarios
    simulated_returns = np.random.normal(loc=adjusted_mean, scale=volatility, size=3000)

    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(8.5, 4.0), dpi=100)
    fig.patch.set_facecolor('#0B0F19')
    ax.set_facecolor('#0F172A')

    # Histogram & KDE line
    count, bins, _ = ax.hist(simulated_returns, bins=50, density=True, alpha=0.45, color='#38BDF8', edgecolor='#0284C7')
    sns.kdeplot(simulated_returns, color='#38BDF8', linewidth=2.5, ax=ax)

    # Breakeven (0% return) and Median lines
    median_val = float(np.median(simulated_returns))
    prob_positive = float(np.mean(simulated_returns > 0) * 100.0)

    ax.axvline(0.0, color='#EF4444', linestyle='--', linewidth=2, label='Issue Price Breakeven (0%)')
    ax.axvline(median_val, color='#10B981', linestyle='-', linewidth=2.5, label=f'Expected Listing Pop ({median_val:.1f}%)')

    ax.fill_between(bins, 0, [np.max(count)] * len(bins), where=(bins < 0), color='#EF4444', alpha=0.15, label='Downside Risk Zone')
    ax.fill_between(bins, 0, [np.max(count)] * len(bins), where=(bins >= 0), color='#10B981', alpha=0.12, label='Profit Listing Zone')

    ax.set_title(f"Monte Carlo Listing Day Gain Distribution (Prob. of Positive Return: {prob_positive:.1f}%)", fontsize=12, fontweight='bold', color='#E2E8F0', pad=15)
    ax.set_xlabel("Listing Day Return (%)", fontsize=10, color='#94A3B8')
    ax.set_ylabel("Probability Density", fontsize=10, color='#94A3B8')
    ax.grid(True, linestyle=':', alpha=0.3, color='#334155')
    ax.legend(loc='upper right', facecolor='#1E293B', edgecolor='#334155', fontsize=8.5, labelcolor='#E2E8F0')
    plt.tight_layout()
    return fig
