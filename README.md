# 🏥 Healthcare Readmission Analysis | Python, SQL & Power BI

## 📌 Project Overview
An end to end healthcare analytics project examining 101,763 hospital encounters (49 columns after cleaning) involving patients with diabetes from the UCI Diabetes 130 US Hospitals dataset (1999 to 2008). Built to move beyond raw records and surface charts, the workflow covers automated CSV ingestion into SQLite, data cleaning and feature engineering in Python, statistical hypothesis and correlation testing, and interactive reporting in Power BI.

## 🎯 Business Problem
Hospitals generate large volumes of patient encounter data, making it difficult to see patterns in hospital utilisation, medication counts, prior visits, and 30 day readmissions through raw tables alone. This project focuses on five practical questions:
- How do 30 day readmission rates vary across age groups and primary diagnoses?
- How are length of stay, medication counts, and prior inpatient visits distributed across encounters?
- How do diabetes medication status and regimen changes relate to observed 30 day readmissions?
- Which patient cohorts and diagnosis groups account for the largest share of encounters?
- How can key metrics and segment comparisons be surfaced in an interactive dashboard for clearer exploration?

## 🗂️ Dataset
- **Dataset:** Diabetes 130 US Hospitals for Years 1999 to 2008
- **Source:** UCI Machine Learning Repository
- **Scope & Caveats:** Covers 101,763 cleaned diabetic hospital encounters across demographics, diagnoses, stay duration, procedures, medications, prior visit history, and 30 day readmission status. Because the data spans 1999 to 2008, findings reflect historical hospital patterns rather than present day clinical practice, and all associations are observational rather than causal.

## 🛠️ Tools & Stack
- **Data Wrangling & Analysis:** Python, pandas, NumPy, SciPy, Jupyter Notebook
- **Database & Ingestion:** SQL, SQLite, SQLAlchemy
- **Visualisation & BI:** Power BI, Matplotlib, Seaborn

## 🔄 Project Workflow
1. **Data Ingestion & Database Storage:** Built a logged Python ingestion pipeline using pandas and SQLAlchemy to extract CSV files from the source archive and load them into a local SQLite database, tracking execution time and load status for reproducible downstream querying.
2. **Data Cleaning & Feature Engineering:** Standardised raw encounter fields prior to analysis:
  - Labelled missing or unrecorded lab test categories as Not Recorded.
  - Grouped granular diagnosis codes into broader clinical categories for clearer comparison.
  - Mapped age brackets to numerical midpoints to support quantitative analysis.
  - Created a binary 30 day readmission flag (1 for readmission within 30 days, 0 otherwise) to isolate early readmissions from broader or non readmission outcomes.
3. **Exploratory Data Analysis (EDA):** Examined demographic distributions (average age midpoint ~65.97 years; 53.2% female and 46.8% male; 74.8% Caucasian and 18% African American), primary diagnoses, length of stay (mean 4.40 days, median 4 days), procedures, medication counts (mean 16.02, median 15), insulin usage, and prior outpatient, emergency, and inpatient visits while accounting for zero heavy distributions.
4. **Readmission & Statistical Analysis:** Compared observed 30 day readmission rates across age brackets, primary diagnosis groups, diabetes medication status, medication changes, and prior inpatient history. Computed correlation coefficients, including a moderate positive correlation (r ≈ 0.47) between length of stay and medication count, and ran a chi square test on A1C result categories (chi square 35.81, p < 0.001).

## 💡 Key Findings
- **30 Day Readmission Rate:** Approximately 11.16% of encounters fell into the 30 day readmission category under the binary indicator (11.23% in the Power BI readmission split).
- **Hospital Stay & Medication Volume:** Encounters averaged 4.40 days in hospital (median 4 days) and 16.02 medications (median 15), with a moderate positive correlation (r ≈ 0.47) between stay length and medication count.
- **Prior Inpatient History:** Observed 30 day readmission rates rose from 8.4% (0 prior inpatient visits) to 12.9% (1 visit), 18.3% (2 to 3 visits), and 30.7% (4 or more visits), while 66.5% of encounters had zero prior inpatient visits.
- **Definition Note:** Metric values and percentages can vary slightly between notebook outputs and dashboard views depending on active filters, cohort grouping, and denominator definitions.

## 📊 Power BI Dashboard
Developed an interactive Power BI report designed for drill down and guided navigation:
- **KPI Summary Cards:** Encounter volume, average length of stay, average medication count, and 30 day readmission rate.
- **Distribution & Segment Visuals:** Breakdown of readmission categories, insulin usage patterns, and comparisons across age groups, diagnoses, stay durations, and medication counts.
- **Interactive Controls:** Filter slicers paired with bookmarks to switch cleanly between predefined views.

## ✅ Operational Suggestions
- **Prioritise Discharge Follow Up for Repeat Inpatient Visitors:** Care teams can flag patients with multiple prior inpatient admissions (especially 2 or more) for early post discharge check ins, care coordination, and timely outpatient appointments.
- **Strengthen Medication Reconciliation & Discharge Guidance:** Teams can pair pharmacy reviews with clear, plain language instructions whenever medications are adjusted or patients manage complex regimens.
- **Coordinate Across Common Diagnosis Groups:** Administrators can align care pathways across circulatory, respiratory, and diabetes care lines so patients with overlapping conditions receive cohesive follow up.
- **Standardise Clinical Documentation Before Discharge:** Teams can enforce consistent recording of key lab results (such as A1C) and discharge details so downstream care providers have complete records.
- **Align Capacity & Staffing with Workload Intensity:** Operations and pharmacy leads can use stay duration, medication counts, and encounter volume breakdowns to balance staffing and discharge readiness.

## 📁 Project Structure

```text
Healthcare-Readmission-Analysis/
├── data/
│   ├── cleaned/
│   │   └── diabetic_data_cleaned.csv
│   └── raw/
│       ├── IDS_mapping.csv
│       └── diabetic_data.csv
├── notebooks/
│   ├── healthcare_data_analysis.ipynb
│   └── healthcare_data_cleaning.ipynb
├── powerbi/
│   ├── Healthcare Data & Patient Readmission Dashboard.pbix
│   └── Healthcare Data & Patient Readmission Dashboard.png
├── report/
│   └── Healthcare Data Analysis & Patient Readmission Insights Report.pdf
├── scripts/
│   └── healthcare_ingestion_script.py
├── visualizations/
│   ├── categorical_distributions.png
│   ├── categorical_vs_readmission_rate.png
│   ├── correlation_matrix.png
│   ├── numeric_vs_readmission.png
│   ├── numerical_distributions.png
│   └── top_10_primary_diagnoses.png
└── README.md
