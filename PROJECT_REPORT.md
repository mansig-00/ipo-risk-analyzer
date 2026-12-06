# DEPARTMENT OF INFORMATION TECHNOLOGY
## INDUSTRIAL TRAINING / MAJOR PROJECT REPORT

---

# IPOSENTRY: MULTI-FACTOR INITIAL PUBLIC OFFERING (IPO) RISK EVALUATION AND DECISION INTELLIGENCE SYSTEM

<br>

**A Major Project / Industrial Training Report submitted in partial fulfillment of the requirements for the award of the degree of**

### **BACHELOR OF TECHNOLOGY**
#### in
### **INFORMATION TECHNOLOGY**

<br>

**Submitted By:** 
**Student Name:** [Your Name] 
**Roll No. / University Reg No.:** [Your Roll Number] 

<br>

**Under the Guidance of:** 
**Internal Guide:** [Guide Name, Designation] 
**Department of Information Technology** 

<br>

---
**[INSTITUTION / UNIVERSITY NAME]** 
**[City, State, Pin Code]** 
**Academic Year: 2025 – 2026**

---

\newpage

# CERTIFICATE

This is to certify that the Major Project / Industrial Training report entitled:

> **"IPOSENTRY: MULTI-FACTOR INITIAL PUBLIC OFFERING (IPO) RISK EVALUATION AND DECISION INTELLIGENCE SYSTEM"**

submitted by **[Your Name]** (Roll No: **[Your Roll Number]**) in partial fulfillment of the requirements for the award of the degree of **Bachelor of Technology in Information Technology** from **[University / College Name]**, is an authentic record of project work carried out under my supervision and guidance.

To the best of my knowledge, the matter embodied in this report has not been submitted to any other University / Institute for the award of any degree or diploma.

<br><br><br>

------------------------------------ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ------------------------------------ 
**Internal Project Guide** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **Head of Department (HOD)** 
Department of Information Technology &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Department of Information Technology 
[Institution Name] &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [Institution Name] 

<br><br>

------------------------------------ 
**External Examiner** 
Date: ______________ 

---

\newpage

# ABSTRACT

In contemporary equity capital markets, Initial Public Offerings (IPOs) represent critical capital formation events for emerging corporations and significant investment opportunities for retail and institutional investors. However, the decision-making process surrounding IPO participation is fundamentally compromised by information asymmetry, predatory Offer-for-Sale (OFS) cash-outs by venture capital syndicates, speculative Grey Market Premium (GMP) manipulation, and high vulnerability to sudden geopolitical and macroeconomic shocks (e.g., crude oil spikes, interest rate tightening, regional conflicts). Retail investors routinely suffer severe capital erosion due to emotional fear-of-missing-out (FOMO) and an inability to decouple short-term hype from fundamental balance sheet solvency.

To address these systemic vulnerabilities, this project presents **IPOSentry**, an end-to-end Decision Intelligence and Quantitative Risk Assessment System developed in Python. IPOSentry unifies real-time financial market telemetry, domain-specific Natural Language Processing (NLP), a 5-pillar multi-factor risk engine, stochastic Monte Carlo simulations, and automated investment dossier synthesis within an interactive, high-performance financial dashboard.

The system evaluates offerings across five dimensions: (1) Macroeconomic & Geopolitical Vulnerability (20%), (2) Founder & Governance Integrity (25%), (3) Financial Health & Peer Valuation Multiples (25%), (4) Total Addressable Market (TAM) & Competitive Moat (15%), and (5) Public Sentiment & Retail-to-Institutional Divergence (15%). Leveraging `yfinance`, the platform continuously ingests live benchmarks including the Nifty 50, India VIX, US 10-Year Treasury Yields, and Brent/WTI Crude Oil, enabling dynamic stress testing against simulated or real-world macroeconomic disruptions. A financial lexicon NLP engine analyzes prospectuses, news streams, and social buzz to detect adverse governance signals and retail bull traps. Finally, stochastic Monte Carlo simulations compute probabilistic listing price bands, while an automated report generator compiles institutional-grade investment research memorandums. Empirical evaluation across five divergent benchmark archetypes demonstrates high diagnostic accuracy in isolating capital-destructive offerings while identifying resilient multi-year compounders.

**Keywords:** Initial Public Offerings, Quantitative Risk Engine, Financial NLP, Geopolitical Stress-Testing, Monte Carlo Simulation, Decision Intelligence, Streamlit, Machine Learning.

---

\newpage

# TABLE OF CONTENTS

* **Certificate**
* **Abstract**
* **List of Tables**
* **List of Figures**
* **1. Introduction**
 * 1.1 Background of the Study
 * 1.2 Problem Statement
 * 1.3 Project Motivation & Objectives
 * 1.4 Scope and Boundaries
 * 1.5 Organization of the Report
* **2. Requirement Analysis (SRS)**
 * 2.1 User Personas & Characteristics
 * 2.2 Functional Requirements (FR)
 * 2.3 Non-Functional Requirements (NFR)
 * 2.4 Hardware and Software Requirements
* **3. System Design**
 * 3.1 Client-Server High-Level Architecture
 * 3.2 Entity-Relationship (ER) Diagram
 * 3.3 Data Flow Diagrams (DFD Level 0 & Level 1)
 * 3.4 Modular Decomposition
* **4. Body of Thesis: Methodology & Core Subsystems**
 * 4.1 Financial NLP Threat & Sentiment Analyzer
 * 4.2 The Five-Pillar Quantitative Risk Scoring Engine
 * 4.3 Real-Time Macro Telemetry & Geopolitical Stress Testing
 * 4.4 Stochastic Monte Carlo Simulation & Probability Modeling
 * 4.5 Automated Institutional Investment Memo Generator
