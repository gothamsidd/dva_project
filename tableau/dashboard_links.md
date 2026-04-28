# Tableau Dashboard Links
## NST DVA Capstone 2 | Decoding Developer Ecosystems

---

## Published Dashboard

| Dashboard | Link | Status |
|-----------|------|--------|
| Developer Ecosystem Analysis | [ADD LINK AFTER PUBLISHING] | Pending Publication |

> **Instructions:** After publishing your Tableau Public dashboard, replace `[ADD LINK AFTER PUBLISHING]` with the actual URL. Format: `https://public.tableau.com/app/profile/[your-username]/viz/[dashboard-name]`

---

## Dashboard Architecture

### Sheet 1 — Global Salary Intelligence Map
- **Chart type:** Filled map (geographic)
- **Data source:** `kpi_country_salary.csv`
- **Measure:** Median Annual Salary (USD)
- **Color:** Salary gradient (low = light blue, high = dark blue)
- **Tooltip:** Country, Median Salary, Respondent Count, Remote Work %
- **Filter:** Minimum respondent threshold slider (50–500)

### Sheet 2 — Experience-Salary Curve
- **Chart type:** Bar chart + line overlay
- **Data source:** `kpi_experience_salary.csv`
- **Measure:** Median Salary by Experience Group
- **Color:** Gradient by experience tier
- **Tooltip:** Experience Group, Median Salary, Salary Growth Index
- **Filter:** None (all groups shown)

### Sheet 3 — Remote Work Impact Dashboard
- **Chart type:** Side-by-side bar charts
- **Data source:** `kpi_remote_work.csv`
- **Measures:** (1) Work Mode Distribution (%), (2) Avg Job Satisfaction by Mode, (3) Median Salary by Mode
- **Filter:** Country filter (interactive)

### Sheet 4 — Technology Demand Gap
- **Chart type:** Diverging bar chart (lollipop)
- **Data source:** `kpi_tech_demand_gap.csv`
- **Measure:** Demand Gap (% Want to Use − % Currently Use)
- **Color:** Positive gap = green (growing demand), Negative = red (saturated)
- **Filter:** Show Top N languages slider

### Dashboard 1 — Executive Summary
- Combines all 4 sheets with shared Country filter
- KPI scorecards at top: Global Median Salary | Remote Adoption Rate | Avg Satisfaction | AI Adoption Rate
- Interactive: Filter by Country, Experience Group, Work Mode

---

## Tableau Setup Instructions

1. **Open Tableau Public** (free at https://public.tableau.com)
2. **Connect to data:** File → `data/processed/tableau_exports/master_for_tableau.csv`
3. **Build Sheet 1** (Map): Drag `Country` to Detail, `ConvertedCompYearly` to Color (Median aggregation)
4. **Build Sheet 2** (Experience): Drag `exp_group` to Columns, `ConvertedCompYearly` to Rows (Median)
5. **Build Sheet 3** (Remote): Drag `remote_clean` to Columns, build dual-axis for salary + satisfaction
6. **Build Sheet 4** (Tech): Use `kpi_tech_demand_gap.csv`, sort by demand_gap descending
7. **Add Filters:** Add Country, Experience Group, and Work Mode as interactive filters
8. **Publish:** Server → Tableau Public → Save to Tableau Public
9. **Copy URL** and paste below

---

## Published URL

```
https://public.tableau.com/app/profile/[YOUR-USERNAME]/viz/[DASHBOARD-NAME]
```

*Replace this with your actual dashboard URL after publishing.*

---

## Screenshots

Place dashboard screenshots in `tableau/screenshots/`:
- `screenshot_01_global_map.png`
- `screenshot_02_experience_salary.png`
- `screenshot_03_remote_work.png`
- `screenshot_04_tech_demand.png`
- `screenshot_05_full_dashboard.png`

---

*Last updated: April 28, 2026 | NST DVA Capstone 2*
