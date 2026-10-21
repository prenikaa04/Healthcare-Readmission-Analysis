# Healthcare Data Analysis | Python, SQL & Power BI

## Project Overview

For this project, I analysed hospital encounter data for patients with diabetes to understand patterns in hospital utilisation, medication usage, diagnoses, and readmissions.

I wanted to go beyond simply creating charts and explore what the data could tell us about patient encounters. I used Python for data cleaning and exploratory analysis, SQLite for data storage, statistical techniques to investigate relationships, and Power BI to bring the findings together in an interactive dashboard.

The project covers the complete analytics workflow, from raw data ingestion to the final dashboard and report.

## Business Problem

Hospitals deal with large amounts of patient data, but raw data alone does not make it easy to identify patterns in healthcare utilisation or understand how readmission rates vary across different groups.

For this project, I focused on exploring historical hospital data to answer a few practical questions:

- How does readmission within 30 days vary across age groups and primary diagnoses?
- What patterns can be observed in hospital stays, medication counts, and previous inpatient visits?
- How do diabetes medication status and medication changes relate to observed readmission rates?
- Which patient groups and diagnosis categories account for the largest share of hospital encounters?
- How can these findings be presented in a dashboard that makes the data easier to explore?

The goal was to turn a large dataset into useful, understandable insights that could help healthcare stakeholders investigate patient and hospital utilisation patterns further.

## Dataset

**Dataset:** Diabetes 130-US Hospitals for Years 1999–2008

**Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/34/diabetes+130+us+hospitals+for+years+1999+2008)

The dataset contains approximately 100,000 hospital encounters involving patients with diabetes. It includes demographic information, diagnoses, length of hospital stay, procedures, medications, previous healthcare visits, and readmission status.

I used this dataset to explore both patient characteristics and patterns in healthcare utilisation.

Since the data covers 1999–2008, the findings should be understood in the context of that period rather than assumed to represent current hospital practices.

## Tools I Used

- **Python:** Data cleaning, transformation, and exploratory analysis
- **pandas and NumPy:** Data manipulation and numerical calculations
- **Matplotlib and Seaborn:** Charts and visualisations
- **SQL and SQLite:** Data storage and database querying
- **SQLAlchemy:** Connecting Python to the SQLite database
- **SciPy:** Statistical hypothesis testing
- **Jupyter Notebook:** Developing and documenting the analysis
- **Power BI:** Interactive dashboard development

## Project Workflow

### 1. Data Ingestion and Storage

I created a Python ingestion script to read CSV files from the original ZIP archive and load them into a SQLite database.

I used pandas to read the files and SQLAlchemy to handle the database connection. I also included logging to track the ingestion process and record execution time.

This gave me a structured way to store the data before moving on to cleaning and analysis.

### 2. Data Cleaning and Preparation

Before analysing the data, I worked on preparing it for consistent use across the project.

Some of the main steps included:

- Handling unrecorded laboratory result categories by labelling them as `Not Recorded`.
- Grouping diagnosis codes into broader categories to make the results easier to interpret.
- Converting age ranges into approximate numerical midpoints for numerical analysis.
- Preparing the relevant numerical and categorical columns for visualisation.
- Creating a binary indicator for readmission within 30 days.

For the binary indicator, encounters with a readmission status of `<30` were assigned `1`, while the remaining encounters were assigned `0`. This distinction was important because the analysis specifically focuses on readmission within 30 days, not all readmissions.

### 3. Exploratory Data Analysis

Once the data was prepared, I explored the main characteristics of the encounters and how healthcare services were used.

I analysed:

- Gender, race, and age distributions.
- Primary diagnosis categories.
- Length of hospital stay.
- Laboratory procedures, other procedures, and medication counts.
- Insulin usage patterns.
- Previous inpatient, outpatient, and emergency visits.
- Number of recorded diagnoses.

I used bar charts, histograms, boxplots, and correlation visualisations to understand the distributions, compare groups, and identify patterns that deserved further investigation.

I also paid attention to variables with many zero values, particularly previous emergency and inpatient visits, because their distributions are not well described by the mean alone.

### 4. Readmission Analysis

I then explored how the observed 30-day readmission rate varied across selected groups.

This included comparisons by age group, primary diagnosis category, diabetes medication status, medication changes, and previous inpatient visits.

One pattern of interest was the relationship between previous inpatient visits and subsequent readmission within 30 days. The analysis suggested that encounters involving more previous inpatient visits had higher observed readmission rates.

This is a useful area for further investigation, although it does not establish that previous visits cause readmission.

### 5. Correlation and Statistical Testing

To explore relationships between numerical variables, I calculated correlations between selected healthcare utilisation measures.

For example, the correlation between length of hospital stay and medication count was approximately **0.47**, indicating a moderate positive relationship in the analysed data.

I also used a chi-square test to examine the association between HbA1c result categories and the binary 30-day readmission indicator.

These techniques helped me go beyond visual comparisons and investigate whether selected variables showed evidence of statistical association. However, correlation and statistical significance do not establish causation.

## Key Findings

The analysis highlighted several patterns worth exploring further:

- **Hospital stays:** The average length of stay was approximately 4.4 days.
- **Medication usage:** Encounters involved approximately 16 medications on average.
- **Readmission:** Approximately 11.2% of encounters were classified as readmitted within 30 days under the project's binary definition.
- **Previous inpatient visits:** Higher previous inpatient visit counts were associated with higher observed 30-day readmission rates.
- **Hospital stay and medication count:** These variables showed a moderate positive correlation.
- **Healthcare utilisation:** Previous emergency and inpatient visit counts were concentrated at zero for many encounters.

These findings helped me understand how patient encounters differed across the dataset and which relationships were worth examining more closely.

The percentages may differ slightly between analyses and dashboard visuals because of filters, grouping, and denominator definitions.

## Power BI Dashboard

After completing the Python analysis, I built an interactive Power BI dashboard to make the main metrics and patterns easier to explore.

The dashboard includes:

- **KPI cards** for encounter counts, average hospital stay, average medication count, and 30-day readmission.
- **A readmission breakdown** showing the distribution of readmission categories.
- **Insulin usage analysis** comparing the recorded insulin usage categories.
- **Comparative visualisations** exploring medication counts, hospital stays, age groups, and readmission categories.
- **Three interactive slicers** to filter the dashboard and explore different subsets of the data.
- **Bookmarks** configured to switch between predefined dashboard views and support navigation.

## Overall Business Recommendation

Based on the patterns observed, I would prioritise three areas for further work:

- **Monitor readmission rates:** Track 30-day readmission by diagnosis, age group, and previous inpatient utilisation, using consistent definitions and denominators.

- **Review repeat hospital utilisation:** Examine encounters involving repeated inpatient visits to understand patient needs and identify opportunities for appropriate follow-up support.

- **Improve resource visibility:** Compare hospital stay duration and medication usage across relevant groups, then review substantial differences with the appropriate clinical and operational teams.