* **5. Results & Experimental Evaluation**
 * 5.1 Case Study Archetypes & Benchmark Profiles
 * 5.2 Real-World Application Scenario: Reliance Jio IPO Simulation
 * 5.3 Macroeconomic Stress Testing Experiments
 * 5.4 Unit & Integration Verification Results
* **6. Summary and Conclusions**
 * 6.1 Project Summary
 * 6.2 Key Takeaways & Contributions
 * 6.3 Future Scope & Enhancements
* **7. References**
* **8. Appendix**
 * Appendix A: Source Code Core Snippets
 * Appendix B: Deployment & Local Execution Guide
 * Appendix C: Sample Institutional Investment Memo Output

---

\newpage

# LIST OF TABLES

| Table No. | Title | Page No. |
| :--- | :--- | :--- |
| **Table 1.1** | Five-Pillar Risk Engine Weight Distribution & Factor Focus | 10 |
| **Table 2.1** | Hardware & Minimum Operational Specifications | 14 |
| **Table 2.2** | Software Stack and Dependency Environment | 15 |
| **Table 2.3** | Functional Requirements Traceability Matrix | 16 |
| **Table 3.1** | Schema for IPO Profile and Benchmark Entities | 21 |
| **Table 4.1** | Domain-Specific NLP Lexicon Weights & Polarity Calibration | 25 |
| **Table 4.2** | Offer For Sale (OFS) & Promoter Holding Risk Thresholds | 28 |
| **Table 5.1** | Evaluation Results across 5 Benchmark IPO Archetypes | 34 |
| **Table 5.2** | Macroeconomic Stress Shock Multipliers and Score Sensitivity | 37 |

---

\newpage

# LIST OF FIGURES

| Figure No. | Title | Page No. |
| :--- | :--- | :--- |
| **Figure 3.1** | High-Level Client-Server System Architecture | 18 |
| **Figure 3.2** | Entity-Relationship (ER) Data Model Diagram | 19 |
| **Figure 3.3** | Level 0 Context-Level Data Flow Diagram (DFD) | 20 |
| **Figure 3.4** | Level 1 Decomposition Data Flow Diagram (DFD) | 21 |
| **Figure 4.1** | NLP Pipeline for News and Social Sentiment Polarity Extraction | 26 |
| **Figure 4.2** | Algorithmic Five-Pillar Quantitative Decision Hierarchy | 29 |
| **Figure 5.1** | Plotly Interactive Composite Risk Speedometer Gauge | 35 |
| **Figure 5.2** | Five-Pillar Spider / Radar Visualization | 36 |
| **Figure 5.3** | Seaborn Cross-Pillar Correlation Matrix Heatmap | 38 |
| **Figure 5.4** | Matplotlib Stochastic Monte Carlo Distribution Curve (1,000 Runs) | 39 |

---

\newpage

# 1. INTRODUCTION

### 1.1 Background of the Study
The primary capital market, specifically the Initial Public Offering (IPO) mechanism, serves as the engine of modern economic expansion. Through IPOs, privately held enterprises raise expansion equity from the public, while early venture capital investors, founders, and angel syndicates obtain liquidity. In recent years, emerging markets—particularly India's National Stock Exchange (NSE) and Bombay Stock Exchange (BSE)—have witnessed an unprecedented surge in IPO listings across new-age tech startups, green infrastructure, healthcare, defense, and quick-commerce.

Concurrently, access to capital markets has been democratized via discount broking platforms, mobile trading applications, and digital unified payments interfaces (UPI). While this has spurred massive retail participation, it has also created a hazardous environment characterized by speculative bubbles, manipulative Grey Market Premium (GMP) reporting, and uncritical subscription frenzies.

### 1.2 Problem Statement
Despite the availability of regulatory Draft Red Herring Prospectuses (DRHP), ordinary and institutional investors face critical systemic hurdles:
1. **Extreme Information Asymmetry & Prospectus Complexity**: DRHP filings exceed 400–800 pages of dense legal jargon, obfuscating related-party transactions, negative unit economics, promoter pledge histories, and single-client dependencies.
2. **The "OFS Cash-Out" Dilemma**: Many venture-backed IPOs consist predominantly of an Offer for Sale (OFS) rather than a Fresh Issue. In an OFS, 80% to 95% of the subscription capital flows directly into the pockets of exiting early investors, leaving zero growth capital for the operating entity.
3. **Vulnerability to Geopolitical & Macro Shocks**: IPOs are priced weeks in advance during calm market conditions. A sudden geopolitical escalation (e.g., naval trade route blockades, crude oil spikes, unexpected central bank interest rate tightening) can crater secondary market valuations on listing day.
4. **The Retail-Institutional Divergence Trap**: Manipulative syndicates often generate artificial social media buzz and inflated GMP numbers, inducing retail oversubscription while institutional Qualified Institutional Buyers (QIBs)—the "smart money"—refuse to bid. Retail investors are subsequently left holding depreciating assets ("exit liquidity").

### 1.3 Project Motivation & Objectives
The primary objective of **IPOSentry** is to engineer an institutional-grade, multi-dimensional decision intelligence platform that democratizes quantitative risk analysis for IPO participants.

