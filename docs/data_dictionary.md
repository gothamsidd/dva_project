# Data Dictionary
## Stack Overflow Developer Survey 2024

**Source:** https://survey.stackoverflow.co/  
**File:** `survey_results_public.csv`  
**Total Rows:** ~65,000 | **Total Columns:** 80+  
**Last Updated:** April 2024

---

## Column Reference

| Column Name | Data Type | Description | Example Values | Analytical Use |
|-------------|-----------|-------------|----------------|----------------|
| `ResponseId` | Integer | Unique identifier for each survey respondent | 1, 2, 3... | Row ID only — excluded from analysis |
| `MainBranch` | Categorical | Whether respondent is a professional developer | "I am a developer by profession", "I am learning to code" | Filter for professional dev analysis |
| `Age` | Categorical | Age range of respondent | "25-34 years old", "18-24 years old" | Demographic segmentation |
| `Employment` | Categorical | Current employment status | "Employed, full-time", "Independent contractor" | Workforce segmentation |
| `RemoteWork` | Categorical | Work arrangement | "Remote", "Hybrid (some remote, some in-person)", "In-person" | Remote work analysis — KEY KPI |
| `EdLevel` | Categorical | Highest level of education | "Bachelor's degree", "Master's degree", "Some college" | Education impact on salary |
| `YearsCode` | Numeric/Text | Total years of coding experience | "5", "10", "Less than 1 year", "More than 50 years" | Experience analysis — KEY KPI |
| `YearsCodePro` | Numeric/Text | Years of professional coding experience | "3", "7", "Less than 1 year" | Professional experience analysis |
| `DevType` | Categorical (multi-select) | Developer role/type | "Full-stack developer", "Data scientist", "DevOps specialist" | Role segmentation |
| `OrgSize` | Categorical | Size of employing organization | "2-19 employees", "1,000-4,999 employees", "10,000 or more employees" | Org size compensation analysis |
| `Country` | Categorical | Country of residence | "United States of America", "India", "Germany" | Geographic analysis — KEY KPI |
| `LanguageHaveWorkedWith` | Categorical (multi-select) | Programming languages used in past year | "Python", "JavaScript", "TypeScript;Python" | Tech stack analysis |
| `LanguageWantToWorkWith` | Categorical (multi-select) | Programming languages wanted to work with | "Rust", "Go", "Kotlin" | Future demand analysis |
| `DatabaseHaveWorkedWith` | Categorical (multi-select) | Databases used in past year | "PostgreSQL", "MySQL", "MongoDB" | Database adoption tracking |
| `DatabaseWantToWorkWith` | Categorical (multi-select) | Databases wanted to work with | "Redis", "Snowflake", "BigQuery" | Future database demand |
| `PlatformHaveWorkedWith` | Categorical (multi-select) | Cloud/platform technologies used | "AWS", "Google Cloud", "Microsoft Azure" | Cloud adoption analysis |
| `WebframeHaveWorkedWith` | Categorical (multi-select) | Web frameworks used | "React", "Node.js", "Django" | Framework popularity |
| `MiscTechHaveWorkedWith` | Categorical (multi-select) | Other technologies used | "Docker", "Kubernetes", "Terraform" | DevOps/infra tech tracking |
| `AISearchHaveBeenUseful` | Categorical | Whether AI search tools were useful | "Very useful", "Somewhat useful", "Not useful at all" | AI adoption sentiment |
| `NEWCollabToolsHaveWorkedWith` | Categorical (multi-select) | Collaboration tools used | "GitHub", "Jira", "Slack" | Dev tooling analysis |
| `OpSysProfessional use` | Categorical (multi-select) | OS used for professional work | "Windows", "macOS", "Linux-based" | Platform preference |
| `ConvertedCompYearly` | Numeric (Float) | Annual compensation in USD (converted) | 85000.0, 120000.0, 45000.0 | Salary analysis — KEY KPI |
| `JobSat` | Categorical | Job satisfaction level | "Very satisfied", "Slightly satisfied", "Very dissatisfied" | Satisfaction analysis — KEY KPI |
| `WorkExp` | Numeric | Total years of professional work experience | 5, 12, 0.5 | Experience-salary correlation |
| `Industry` | Categorical | Industry of current employer | "Information Services", "Financial Services", "Healthcare" | Industry compensation benchmarking |
| `SOVisitFreq` | Categorical | Frequency of visiting Stack Overflow | "Daily or almost daily", "A few times per week" | Community engagement |
| `SOAccount` | Categorical | Has a Stack Overflow account | "Yes", "No" | Engagement indicator |
| `TBranch` | Categorical | Involved in technical decisions | "Yes", "No" | Decision-making role |
| `ICorPM` | Categorical | Individual contributor or people manager | "Individual contributor", "People manager" | Seniority segmentation |
| `Sexuality` | Categorical | Sexual orientation (optional) | "Straight / Heterosexual", "Gay or Lesbian" | DEI analysis (optional) |
| `Ethnicity` | Categorical | Ethnicity (optional, multi-select) | "White or of European descent", "South Asian" | DEI analysis (optional) |
| `Accessibility` | Categorical | Disability or accessibility conditions | "None of the above", "Blind / visually impaired" | Inclusion analysis |
| `MentalHealth` | Categorical | Mental health conditions | "None of the above", "Anxiety disorder" | Wellbeing analysis |

