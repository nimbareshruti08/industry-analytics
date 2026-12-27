# Industry Analytics: Annual Survey of Industries (ASI) 2023–24

## Project Overview

Industry Analytics is an end-to-end exploratory data analysis and business intelligence project examining India's manufacturing sector using data from the Annual Survey of Industries (ASI) 2023–24.

The project investigates industrial performance across industry groups, states, rural and urban areas, and organisation types using Python, statistical analysis, data visualization, and an interactive 3-page Power BI dashboard.

## Objectives

- Analyze the structure and performance of India's manufacturing sector.
- Calculate key manufacturing performance indicators.
- Compare industrial performance across states and industry groups.
- Examine rural and urban manufacturing differences.
- Analyze manufacturing performance by organisation type.
- Identify relationships between capital investment, employment, and industrial output.
- Apply statistical analysis and regression techniques to explore manufacturing trends.
- Present macro, industry-level, and state-level insights through an interactive Power BI dashboard.

## Dataset Source

- **Dataset:** Annual Survey of Industries (ASI) 2023–24
- **Publisher:** Ministry of Statistics and Programme Implementation (MoSPI), Government of India.
- **Reference Period:** April 2023 – March 2024.
- **Official Dataset:** [Annual Survey of Industries 2023–24](https://microdata.gov.in/nada/index.php/catalog/256)

The project uses seven Excel tables covering industrial characteristics, industry groups, state-wise characteristics, rural-urban distribution, and organisation types.

### Dataset Organisation

- `data/asi_2023_24/` — Original Excel files.
- `data/processed/` — Cleaned and analysis-ready CSV files.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Microsoft Power BI
- Excel / CSV

## Project Structure

```text
industry-analytics/
│
├── dashboard/
│   ├── images/
│   │   ├── 01_overview.png
│   │   ├── 02_industry_productivity.png
│   │   └── 03_state_efficiency.png
│   ├── dashboard.pdf
│   └── industry_analytics_asi_2023_24.pbix
│
├── data/
│   ├── asi_2023_24/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_inspection.py
│   ├── 02_raw_table_preview.py
│   ├── 03_data_cleaning.py
│   ├── 04_preview_cleaned_data.py
│   ├── 05_manufacturing_kpis.py
│   ├── 06_industry_rankings.py
│   ├── 07_statistical_analysis.py
│   ├── 08_outlier_analysis.py
│   ├── 09_data_visualization.py
│   └── ... additional analysis scripts
│
├── reports/
├── visualizations/
├── requirements.txt
└── README.md
```

## Analysis Performed

### 1. Data Cleaning and Preparation

- Inspected original Excel datasets.
- Cleaned and standardized column names.
- Removed irrelevant rows and aggregate records where appropriate.
- Prepared analysis-ready datasets.

### 2. Exploratory Data Analysis

- Examined manufacturing industry groups.
- Analyzed state-wise manufacturing characteristics.
- Compared rural and urban manufacturing.
- Evaluated organisation-type performance.

### 3. Manufacturing KPIs

The project calculates:

- Labour Productivity
- Output per Factory
- Value Added Ratio
- Input to Output Ratio
- Capital Intensity
- Average Workers per Factory

### 4. Statistical Analysis

- Descriptive statistics
- Correlation analysis
- Outlier detection
- Influence analysis using Cook's distance

### 5. Regression Analysis

- Simple linear regression
- Multiple linear regression
- Model evaluation
- Cross-validation
- Multicollinearity assessment using VIF

## Power BI Dashboard

An interactive 3-page Power BI dashboard was built on the cleaned MoSPI ASI 2023–24 datasets using a consistent corporate Navy (`#12239E`) and Bright Blue (`#118DFF`) theme with a built-in page navigator.

### Dashboard Pages

1. **Overview (Executive Overview)**
   - Macro KPIs: Total Factories, Total Workers, Total Output, and Net Value Added
   - State-level map, Output vs. Net Value Added comparison, Rural vs. Urban distribution, and Organisation Type breakdown

   ![Executive Overview](dashboard/images/01_overview.png)

2. **Industry & Productivity Analysis**
   - KPIs: Avg Labour Productivity (`27.93`), Avg Value Added Ratio (`18.89%`), Avg Capital Intensity (`112.67`), and Avg Output per Factory (`18.72K`)
   - Top 10 Industries by Total Output, Capital Intensity vs. Labour Productivity scatter analysis, and Top 10 Industries by Labour Productivity

   ![Industry & Productivity](dashboard/images/02_industry_productivity.png)

3. **State-Level Efficiency & Rankings**
   - KPIs: Total States/UTs (`36`), Avg Input-to-Output Ratio (`80.89%`), Avg Fixed Capital (`12.84M`), and Max Net Value Added (`34M`)
   - Top 10 States by Input-to-Output Ratio (%), Top 10 States by Value Added Ratio (%), and a State Manufacturing Performance Summary table

   ![State Efficiency](dashboard/images/03_state_efficiency.png)

### Dashboard Files

- [Power BI File (`.pbix`)](dashboard/industry_analytics_asi_2023_24.pbix)
- [Exported Dashboard Report (`.pdf`)](dashboard/dashboard.pdf)

## Key Findings

- Manufacturing output and employment show strong positive associations in the state-level dataset.
- Invested capital has a strong positive relationship with total manufacturing output.
- Manufacturing productivity and output per factory vary considerably across states and organisation types.
- Regression analysis indicates a strong in-sample relationship between manufacturing output and the selected predictors.
- Multicollinearity and residual diagnostic issues highlight limitations in interpreting the regression models.

## Visualizations and Reports

The project includes charts and analytical reports covering:

- Industry-level performance
- State-wise manufacturing comparisons
- Rural versus urban manufacturing
- Organisation-type comparisons
- Correlation and regression analysis

See the `visualizations/`, `reports/`, and `dashboard/` directories.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd industry-analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Run the scripts from the project root directory.

Start with data inspection and preparation:

```bash
python notebooks/01_data_inspection.py
python notebooks/02_raw_table_preview.py
python notebooks/03_data_cleaning.py
python notebooks/04_preview_cleaned_data.py
```

Then execute the relevant analysis scripts according to their input dependencies.

**Note:** Some analysis scripts depend on CSV files generated by earlier scripts. Run the data preparation stage before running those analyses.

## Limitations

- The analysis is based on a single reference period, 2023–24.
- The dataset contains aggregate industry and state-level observations.
- Correlation does not establish causation.
- Regression results are subject to multicollinearity and diagnostic limitations.
- The relatively small number of state-level observations limits predictive generalization.

## Future Improvements

- Add multi-year manufacturing trend analysis.
- Improve regression models and diagnostic procedures.
- Explore additional economic and industrial indicators.

## Author

**Shruti Nimbare**

Data Analytics | Python | Power BI | Exploratory Data Analysis