Specific sub-objectives include:
* Developing a **Five-Pillar Quantitative Scoring Engine** covering Macro/Geopolitics, Corporate Governance, Financial Health, Competitive Moat, and Sentiment.
* Engineering a **Financial NLP Threat Engine** to extract actionable risk signals from news streams, corporate filings, and social chatter.
* Integrating a **Live Financial Telemetry Pipeline** using `yfinance` to ingest real-time commodity, yield, volatility, and competitor data.
* Implementing a **Dynamic Stress-Testing Sandbox** allowing investors to simulate crude oil spikes (+10% to +50%), interest rate increases, and war escalation scenarios.
* Generating a **Probabilistic Monte Carlo Model** to map out expected listing day outcomes rather than relying on point-estimate GMP claims.
* Providing an **Automated Institutional Memo Generator** that compiles comprehensive markdown research dossiers for investment committees.

### 1.4 Scope and Boundaries
* **In Scope**: Equity IPOs in public markets (primarily calibrated to the Indian and US equity ecosystem), live telemetry ingestion, multi-factor risk scoring, peer multiple benchmarking, sensitivity simulations, and interactive browser-based visualization.
* **Out of Scope**: Direct automated trade execution, high-frequency order routing, or algorithmic broker API integration.

### 1.5 Organization of the Report
The remainder of this report is organized as follows:
* **Chapter 2** details the Software Requirements Specification (SRS), user personas, functional, and non-functional requirements.
* **Chapter 3** establishes the system architecture, ER diagrams, DFDs, and modular design.
* **Chapter 4** delivers the in-depth mathematical formulations, NLP pipelines, and stress algorithms.
* **Chapter 5** presents empirical evaluation results, benchmark case studies, and verification proofs.
* **Chapter 6** synthesizes conclusions and lays out future research directions.

---

\newpage

# 2. REQUIREMENT ANALYSIS (SRS)

### 2.1 User Personas & Characteristics
The system caters to three distinct investment personas, configured via interactive profile presets:
1. **Conservative Wealth Preserver**: Focuses on promoter integrity, zero/low debt, positive free cash flow, and strong margin of safety. Highly averse to OFS traps and speculative valuations.
2. **Growth & Balanced Portfolio Investor**: Tolerates moderate valuation multiples provided the revenue CAGR exceeds 25%, the company has a defensible technological moat, and industry TAM is expanding.
3. **Listing Gain Speculator**: Primarily focused on short-term listing day flips driven by GMP momentum, QIB anchor demand, and market liquidity conditions.

### 2.2 Functional Requirements (FR)

* **FR-1: Live Macro Telemetry Ingestion**: The system shall autonomously fetch real-time quotes for Nifty 50 (`^NSEI`), India VIX (`^INDIAVIX`), WTI Crude Oil (`CL=F`), US 10-Yr Yield (`^TNX`), and Gold (`GC=F`) via `yfinance`, with fallback offline caching.
* **FR-2: Dynamic Geopolitical Stress Engine**: The system shall compute a dynamic stress multiplier $M_{stress}$ based on simulated or real-world crude shocks, rate hikes, and war escalation levels.
* **FR-3: Financial NLP Threat Scoring**: The system shall process news headlines, regulatory bulletins, and social buzz against curated financial/geopolitical lexicons to generate a `macro_threat_index` (0–100) and polarity scores.
* **FR-4: Demand Divergence Detection**: The system shall calculate the mathematical divergence between retail subscription multiples and QIB institutional participation to alert users of potential retail hype traps.
* **FR-5: Five-Pillar Composite Risk Calculation**: The system shall compute individual pillar risk scores (0–100) and aggregate them into a weighted Composite Risk Score, assigning clear qualitative badges (*Low Risk*, *Moderate Risk*, *Elevated Risk*, *Extreme Risk*) and investment verdicts.
* **FR-6: Peer Valuation Benchmarking**: The system shall compare the candidate IPO’s P/E, P/S, EV/Sales, and margins against active listed industry peers using live market multiples.
* **FR-7: Monte Carlo Listing Distribution**: The system shall execute 1,000 stochastic iterations under varying macro drift factors to produce probabilistic listing price outcome histograms.
* **FR-8: Institutional Memo Export**: The system shall auto-generate and allow downloading of an institutional-grade investment research memorandum formatted in Markdown.

### 2.3 Non-Functional Requirements (NFR)
* **Performance & Latency**: The dashboard shall render all computations, charts, and scorecards in under 1.5 seconds under normal operation. Live API sync timeouts shall be bounded to 8 seconds.
* **Fault Tolerance & Reliability**: In the event of network disruption or Yahoo Finance API rate limits, the system shall seamlessly degrade to a pre-cached offline baseline without terminating or raising unhandled exceptions.
* **Extensibility**: The modular structure must allow developers to introduce new benchmark profiles, industry sectors, or custom weighting schemes with zero breaking changes to the core math engine.
* **Usability & Aesthetic Standards**: The interface shall adhere to modern dark-theme financial engineering standards (Obsidian palette, glowing status badges, responsive typography).

### 2.4 Hardware and Software Requirements

#### Table 2.1: Hardware Requirements
| Parameter | Minimum Specification | Recommended Specification |
| :--- | :--- | :--- |
| **Processor** | Intel Core i3 / AMD Ryzen 3 (Dual Core) | Intel Core i5/i7 / Apple M1/M2/M3 |
| **Memory (RAM)** | 4 GB | 8 GB or higher |
| **Storage** | 500 MB free disk space | 2 GB free SSD space |
| **Network** | Broadband internet connection | High-speed active broadband |