---

## Analytical Columns Selected for This Project

The following **12 core columns** form the primary analytical dataset:

| # | Column | Type | Role in Analysis |
|---|--------|------|-----------------|
| 1 | `Country` | Categorical | Geographic segmentation |
| 2 | `EdLevel` | Categorical | Education impact on salary |
| 3 | `YearsCodePro` | Numeric | Primary experience variable |
| 4 | `DevType` | Categorical | Role-based compensation |
| 5 | `OrgSize` | Categorical | Org size compensation impact |
| 6 | `RemoteWork` | Categorical | Remote work analysis |
| 7 | `LanguageHaveWorkedWith` | Multi-select | Tech stack profiling |
| 8 | `LanguageWantToWorkWith` | Multi-select | Future demand mapping |
| 9 | `ConvertedCompYearly` | Numeric | Primary dependent variable (salary) |
| 10 | `JobSat` | Ordinal | Satisfaction KPI |
| 11 | `Industry` | Categorical | Industry benchmarking |
| 12 | `AISearchHaveBeenUseful` | Categorical | AI tool adoption |

---

## Data Quality Notes

| Issue | Affected Columns | Handling Strategy |
|-------|-----------------|-------------------|
| Missing compensation values | `ConvertedCompYearly` | ~30% missing — imputed at median by country/role or excluded from salary analysis |
| Extreme outliers | `ConvertedCompYearly` | Values above $2M USD or below $1,000 USD capped/removed as data entry errors |
| Multi-value strings | `LanguageHaveWorkedWith`, `DevType` | Exploded (split on `;`) for frequency analysis |
| Free-text numeric ranges | `YearsCode`, `YearsCodePro` | Mapped to numeric midpoints (e.g., "5-9 years" → 7) |
| Inconsistent categories | `EdLevel`, `Employment` | Standardized to consolidated groupings |
| Duplicate responses | `ResponseId` | Checked via deduplication on ResponseId |

---

## Derived Columns (Created During ETL)

| Column | Source | Description |
|--------|--------|-------------|
| `exp_group` | `YearsCodePro` | Experience bucket: Junior (<3y), Mid (3–7y), Senior (7–15y), Principal (15y+) |
| `comp_usd_clean` | `ConvertedCompYearly` | Salary after outlier removal and null imputation |
| `remote_binary` | `RemoteWork` | 1 = Remote/Hybrid, 0 = In-person |
| `jobsat_score` | `JobSat` | Ordinal encoding: Very Satisfied=5, Satisfied=4, Neutral=3, Dissatisfied=2, Very Dissatisfied=1 |
| `top_language` | `LanguageHaveWorkedWith` | Primary language (first listed) |
| `ai_user` | `AISearchHaveBeenUseful` | 1 = finds AI useful, 0 = does not |
| `org_size_group` | `OrgSize` | Startup (<20), SME (20–499), Enterprise (500+) |

---

*Data Dictionary v1.0 — NST DVA Capstone 2 | April 2026*
