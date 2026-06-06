# 📚 Multi-Domain Data Analysis Portfolio (Month 2 Capstone)

Welcome to my professional Data Analysis Portfolio showcase. This repository contains **5 comprehensive data engineering and analysis projects** spanning multiple distinct industries (Retail, Education, Climate, Finance/Real Estate, and Healthcare). 

The entire codebase is built using clean, modular, and performance-optimized Python pipelines that automate ingestion, handle data quality validation checks, calculate advanced statistical testing models, and generate publication-grade executive PDF briefs.

---

## 🛠️ Technical Ecosystem & Architecture
* **Language:** Python 3.11+
* **Data Manipulation:** `pandas`, `numpy`
* **Statistical Methods:** `scipy.stats` (ANOVA F-tests, Pearson Linear Correlation Matrices)
* **Visualization Suite:** `matplotlib`, `seaborn`
* **Automated Reporting:** `reportlab` (Dynamic enterprise PDF compiler engine)

---

## 📁 Repository Structure Checklist
The project directories are strictly organized as follows to align with professional deployment expectations:

```text
data_analysis_portfolio/
├── data/                      # Validated industry CSV datasets
├── src/                       # Reusable core programmatic architecture
│   ├── analytics.py           # Core analytics pipelines & chart rendering
│   ├── report_generator.py    # Master pipeline console driver script
│   ├── generate_simulated_data.py # Dynamic synthetic data factory
│   └── build_pdf_reports.py   # Corporate PDF printing layout script
├── visualizations/            # 15+ generated PNG statistical matrices
├── reports/                   # Compiled executive business PDF briefs
├── requirements.txt           # Python environment dependencies
└── README.md                  # Comprehensive portfolio documentation
📋 Project Breakdown & Key Analytics Portfolios
🛒 Project 1: Supermarket Sales Operations Analysis (Retail Domain)
Objective: Audit customer behavior, hourly foot traffic patterns, and categorical line revenue weights.

Core Discoveries: Total Gross Revenue achieved $519,280.69 across 2,000 transactions. Operational bottleneck isolated at 18:00 (6:00 PM) as the absolute peak floor-traffic timeframe.

Actionable Recommendation: Reallocate secondary cashier roles to active lanes by 17:30 daily to cut transaction processing latency.

🎓 Project 2: Student Academic Telemetry (Education Domain)
Objective: Isolate the impact of physical class attendance metrics against final academic grade curve spreads.

Core Discoveries: Calculated a robust Pearson linear correlation index of 0.82 between student attendance velocity and test scores.

Actionable Recommendation: Build automated proactive notification flags for institutional tracking software when a student's individual attendance profile dips below 80%.

☀️ Project 3: Micro-Climate Meteorological Study (Weather Domain)
Objective: Track year-long daily temperature movements and rain saturation intensity profiles.

Core Discoveries: Captured a peak systemic anomaly heat spike of 42.8°C and an accumulated year-long municipal downpour depth of 470.9 mm.

Actionable Recommendation: Inject the generated distribution models into local water utility architectures to accurately forecast flash downpour capacity risks.

🏠 Project 4: Property Asset Capital Finance Evaluation (Real Estate Domain)
Objective: Evaluate independent asset drivers (square footage, property age, geographic placement markers) via multi-variable testing.

Core Discoveries: Baseline average valuation indexed at $24,883,658.33. A One-Way ANOVA test yielded a highly significant P-Value of 3.33e-22, mathematically proving geographic sub-regions hold overwhelming pricing control independent of building age.

Actionable Recommendation: Re-calibrate investment risk weights away from structural age factors and shift focus directly onto municipal neighborhood growth boundaries.

🏥 Project 5: Clinical Systems Resource Optimization (Healthcare Domain)
Objective: Isolate clinical occupancy lifetimes to improve treatment cost efficiencies.

Core Discoveries: Identified an average patient stay window of 4.9 Days, producing a total financial footprint of $3,844,514.86.

Actionable Recommendation: Scale up outpatient clinical transitional care tracks to safely drop typical inpatient bed-stay windows to 4.2 days, preserving critical emergency room capacity.

🛡️ Data Quality Audit & Testing Evidence
To ensure full data integrity, the pipeline runs a centralized validate_and_clean framework before executing any analytical equations:

Missing Data Scrubbing: Automatically detects empty cells. Numbers are cleanly imputed with group medians, and text cells are filled with categorical modes.

Duplication Interception: Enforces drop-filters across identical rows to avoid skewing summary statistics.

Data Type Casting: Automatically standardizes messy text timestamps into robust native datetime64 data objects.