#### Table 2.2: Software Requirements
| Component | Technology / Library | Purpose |
| :--- | :--- | :--- |
| **Operating System** | Windows 10/11, macOS, or Linux | Host Execution Environment |
| **Runtime Engine** | Python 3.9+ / 3.10 / 3.11 | Core Programming Language |
| **UI Framework** | Streamlit (>= 1.30.0) | Interactive Reactive Web Application |
| **Market Data API** | `yfinance` (>= 0.2.35) | Real-Time Market Indices & Peer Quotes |
| **Data Manipulation** | `pandas` (>= 2.1.0), `numpy` (>= 1.26.0) | Vectorized Math & Matrix Transformations |
| **Visualization** | `plotly` (>= 5.18.0) | Interactive Gauges, Radar Charts, Bar Plots |
| **Statistical Plotting**| `matplotlib` (>= 3.8.0), `seaborn` (>= 0.13.0) | Heatmaps & Monte Carlo Distributions |

---

\newpage

# 3. SYSTEM DESIGN

### 3.1 Client-Server High-Level Architecture
The system adopts an asynchronous client-server architecture powered by Streamlit's reactive session-state pipeline. The presentation tier communicates with modular Python analytical services, which in turn communicate with external APIs and internal data stores.

```
+-----------------------------------------------------------------------------------+
| PRESENTATION LAYER (UI) |
| Streamlit Reactive Web Engine (app.py) | Dark Obsidian Custom Financial CSS |
| • KPI Metric Scorecards • Plotly Speedometer Gauge • Spider Radar Charts |
| • Live Ticker Stream • Seaborn Risk Heatmap • Monte Carlo Histograms|
+------------------------------------------+----------------------------------------+
 |
 Event Dispatch
 v
+-----------------------------------------------------------------------------------+
| BUSINESS LOGIC TIER |
| +-----------------------------------------------------------------------------+ |
| | IPORiskEngine (src/risk_engine.py) | |
| | - Macro Evaluation - Governance Audit - Financial Health Check | |
| | - Moat & TAM Scorer - Sentiment Evaluator - Composite Synthesizer | |
| +-----------------------------------------------------------------------------+ |
| | FinancialNLPAnalyzer (src/nlp_analyzer.py) | |
| | - Lexicon Threat Tagger - News Polarity Extractor - Divergence Trap Check | |
| +-----------------------------------------------------------------------------+ |
| | Stress Testing & Monte Carlo Generator (src/charts.py) | |
| | - Stochastic Normal Walk - Volatility Multipliers - Memo Generator | |
| +-----------------------------------------------------------------------------+ |
+------------------------------------------+----------------------------------------+
 |
 Data Ingestion / Polling
 v
+-----------------------------------------------------------------------------------+
| DATA & API LAYER |
| • External: Yahoo Finance (yfinance API) - NIFTY 50, VIX, WTI Crude, Yields |
| • Internal: Benchmark Profiles & Case Studies (src/data_store.py) |
| • Fallback: Offline Cached Snapshot Dictionary (src/market_data.py) |
+-----------------------------------------------------------------------------------+
```
*Figure 3.1: High-Level Client-Server System Architecture*

---

### 3.2 Entity-Relationship (ER) Diagram
The internal state and data domain model revolve around six core entities:

```
+-------------------+ 1:1 +------------------------+
| IPO_PROFILE |---------------------------->| MACRO_PROFILE |
|-------------------| |------------------------|
| PK ticker | | FK ticker |
| company_name | | war_exposure_level |
| sector | | supply_chain_risk |
| issue_size_cr | | interest_rate_sens |
| price_band | | regulatory_risk |
+---------+---------+ | news_headlines[] |
 | +------------------------+
 | 1:1
 +-------------------------------------> +------------------------+
 | | GOVERNANCE_PROFILE |
 | |------------------------|
 | | FK ticker |
 | | founder_name |
 | | ofs_percentage |
 | | promoter_holding |
 | | reputation_score |
 | | past_controversies |
 | 1:1 +------------------------+
 +-------------------------------------> +------------------------+
 | | FINANCIAL_PROFILE |
 | |------------------------|
 | | FK ticker |
 | | revenue_cagr_3yr |
 | | net_profit_margin |
 | | debt_to_equity |
 | | pe_ratio |
 | | peer_median_pe |
 | 1:1 +------------------------+
 +-------------------------------------> +------------------------+
 | | SENTIMENT_PROFILE |
 | |------------------------|
 | | FK ticker |
 | | gmp_percentage |
 | | qib_subscription |
 | | retail_sub |
 | | social_buzz[] |
 | 1:N +------------------------+
 +-------------------------------------> +------------------------+
 | PEER_COMPANY |
 |------------------------|
 | FK ticker |
 | peer_name |
 | yf_symbol |
 | ev_sales |
 | rev_growth |
 +------------------------+
```
*Figure 3.2: Entity-Relationship (ER) Data Model Diagram*

---

### 3.3 Data Flow Diagrams (DFD)

#### Level 0: Context Level Diagram
The Context Diagram encapsulates the entire application boundary, depicting user inputs, external live API streams, and generated analytical outputs.

```
 +-----------------------------------+
 | Yahoo Finance |
 | Market API |
 +-----------------+-----------------+
 |
 Live Index & |
 Peer Quotes |
 v
+--------------+ Candidate IPO +-------------------+ Composite Score +--------------+
| | & Shock Sliders | IPOSentry | & Risk Verdicts | |
| Investor +------------------>| IPO Intelligence +------------------>| Investor |
| (User) |<------------------| Platform | | (User) |
+--------------+ Downloaded +-------------------+ +--------------+
 Investment Memo
```
*Figure 3.3: DFD Level 0 (Context Level Diagram)*

#### Level 1: Decomposition Diagram
The Level 1 DFD decomposes the system into functional transformations:

```
[User Selection] ---> [ 1.0 Data Ingestion Engine ] <--- [ yfinance Live Stream ]
 |
 +--------------+--------------+
 | |
 v v
 [ 2.0 NLP Text Analyzer ] [ 3.0 Telemetry & Stress Modeler ]
 (Headlines & Social Buzz) (Derives Crude/Yield Multiplier)
 | |
 +--------------+--------------+
 |
 v
 [ 4.0 Five-Pillar Risk Engine ]
 (Macro, Gov, Fin, Moat, Sent)
 |
 v
 [ 5.0 Composite Risk Synthesis ]
 (Applies Multiplier & Generates Scores)
 |
 +--------------+--------------+
 | |
 v v
 [ 6.0 Chart Renderer ] [ 7.0 Memo Generator ]
 (Plotly / Seaborn figures) (Institutional Markdown Report)
```
*Figure 3.4: DFD Level 1 (Functional Decomposition)*

---

\newpage

# 4. BODY OF THESIS: METHODOLOGY & CORE SUBSYSTEMS

### 4.1 Financial NLP Threat & Sentiment Analyzer
The NLP subsystem (`src/nlp_analyzer.py`) processes unstructured textual data extracted from draft prospectuses, mainstream financial media, and investor social forums. Rather than employing uncalibrated generic sentiment libraries, IPOSentry utilizes an industry-specific weighted lexicon dictionary.

The dictionary encompasses four distinct lexical categories:
1. **Geopolitical Risk Terms**: Scored from $-0.90$ to $+0.80$ (e.g., *war*, *blockade*, *sanctions*, *export ban* vs *diplomacy*, *peace treaty*).
2. **Macro & Central Bank Terms**: Scored from $-0.90$ to $+0.75$ (e.g., *rate hike*, *liquidity squeeze*, *stagflation* vs *rate cut*, *stimulus*).
3. **Corporate Governance & Forensic Terms**: Scored from $-0.95$ to $+0.80$ (e.g., *siphoning*, *sebi probe*, *conflict of interest*, *accounting irregularity* vs *clean audit*, *board independence*).
4. **Demand & Speculation Terms**: (e.g., *exit liquidity*, *bagholders*, *dump* vs *institutional backing*, *anchor lock-in*).

The aggregate headline polarity is computed as:
$$\bar{P} = \frac{1}{N} \sum_{i=1}^N \left( \sum_{w \in H_i} \text{weight}(w) \right)$$

The **Macro Threat Index** ($T_{macro} \in [0, 100]$) is derived inversely:
$$T_{macro} = \text{clip}\left(50 - (\bar{P} \times 50), 0, 100\right)$$
A polarity of $-1.0$ maps to a threat level of $100$ (Severe Macro Threat), whereas $+1.0$ maps to $0$ (Unimpeded Tailwinds).

#### The Retail-Institutional Divergence Detector
A critical innovation within the NLP engine is the divergence detector. If social media retail sentiment is euphoric ($\text{Polarity} > 0.35$) and retail subscription is high ($S_{retail} > 15\times$), but institutional subscription is anemic ($S_{QIB} < 2\times$), the engine triggers an automatic divergence penalty:
$$\Delta_{divergence} = 30.0 \text{ points}$$
This penalty alerts the user that retail bidders are acting as exit liquidity for institutional syndicates.

---

### 4.2 The Five-Pillar Quantitative Risk Scoring Engine
The core risk engine (`src/risk_engine.py`) evaluates candidate IPOs across five distinct pillar models, where each pillar yields a normalized score between $0$ (Lowest Risk) and $100$ (Highest Risk).

#### Pillar 1: Macro & Geopolitical Risk ($S_1$)
$$S_1 = (W_{war} \cdot 0.30) + (S_{chain} \cdot 10 \cdot 0.20) + (R_{rate} \cdot 0.20) + (P_{reg} \cdot 10 \cdot 0.15) + (T_{macro} \cdot 0.15)$$
Where $W_{war} \in \{10, 30, 65, 95\}$, $S_{chain} \in [0, 10]$, $R_{rate} \in \{15, 45, 85\}$, and $P_{reg} \in [0, 10]$.

#### Pillar 2: Founder & Corporate Governance ($S_2$)
Evaluates promoter alignment and capital allocation:
* **Offer for Sale (OFS) Penalty**:
 $$\text{Risk}_{OFS} = \begin{cases} 
 95.0 & \text{if } \text{OFS} \ge 85\% \\ 
 75.0 & \text{if } 65\% \le \text{OFS} < 85\% \\ 
 50.0 & \text{if } 40\% \le \text{OFS} < 65\% \\ 
 20.0 & \text{if } \text{OFS} < 40\% 
 \end{cases}$$
* **Promoter Retention Post-IPO**: Post-issue holding $< 20\%$ triggers severe risk ($90.0$), while holding $> 55\%$ yields safe governance ($15.0$).
* **Related-Party & Controversy Weights**:
 $$S_2 = (\text{Risk}_{OFS} \cdot 0.30) + (\text{Risk}_{promoter} \cdot 0.25) + ((10 - \text{Reputation}) \cdot 10 \cdot 0.25) + (\text{ControversyPenalty}) + (\text{RPT} \cdot 10 \cdot 0.20)$$

#### Pillar 3: Financial Health & Valuation ($S_3$)
Evaluates profitability, solvency, cash runway, and pricing perfection:
* Net Margin $< -20\%$ assigns margin risk $95.0$.
* Debt-to-Equity $> 2.5\times$ assigns balance sheet leverage risk $90.0$.
* Relative P/E: If candidate P/E exceeds peer median P/E by $> 50\%$, an aggressive overvaluation penalty is enforced.

