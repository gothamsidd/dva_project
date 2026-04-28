"""
ETL Pipeline — Decoding Developer Ecosystems
NST DVA Capstone 2 | Stack Overflow Developer Survey 2024

Usage:
    python scripts/etl_pipeline.py

Description:
    Full modular ETL pipeline that runs extraction, cleaning, transformation,
    and Tableau export in a single command. Each step is logged.
"""

import pandas as pd
import numpy as np
import os
import logging
from datetime import datetime

# ─── Logging Setup ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s — %(message)s',
    datefmt='%H:%M:%S',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('etl_run.log', mode='w')
    ]
)
log = logging.getLogger(__name__)

# ─── Configuration ──────────────────────────────────────────────────────────────
RAW_PATH = 'data/raw/survey_results_public.csv'
EXTRACTED_PATH = 'data/processed/01_extracted.csv'
CLEANED_PATH = 'data/processed/02_cleaned.csv'
TABLEAU_PATH = 'data/processed/tableau_exports/'

SALARY_MIN = 1_000
SALARY_MAX = 2_000_000
MIN_COUNTRY_RESPONDENTS = 50
SIGNIFICANCE_LEVEL = 0.05

CORE_COLUMNS = [
    'ResponseId', 'Country', 'EdLevel', 'YearsCodePro', 'DevType',
    'OrgSize', 'RemoteWork', 'LanguageHaveWorkedWith', 'LanguageWantToWorkWith',
    'ConvertedCompYearly', 'JobSat', 'Industry', 'AISearchHaveBeenUseful',
    'Employment', 'MainBranch', 'Age'
]


# ─── Step 1: Extract ────────────────────────────────────────────────────────────
def extract(raw_path: str) -> pd.DataFrame:
    """Load raw dataset and select core analytical columns."""
    log.info(f'EXTRACT — Loading: {raw_path}')
    df = pd.read_csv(raw_path, low_memory=False)
    log.info(f'  Raw shape: {df.shape[0]:,} rows × {df.shape[1]} columns')

    available = [c for c in CORE_COLUMNS if c in df.columns]
    df = df[available].copy()
    log.info(f'  Selected {len(available)} core columns')
    log.info(f'  Extracted shape: {df.shape}')
    return df


