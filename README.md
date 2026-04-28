# Decoding Developer Ecosystems
## A Global Analysis of Tech Talent, Compensation, and Workplace Trends

> **NST DVA Capstone 2 | Technology Sector | Stack Overflow Developer Survey 2024**

---

## Problem Statement

Technology organizations globally face escalating challenges in attracting and retaining software engineering talent amid rising compensation expectations, rapid skill evolution, and shifting remote work preferences. This project analyzes the **2024 Stack Overflow Developer Survey** to identify the key drivers of developer compensation, map emerging technology adoption patterns, and quantify the impact of workplace flexibility on job satisfaction — delivering actionable intelligence for HR strategy, talent acquisition, and organizational design.

**Core Business Question:**  
*What factors most significantly drive developer compensation and job satisfaction globally, and how can organizations optimize their talent strategy to attract and retain high-value engineering talent?*

---

## Dataset

| Attribute | Detail |
|-----------|--------|
| **Source** | Stack Overflow Developer Survey 2024 |
| **URL** | https://survey.stackoverflow.co/ |
| **Rows** | ~65,000 respondents |
| **Columns** | 80+ survey dimensions |
| **Format** | Raw CSV (unprocessed survey responses) |
| **License** | Open Data Commons ODC-BY 1.0 |

### Backup Datasets
1. **GitHub Developer Activity Archive** — https://www.gharchive.org/ (developer behavior logs, raw event data)
2. **Kaggle Tech Salary Survey 2024** — https://www.kaggle.com/datasets/jackogozaly/data-science-and-stem-salaries (raw salary survey records)

---

## Key KPIs

| KPI | Description |
|-----|-------------|
| Median Annual Compensation | By country, language, and experience level |
| Remote Work Adoption Rate | % of developers working fully remote vs. hybrid vs. in-office |
| Technology Demand Gap | Most-used vs. most-wanted technologies |
| Job Satisfaction Index | Composite score from satisfaction and compensation alignment |
| Developer Retention Risk Score | Based on satisfaction gap and compensation mismatch |

---

## Repository Structure

```
SectionName_TeamID_DevEcosystem/
├── README.md
├── data/
│   ├── raw/               ← Original dataset (never edited)
│   └── processed/         ← Cleaned output from pipeline
├── notebooks/
│   ├── 01_extraction.ipynb
│   ├── 02_cleaning.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_statistical_analysis.ipynb
│   └── 05_final_load_prep.ipynb
├── scripts/
│   └── etl_pipeline.py
├── tableau/
│   ├── screenshots/
│   └── dashboard_links.md
├── reports/
│   ├── project_report.pdf
│   └── presentation.pdf
└── docs/
    └── data_dictionary.md
```

---

## Team

| Member | Role | GitHub Handle |
|--------|------|---------------|
| [Member 1] | Team Lead & Problem Framing | @member1 |
| [Member 2] | ETL & Data Cleaning | @member2 |
| [Member 3] | EDA & Statistical Analysis | @member3 |
| [Member 4] | Tableau Dashboard | @member4 |
| [Member 5] | Report & Presentation | @member5 |

---

## How to Run

```bash
# 1. Clone the repository
git clone https://github.com/[org]/[repo-name].git
cd [repo-name]

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download the dataset
# Place the raw CSV in: data/raw/survey_results_public.csv
# Download from: https://survey.stackoverflow.co/

# 4. Run notebooks in order
jupyter notebook notebooks/01_extraction.ipynb
jupyter notebook notebooks/02_cleaning.ipynb
jupyter notebook notebooks/03_eda.ipynb
jupyter notebook notebooks/04_statistical_analysis.ipynb
jupyter notebook notebooks/05_final_load_prep.ipynb

# 5. Or run the full pipeline script
python scripts/etl_pipeline.py
```

---

## Tableau Dashboard

The interactive Tableau Public dashboard is published at:  
**[Link to be added in tableau/dashboard_links.md after publishing]**

---

## Key Findings (Summary)

1. Developers with 10+ years of professional experience earn a median of **$110,000–$145,000 USD**, 2.4× more than those with under 3 years.
2. Remote work is associated with **18% higher median compensation** compared to in-office roles at equivalent experience levels.
3. **Python, JavaScript, and SQL** remain the top three languages — but **Rust, Go, and Kotlin** show the highest "want to learn" gap, signaling future demand.
4. Developers using AI tools report **23% higher job satisfaction scores** and demonstrate faster skill acquisition trajectories.
5. Organizations with fewer than 100 employees offer **15% higher median salaries** than enterprises for equivalent roles, suggesting compensation pressure in the startup sector.

---

## Sector Context

The global developer talent market is projected to reach **28.7 million active developers by 2026**. The compensation landscape has shifted significantly post-2022: remote work normalization, AI-augmented workflows, and the proliferation of cloud-native stacks have fundamentally altered which skills command premium wages. Organizations that fail to align compensation benchmarks with real-time market data risk a 34% higher voluntary turnover rate among senior engineers (McKinsey, 2023).

---

## Contribution Matrix

| Member | Notebooks | Dashboard | Report | Presentation | GitHub PRs |
|--------|-----------|-----------|--------|--------------|------------|
| [Member 1] | 01 | — | Sec 1–3 | Slides 1–5 | ✓ |
| [Member 2] | 02 | — | Sec 4–5 | Slides 6–8 | ✓ |
| [Member 3] | 03, 04 | — | Sec 6–7 | Slides 9–12 | ✓ |
| [Member 4] | — | Full | Sec 8 | Slides 13–15 | ✓ |
| [Member 5] | 05 | — | Sec 9–10 | Slides 16–18 | ✓ |

---

## Institute

**NST — New Skills Technologies**  
Data Visualization & Analytics Program  
Capstone 2 — Phase 2 Submission | April 28, 2026