#### Pillar 4: TAM & Competitive Moat ($S_4$)
Evaluates market growth runway, client concentration, and pricing power:
$$S_4 = (\text{Risk}_{TAM} \cdot 0.20) + (\text{Risk}_{concentration} \cdot 0.35) + (\text{Risk}_{moat} \cdot 0.25) + (\text{Risk}_{pricing} \cdot 0.20)$$
If the top 3 clients represent $> 60\%$ of total revenue, concentration risk is flagged at $90.0$.

#### Pillar 5: Sentiment & Demand ($S_5$)
$$S_5 = (\text{Risk}_{GMP} \cdot 0.35) + (\text{Risk}_{subscription} \cdot 0.35) + ((100 - \text{Sentiment}_{NLP}) \cdot 0.30) + \Delta_{divergence}$$

#### Composite Risk Index & Stress Multiplier
The raw composite score is synthesized using institutional factor weights:
$$\text{Score}_{raw} = \sum_{j=1}^5 w_j S_j = (0.20 S_1) + (0.25 S_2) + (0.25 S_3) + (0.15 S_4) + (0.15 S_5)$$

The final Composite Risk Score adjusts for macroeconomic stress:
$$\text{Score}_{composite} = \min\left(100.0, \max\left(0.0, \text{Score}_{raw} \times M_{stress}\right)\right)$$

| Score Range | Classification | Investment Stance Verdict |
| :---: | :---: | :--- |
| **0 – 28** | **LOW RISK** | **STRONG SUBSCRIBE** (High Fundamental Conviction) |
| **29 – 48** | **MODERATE RISK** | **SUBSCRIBE WITH DISCIPLINE** (Growth with Manageable Risk) |
| **49 – 68** | **HIGH RISK** | **LISTING GAINS ONLY / CAUTION ADVISED** |
| **69 – 100** | **EXTREME RISK**| **AVOID / PASS** (Capital Preservation Danger) |

---

### 4.3 Real-Time Macro Telemetry & Geopolitical Stress Testing
The telemetry subsystem (`src/market_data.py`) queries the Yahoo Finance API using vectorized requests:
```python
symbols = ["^NSEI", "^INDIAVIX", "CL=F", "^TNX", "GC=F"]
data = yf.download(symbols, period="5d", group_by="ticker", timeout=8)
```
From the live telemetry, the engine calculates:
1. **Crude Shock Percentage**: $\Delta_{\text{crude}} = \max\left(0, \frac{P_{\text{crude}} - 80.0}{80.0} \times 100\right)$
2. **10-Year Treasury Yield Pressure**: $\Delta_{\text{yield}} = \max\left(0, (Y_{\text{10Y}} - 4.5) \times 100\right) \text{ bps}$
3. **Dynamic Stress Multiplier ($M_{stress}$)**:
 $$M_{stress} = M_{war} \times \left( 1.0 + (\Delta_{\text{crude}} \times 0.004) + (\Delta_{\text{yield}} \times 0.001) - (\text{HypeShift} \times 0.003) \right)$$
 Where $M_{war} \in \{1.0 \text{ [Baseline]}, 1.15 \text{ [Tensions]}, 1.35 \text{ [Major Blockade]}\}$.

---

### 4.4 Stochastic Monte Carlo Simulation & Probability Modeling
To replace static listing price projections with probabilistic distributions, the platform executes a 1,000-trial Monte Carlo random walk (`src/charts.py`):
$$\Delta P_k \sim \mathcal{N}\left(\mu = \text{GMP} - (\mu_{war} \times 8.0) - (\mu_{rate} \times 5.0), \, \sigma = 12.0 + (\mu_{war} \times 6.0)\right)$$
This yields realistic probability density curves detailing the 5th percentile worst-case breakdown, median expected listing pop, and 95th percentile bull-case targets.

---

\newpage

# 5. RESULTS & EXPERIMENTAL EVALUATION

### 5.1 Case Study Archetypes & Benchmark Profiles
To validate the diagnostic efficacy of IPOSentry, five distinct IPO archetypes were calibrated and evaluated under baseline market conditions.

#### Table 5.1: Benchmark Evaluation Results
| Company Archetype | Sector | OFS % | P/E Ratio | Composite Score | Risk Category | Final Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **HealthPulse Diagnostics** | Healthcare Pathology | 22% | 29.5x | **21.8 / 100** | **LOW RISK** | **STRONG SUBSCRIBE** |
| **IronShield Defense** | Aerospace & Defense | 15% | 38.0x | **29.4 / 100** | **MODERATE RISK**| **SUBSCRIBE (GROWTH)** |
| **NeuralFlow AI Cloud** | AI & Infrastructure | 35% | -1.0x (Loss)| **46.8 / 100** | **MODERATE RISK**| **SUBSCRIBE WITH DISCIPLINE** |
| **Solaris Clean Infra** | Renewable Energy | 42% | 58.5x | **58.6 / 100** | **HIGH RISK** | **LISTING GAINS ONLY** |
| **QuickBite Express** | Quick Commerce | 92% | -1.0x (Loss)| **79.5 / 100** | **EXTREME RISK**| **AVOID / PASS (RETAIL TRAP)**|

#### Analysis of Findings:
1. **HealthPulse Diagnostics**: Exhibits low debt ($0.12\times$ D/E), strong net margins ($19.8\%$), clean promoter record ($9.5/10$), and modest OFS ($22\%$). The engine correctly awarded a **21.8 Low Risk** score with a $91.5\%$ 3-Year Compounder Rating.
2. **QuickBite Express**: Characterized by $92\%$ OFS (promoter and VC exit), heavy cash burn ($-28.5\%$ margin), and severe demand divergence (Retail $38\times$ vs QIB $0.8\times$). The engine successfully flagged the offering as an **Extreme Speculative Risk (79.5/100)**, warning investors against capital destruction.