# ─── Step 2: Filter ─────────────────────────────────────────────────────────────
def filter_respondents(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only professional, employed developers."""
    before = len(df)

    if 'MainBranch' in df.columns:
        df = df[df['MainBranch'] == 'I am a developer by profession'].copy()
        log.info(f'  Filter professional devs: {before:,} → {len(df):,} (removed {before - len(df):,})')

    before = len(df)
    if 'Employment' in df.columns:
        employed = ['Employed, full-time', 'Employed, part-time',
                    'Independent contractor, freelancer, or self-employed']
        df = df[df['Employment'].isin(employed)].copy()
        log.info(f'  Filter employed: {before:,} → {len(df):,} (removed {before - len(df):,})')

    return df


# ─── Step 3: Deduplicate ────────────────────────────────────────────────────────
def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    key = 'ResponseId' if 'ResponseId' in df.columns else None
    df = df.drop_duplicates(subset=[key] if key else None).copy()
    log.info(f'  Deduplicate: {before:,} → {len(df):,} (removed {before - len(df):,})')
    return df


# ─── Step 4: Handle Salary ─────────────────────────────────────────────────────
def clean_salary(df: pd.DataFrame) -> pd.DataFrame:
    if 'ConvertedCompYearly' not in df.columns:
        return df

    df['has_salary'] = df['ConvertedCompYearly'].notna().astype(int)
    log.info(f'  Salary coverage: {df["has_salary"].sum():,} / {len(df):,} ({df["has_salary"].mean()*100:.1f}%)')

    # Country-level median imputation
    country_medians = df.groupby('Country')['ConvertedCompYearly'].median()
    df['comp_imputed'] = df['ConvertedCompYearly'].fillna(df['Country'].map(country_medians))
    df['comp_imputed'] = df['comp_imputed'].fillna(df['ConvertedCompYearly'].median())

    # Remove outliers
    before = len(df)
    within = (
        df['ConvertedCompYearly'].isna() |
        ((df['ConvertedCompYearly'] >= SALARY_MIN) & (df['ConvertedCompYearly'] <= SALARY_MAX))
    )
    df = df[within].copy()
    log.info(f'  Salary outlier removal: {before:,} → {len(df):,}')
    return df


# ─── Step 5: Transform ─────────────────────────────────────────────────────────
def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Apply all transformations and feature engineering."""

    # Experience numeric
    if 'YearsCodePro' in df.columns:
        exp_map = {
            'Less than 1 year': 0.5, '1 to 2 years': 1.5, '2 to 3 years': 2.5,
            '3 to 5 years': 4, '5 to 7 years': 6, '7 to 10 years': 8.5,
            '10 to 15 years': 12.5, '15 to 20 years': 17.5, '20 to 25 years': 22.5,
            '25 to 30 years': 27.5, 'More than 30 years': 35, 'More than 50 years': 52
        }
        df['yrs_exp_numeric'] = pd.to_numeric(df['YearsCodePro'], errors='coerce')
        mask = df['yrs_exp_numeric'].isna()
        df.loc[mask, 'yrs_exp_numeric'] = df.loc[mask, 'YearsCodePro'].map(exp_map)

        bins = [-1, 2, 5, 10, 15, 100]
        labels = ['Junior (0-2y)', 'Mid (3-5y)', 'Senior (6-10y)', 'Staff (11-15y)', 'Principal (15y+)']
        df['exp_group'] = pd.cut(df['yrs_exp_numeric'], bins=bins, labels=labels)
        log.info('  YearsCodePro → yrs_exp_numeric + exp_group')

    # Education standardization
    if 'EdLevel' in df.columns:
        ed_map = {
            "Bachelor's degree (B.A., B.S., B.Eng., etc.)": "Bachelor's Degree",
            "Master's degree (M.A., M.S., M.Eng., MBA, etc.)": "Master's Degree",
            'Professional degree (JD, MD, Ph.D, Ed.D, etc.)': 'PhD / Professional',
            'Other doctoral degree (Ph.D., Ed.D., etc.)': 'PhD / Professional',
            'Some college/university study without earning a degree': 'Some College',
            'Associate degree (A.A., A.S., etc.)': 'Associate Degree',
            'Secondary school (e.g. American high school, German Realschule or Gymnasium, etc.)': 'High School or Below',
            'Primary/elementary school': 'High School or Below',
            'Something else': 'Other'
        }
        df['ed_level_clean'] = df['EdLevel'].map(ed_map).fillna('Other')
        log.info('  EdLevel → ed_level_clean')

    # Remote work
    if 'RemoteWork' in df.columns:
        remote_map = {
            'Remote': 'Remote',
            'Hybrid (some remote, some in-person)': 'Hybrid',
            'In-person': 'In-Person'
        }
        df['remote_clean'] = df['RemoteWork'].map(remote_map).fillna('Unknown')
        df['remote_binary'] = df['remote_clean'].isin(['Remote', 'Hybrid']).astype(int)
        log.info('  RemoteWork → remote_clean + remote_binary')

    # Job satisfaction
    if 'JobSat' in df.columns:
        jobsat_map = {
            'Very satisfied': 5, 'Slightly satisfied': 4,
            'Neither satisfied nor dissatisfied': 3,
            'Slightly dissatisfied': 2, 'Very dissatisfied': 1
        }
        df['jobsat_score'] = df['JobSat'].map(jobsat_map)
        log.info('  JobSat → jobsat_score (1-5 ordinal)')

    # Org size
    if 'OrgSize' in df.columns:
        def map_org_size(x):
            if pd.isna(x):
                return 'Unknown'
            x = str(x)
            if any(s in x for s in ['Just me', '2 to 9', '10 to 19']):
                return 'Startup (<20)'
            elif any(s in x for s in ['20 to 99', '100 to 499']):
                return 'SME (20-499)'
            elif any(s in x for s in ['500 to 999', '1,000 to 4,999', '5,000 to 9,999']):
                return 'Large (500-9,999)'
            elif '10,000' in x:
                return 'Enterprise (10,000+)'
            return 'Unknown'
        df['org_size_group'] = df['OrgSize'].apply(map_org_size)
        log.info('  OrgSize → org_size_group')

    # AI user flag
    if 'AISearchHaveBeenUseful' in df.columns:
        df['ai_user'] = df['AISearchHaveBeenUseful'].apply(
            lambda x: 1 if str(x) in ['Very useful', 'Somewhat useful'] else 0
        )
        log.info('  AISearchHaveBeenUseful → ai_user (binary)')

    # Top language
    if 'LanguageHaveWorkedWith' in df.columns:
        df['top_language'] = df['LanguageHaveWorkedWith'].apply(
            lambda x: str(x).split(';')[0].strip() if pd.notna(x) else 'Unknown'
        )
        log.info('  LanguageHaveWorkedWith → top_language')

    return df


# ─── Step 6: Compute KPIs & Export ─────────────────────────────────────────────
def compute_kpis_and_export(df: pd.DataFrame) -> None:
    """Compute all KPIs and export Tableau-ready CSVs."""
    os.makedirs(TABLEAU_PATH, exist_ok=True)
    df_salary = df[df['has_salary'] == 1].dropna(subset=['ConvertedCompYearly'])

    # KPI 1: Country salary
    if 'Country' in df_salary.columns:
        kpi1 = df_salary.groupby('Country').agg(
            median_salary=('ConvertedCompYearly', 'median'),
            respondent_count=('ConvertedCompYearly', 'count'),
            remote_pct=('remote_binary', 'mean'),
            ai_adoption=('ai_user', 'mean'),
            avg_satisfaction=('jobsat_score', 'mean')
        ).reset_index()
        kpi1 = kpi1[kpi1['respondent_count'] >= MIN_COUNTRY_RESPONDENTS]
        kpi1.to_csv(f'{TABLEAU_PATH}kpi_country_salary.csv', index=False)
        log.info(f'  KPI 1 exported: {len(kpi1)} countries')

    # KPI 2: Experience vs salary
    if 'exp_group' in df_salary.columns:
        kpi2 = df_salary.groupby('exp_group', observed=True).agg(
            median_salary=('ConvertedCompYearly', 'median'),
            count=('ConvertedCompYearly', 'count'),
            avg_satisfaction=('jobsat_score', 'mean')
        ).reset_index()
        kpi2.to_csv(f'{TABLEAU_PATH}kpi_experience_salary.csv', index=False)
        log.info('  KPI 2 exported: experience salary')

    # KPI 3: Remote work
    if 'remote_clean' in df.columns:
        kpi3 = df.groupby('remote_clean').agg(
            count=('remote_clean', 'count'),
            avg_satisfaction=('jobsat_score', 'mean'),
            median_salary=('ConvertedCompYearly', 'median')
        ).reset_index()
        kpi3['pct_of_total'] = kpi3['count'] / kpi3['count'].sum() * 100
        kpi3.to_csv(f'{TABLEAU_PATH}kpi_remote_work.csv', index=False)
        log.info('  KPI 3 exported: remote work')

    # KPI 4: Tech demand gap
    if 'LanguageHaveWorkedWith' in df.columns and 'LanguageWantToWorkWith' in df.columns:
        total = len(df)
        used = df['LanguageHaveWorkedWith'].dropna().str.split(';').explode().str.strip().value_counts()
        wanted = df['LanguageWantToWorkWith'].dropna().str.split(';').explode().str.strip().value_counts()
        kpi4 = pd.DataFrame({
            'language': used.head(20).index,
            'pct_used': (used.head(20) / total * 100).values,
            'pct_wanted': (wanted.reindex(used.head(20).index).fillna(0) / total * 100).values
        })
        kpi4['demand_gap'] = kpi4['pct_wanted'] - kpi4['pct_used']
        kpi4.to_csv(f'{TABLEAU_PATH}kpi_tech_demand_gap.csv', index=False)
        log.info('  KPI 4 exported: tech demand gap')

    # Master export
    df.to_csv(f'{TABLEAU_PATH}master_for_tableau.csv', index=False)
    log.info(f'  Master export: {df.shape[0]:,} rows → master_for_tableau.csv')


# ─── Main Pipeline ──────────────────────────────────────────────────────────────
def run_pipeline():
    start_time = datetime.now()
    log.info('=' * 60)
    log.info('NST DVA CAPSTONE 2 — ETL PIPELINE STARTED')
    log.info('Project: Decoding Developer Ecosystems')
    log.info('Dataset: Stack Overflow Developer Survey 2024')
    log.info('=' * 60)

    # Create directories
    os.makedirs('data/processed', exist_ok=True)
    os.makedirs('data/processed/tableau_exports', exist_ok=True)

    # Run pipeline
    log.info('\n[1/6] EXTRACTION')
    df = extract(RAW_PATH)
    df.to_csv(EXTRACTED_PATH, index=False)

    log.info('\n[2/6] FILTER RESPONDENTS')
    df = filter_respondents(df)

    log.info('\n[3/6] DEDUPLICATION')
    df = deduplicate(df)

    log.info('\n[4/6] SALARY CLEANING')
    df = clean_salary(df)

    log.info('\n[5/6] TRANSFORMATION & FEATURE ENGINEERING')
    df = transform(df)
    df.to_csv(CLEANED_PATH, index=False)
    log.info(f'  Cleaned dataset saved: {df.shape[0]:,} rows → {CLEANED_PATH}')

    log.info('\n[6/6] KPI COMPUTATION & TABLEAU EXPORT')
    compute_kpis_and_export(df)

    elapsed = (datetime.now() - start_time).seconds
    log.info('\n' + '=' * 60)
    log.info(f'PIPELINE COMPLETE in {elapsed}s')
    log.info(f'  Input rows: See extraction log')
    log.info(f'  Output rows: {df.shape[0]:,}')
    log.info(f'  Output columns: {df.shape[1]}')
    log.info(f'  Cleaned file: {CLEANED_PATH}')
    log.info(f'  Tableau exports: {TABLEAU_PATH}')
    log.info('=' * 60)


if __name__ == '__main__':
    run_pipeline()