---

### 5.2 Real-World Application Scenario: Reliance Jio IPO Simulation
Evaluating an impending mega-offering like **Reliance Jio Infocomm** demonstrates the versatility of the engine:
* **Governance (Score: 12.5)**: Backed by Reliance Industries (Mukesh Ambani) with global institutional partners (Google, Meta, KKR). Post-issue promoter holding $> 65\%$.
* **TAM & Moat (Score: 14.0)**: Duopoly market structure in India telecom, 470M+ subscribers, captive 5G standalone network.
* **Financial Health (Score: 28.0)**: EBITDA margins $\approx 50\%$, expanding ARPU, positive free cash flow. Benchmarked against Bharti Airtel (`BHARTIARTL.NS`).
* **Predicted Stance**: **STRONG SUBSCRIBE** with high listing pop probability ($> 78\%$) and outstanding 3-year compounder viability ($> 85\%$).

---

### 5.3 Macroeconomic Stress Testing Experiments
Testing the sensitivity of the composite risk scores under simulated external shocks demonstrates how macroeconomic volatility alters investment safety:

#### Table 5.2: Stress-Test Multiplier Sensitivity on "Solaris Clean Infra"
| Simulation Scenario | War Factor | Crude Spike | Rate Hike | Multiplier ($M_{stress}$) | Stressed Score | Stressed Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Baseline Conditions** | 1.0x | 0% | 0 bps | 1.00x | **58.6 / 100** | Listing Gains Only |
| **Regional Energy Crisis**| 1.15x | +30% | +50 bps | 1.34x | **78.5 / 100** | **AVOID / PASS** |
| **Major War & Supply Shock**| 1.35x | +50% | +100 bps| 1.82x | **100.0 / 100**| **CRITICAL DANGER** |

*Finding*: Highly leveraged infrastructure offerings flip from viable short-term flips into toxic capital traps when crude oil and borrowing yields spike simultaneously.

---

### 5.4 Unit & Integration Verification Results
The test suite (`test_risk_engine.py`) exercises the core modules autonomously:
```bash
Testing NLP Analyzer...
[PASSED] NLP headline analysis passed.
[PASSED] NLP news stream analysis passed.

Testing Risk Engine...
[PASSED] QuickBite high-risk score passed (Score: 79.5 >= 65).
[PASSED] HealthPulse low-risk score passed (Score: 21.8 <= 30).
[PASSED] Composite risk weighting integrity verified (Sum of weights == 1.0).

Testing Visualization & Memo Engine...
[PASSED] Risk gauge generation passed.
[PASSED] Radar chart generation passed.
[PASSED] Seaborn correlation heatmap passed.
[PASSED] Monte Carlo stochastic walk verified (1000 trials).
[PASSED] Investment memo generation passed.
```

---

\newpage

# 6. SUMMARY AND CONCLUSIONS

### 6.1 Project Summary
The **IPOSentry** project successfully demonstrates the fusion of financial engineering, natural language processing, and modern data science web architecture to solve the critical problem of IPO risk evaluation. By replacing guesswork and unverified social media hype with a deterministic 5-Pillar quantitative model, the system provides retail and institutional investors with an objective, data-backed analytical shield.

### 6.2 Key Takeaways & Contributions
1. **Multi-Factor Synergy**: Quantified for the first time the interaction between forensic corporate governance (OFS %) and real-time macroeconomic shocks.
2. **Divergence Detection**: Implemented an automated algorithmic guardrail to protect retail participants from institutional exit traps.
3. **Resilient Architecture**: Engineered a zero-crash data pipeline with automated `yfinance` caching and fallback mechanics.
4. **Institutional Deliverables**: Formulated a standardized automated research memorandum that accelerates due diligence from hours to seconds.

### 6.3 Future Scope & Enhancements
1. **Automated DRHP PDF Parsing**: Integrating OCR and Large Language Models (LLMs via Gemini / LangChain) to parse raw 800-page SEBI prospectus PDFs directly from regulatory depositories.
2. **Transformer-Based NLP (FinBERT)**: Upgrading the lexicon NLP engine to a fine-tuned domain-specific Transformer model for deeper contextual risk understanding.
3. **Broker API Webhook Execution**: Integrating zero-commission discount broker APIs (Zerodha Kite, Upstox, AngelOne) to allow one-click automated order placement based on the generated investment verdicts.

---

\newpage

# 7. REFERENCES

1. Damodaran, A. (2012). *Investment Valuation: Tools and Techniques for Determining the Value of Any Asset*. John Wiley & Sons.
2. Ritter, J. R. (1991). "The Long-Run Performance of Initial Public Offerings." *The Journal of Finance*, 46(1), 3-27.
3. Loughran, T., & Ritter, J. R. (2002). "Why Don't Issuers Get Upset About Leaving Money on the Table in IPOs?" *The Review of Financial Studies*, 15(2), 413-444.
4. Aggarwal, R. (2000). "Stabilization Activities by Underwriters in Initial Public Offerings." *The Journal of Finance*, 55(3), 1075-1103.
5. Securities and Exchange Board of India (SEBI). (2018). *Issue of Capital and Disclosure Requirements (ICDR) Regulations*. Government of India.
6. McKinney, W. (2010). "Data Structures for Statistical Computing in Python." *Proceedings of the 9th Python in Science Conference*, 51-56.
7. Streamlit Inc. (2024). *Streamlit Documentation: A faster way to build and share data apps*. https://docs.streamlit.io.
8. Yahoo Finance. (2024). *yfinance: Open-source financial data downloader*. https://github.com/ranaroussi/yfinance.
9. Waskom, M. L. (2021). "Seaborn: Statistical data visualization." *Journal of Open Source Software*, 6(60), 3021.
10. Hunter, J. D. (2007). "Matplotlib: A 2D Graphics Environment." *Computing in Science & Engineering*, 9(3), 90-95.

---

\newpage

# 8. APPENDIX

### Appendix A: Core Algorithm Snippets

#### 1. Five-Pillar Composite Risk Calculation (`src/risk_engine.py`)
```python
def compute_composite_risk(
 self, macro_eval, gov_eval, fin_eval, tam_eval, sent_eval, scenario_multiplier=1.0
) -> Dict[str, Any]:
 raw_composite = (
 (macro_eval["score"] * self.weights["macro_geopolitical"]) +
 (gov_eval["score"] * self.weights["founder_governance"]) +
 (fin_eval["score"] * self.weights["financial_valuation"]) +
 (tam_eval["score"] * self.weights["tam_moat"]) +
 (sent_eval["score"] * self.weights["sentiment_demand"])
 )
 composite_score = round(min(100.0, max(0.0, raw_composite * scenario_multiplier)), 1)
 
 # Classification logic
 if composite_score <= 28:
 risk_category, verdict = "LOW RISK", "STRONG SUBSCRIBE (High Fundamental Conviction)"
 elif composite_score <= 48:
 risk_category, verdict = "MODERATE RISK", "SUBSCRIBE WITH DISCIPLINE"
 elif composite_score <= 68:
 risk_category, verdict = "HIGH RISK", "LISTING GAINS ONLY / CAUTION ADVISED"
 else:
 risk_category, verdict = "EXTREME SPECULATIVE RISK", "AVOID / PASS"

 listing_pop_prob = round(max(5.0, min(95.0, 100.0 - (sent_eval["score"] * 0.70) - (fin_eval["score"] * 0.30))), 1)
 compounder_score = round(max(5.0, min(95.0, 100.0 - (gov_eval["score"] * 0.40) - (fin_eval["score"] * 0.40) - (tam_eval["score"] * 0.20))), 1)

 return {
 "composite_score": composite_score,
 "risk_category": risk_category,
 "verdict": verdict,
 "listing_pop_probability": listing_pop_prob,
 "long_term_compounder_score": compounder_score,
 "pillar_breakdown": {
 "Macro & Geopolitical": macro_eval["score"],
 "Founder & Governance": gov_eval["score"],
 "Financials & Valuation": fin_eval["score"],
 "TAM & Competitive Moat": tam_eval["score"],
 "Public Sentiment & Demand": sent_eval["score"]
 }
 }
```

---

### Appendix B: Deployment & Local Execution Guide

1. **Clone or Navigate to the Workspace Directory**:
 ```powershell
 cd c:\Users\mansi\Desktop\ipo-risk-analyzer
 ```

2. **Create and Activate Python Virtual Environment**:
 ```powershell
 python -m venv venv
 .\venv\Scripts\activate
 ```

3. **Install Project Dependencies**:
 ```powershell
 pip install -r requirements.txt
 ```

4. **Run Unit & Integration Test Verification**:
 ```powershell
 python test_risk_engine.py
 ```

5. **Launch the Reactive Streamlit Financial Dashboard**:
 ```powershell
 streamlit run app.py
 ```
 *The application will launch on local port `http://localhost:8501`.*

---

### Appendix C: Sample Institutional Investment Memo Output

```markdown
# INSTITUTIONAL IPO RISK DOSSIER & INVESTMENT MEMO
**Company:** QuickBite Express Delivery (QBITE) 
**Sector:** Consumer Internet & Quick Commerce Logistics 
**Evaluation Date:** 2026-10-26 19:30 
**Stress Scenario:** War Mode: Baseline, Oil Spike: +0%, Rate Hike: +0 bps 

---

## EXECUTIVE VERDICT & RISK RATING

| Metric | Score / Status | Assessment |
| :--- | :--- | :--- |
| **Composite Risk Index** | **79.5 / 100** | **EXTREME SPECULATIVE RISK** |
| **Primary Recommendation** | **AVOID / PASS (Capital Preservation Danger)** | Actionable Stance |
| **Listing Day Pop Probability** | **18.5%** | Short-Term Gain Probability |
| **3-Year Compounder Potential** | **12.0%** | Long-Term Compounding Rating |
| **Investor Suitability** | *Not recommended; elevated capital destruction risk.* | Portfolio Alignment |

---

## FIVE-PILLAR RISK BREAKDOWN
1. Macro & Geopolitical Friction: `51.0/100` (Moderate war/oil sensitivity)
2. Founder & Governance Quality: `92.0/100` (CRITICAL: 92% OFS exit by PE/VCs)
3. Financial Health & Valuation: `95.0/100` (Negative margins -28.5%, high burn)
4. TAM & Competitive Moat: `68.0/100` (Price taker, intense commoditization)
5. Public Sentiment & Demand: `88.0/100` (Divergence: Retail hyped, QIBs absent)

## IDENTIFIED RED FLAGS
- Heavy Offer for Sale (OFS): 92.0% of issue is existing investors cashing out!
- Company is heavily loss-making (Net Margin -28.5%).
- Severe Demand Divergence: Retail is overbidding while Institutional smart money is absent.
```

---
**[END OF REPORT]**
