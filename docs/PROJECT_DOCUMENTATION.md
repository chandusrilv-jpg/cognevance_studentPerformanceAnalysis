# 📘 Project Documentation — Student Performance Analysis

> **Project:** Cognevance Student Performance Analysis  
> **Author:** Marripally Chandu — Data Analytics Intern, Cognevance  
> **Date:** August 2026  
> **Repository:** [github.com/chandusrilv-jpg/cognevance_studentPerformanceAnalysis](https://github.com/chandusrilv-jpg/cognevance_studentPerformanceAnalysis)

---

## 1. Project Overview

### 1.1 What is this Project?

The **Cognevance Student Performance Analysis** is an end-to-end data analytics project that investigates the factors driving student academic performance. The project generates a realistic synthetic dataset of 500 student records, performs exploratory data analysis (EDA), applies statistical testing, produces publication-quality visualisations, and delivers an interactive web-based dashboard — all built entirely in Python.

This project was developed as part of the **Cognevance internship program** to demonstrate competence in the complete data analytics lifecycle: from raw data generation through cleaning, analysis, visualisation, and interactive reporting.

### 1.2 Problem Statement

> *"What factors most significantly influence a student's final exam score, and how can educational institutions use data to intervene early for at-risk students?"*

The project seeks to answer this by quantifying the relationships between:
- **Attendance percentage** and final scores
- **Study hours per week** and academic outcomes
- **Parental education level** and student performance
- **Test preparation completion** and score improvement

### 1.3 Key Outcomes

| Outcome | Detail |
|---------|--------|
| **Pearson Correlation** | r ≈ 0.50 between attendance and final score (p < 0.001) — statistically significant |
| **OLS Regression Slope** | ~0.35 points per 1% increase in attendance |
| **Parental Education Effect** | Master's degree parents → ~+10 points vs "some high school" |
| **Test Preparation Bonus** | Students who completed prep scored ~+5 points higher |
| **Overall Pass Rate** | ~96% of students scored ≥ 40 (passing threshold) |

---

## 2. Project Architecture

```
cognevance_studentPerformanceAnalysis/
│
├── data/                            # Datasets
│   ├── student_data.csv                 Raw synthetic data (500 records, ~1% nulls)
│   └── student_data_cleaned.csv         Cleaned & imputed dataset
│
├── notebooks/                       # Analysis pipeline
│   └── student_analysis.py              EDA, Pearson test, 4 chart exports
│
├── src/                             # Application source code
│   ├── generate_dataset.py              Synthetic data generator
│   └── app.py                           Streamlit interactive dashboard
│
├── visualizations/                  # Exported 300-DPI charts
│   ├── 01_score_distribution.png        Histogram + KDE with mean line
│   ├── 02_attendance_vs_score.png       Scatter + OLS regression
│   ├── 03_parental_education_impact.png Grouped bar chart
│   └── 04_grade_distribution_pie.png    Pie chart with grade categories
│
├── reports/
│   └── project_report.md               Full analytical report with recommendations
│
├── .gitignore                       # Git ignore rules
├── requirements.txt                 # Python dependencies
└── README.md                        # Project overview & setup guide
```

---

## 3. Tools & Technologies Used

### 3.1 Programming Language

| Tool | Version | Purpose |
|------|---------|---------|
| **Python** | 3.10+ | Core programming language for the entire project |

Python was chosen for its rich ecosystem of data science libraries, readability, and widespread adoption in analytics and machine learning workflows.

---

### 3.2 Data Manipulation & Numerical Computing

| Library | Version | Purpose |
|---------|---------|---------|
| **pandas** | ≥ 2.0.0 | DataFrame operations — loading CSVs, filtering, grouping, aggregation, null handling, and data export |
| **NumPy** | ≥ 1.24.0 | Numerical array operations — random number generation, clipping, vectorised arithmetic for score computation |

#### How they were used:
- **pandas** loads the raw CSV, detects null values, applies median imputation via `fillna()`, groups data by parental education using `groupby()`, and exports the cleaned dataset.
- **NumPy** powers the synthetic data generator — using `np.random.default_rng()` for reproducible random sampling, `np.clip()` for bounding values, and vectorised operations for computing correlated final scores.

---

### 3.3 Statistical Analysis

| Library | Version | Purpose |
|---------|---------|---------|
| **SciPy** | ≥ 1.10.0 | `scipy.stats.pearsonr()` for Pearson correlation coefficient and p-value; `scipy.stats.linregress()` for OLS regression parameters |

#### How it was used:
- **Pearson Correlation Test** — Quantifies the linear relationship between attendance percentage and final score. Returns both the correlation coefficient (r ≈ 0.50) and p-value (< 0.001), confirming statistical significance.
- **Linear Regression** — `linregress()` computes the OLS slope (~0.35) and intercept, which are plotted as the regression line on the scatter chart.

---

### 3.4 Machine Learning

| Library | Version | Purpose |
|---------|---------|---------|
| **scikit-learn** | ≥ 1.3.0 | `LinearRegression` model for the real-time Grade Predictor in the Streamlit dashboard |

#### How it was used:
- A `LinearRegression` model is fitted on two features — `attendance_percentage` and `study_hours_per_week` — to predict `final_score`.
- The trained model powers the interactive **Grade Predictor** widget: users adjust sliders and instantly see the predicted score and grade category.

---

### 3.5 Static Visualisation

| Library | Version | Purpose |
|---------|---------|---------|
| **Matplotlib** | ≥ 3.7.0 | Low-level plotting engine — figure creation, axis styling, saving high-resolution PNGs |
| **Seaborn** | ≥ 0.12.0 | Statistical plotting built on Matplotlib — `histplot()` with KDE, colour palettes, and enhanced aesthetics |

#### How they were used:
Four publication-quality charts were generated at **300 DPI**:

| Chart | Type | Library Functions Used |
|-------|------|----------------------|
| Score Distribution | Histogram + KDE + mean line | `sns.histplot()`, `ax.axvline()` |
| Attendance vs Score | Scatter + OLS regression | `ax.scatter()`, `ax.plot()` with `linregress()` |
| Parental Education Impact | Grouped bar chart | `ax.bar()` with value annotations via `ax.text()` |
| Grade Distribution | Pie chart | `ax.pie()` with percentage labels |

All charts use a consistent custom colour palette and styling function for a unified visual identity.

---

### 3.6 Interactive Visualisation

| Library | Version | Purpose |
|---------|---------|---------|
| **Plotly** | ≥ 5.18.0 | Interactive browser-based charts — zoom, hover tooltips, pan, and download |

#### How it was used:
- `px.histogram()` — Interactive score distribution with a marginal box plot
- `px.scatter()` — Attendance vs score with OLS trendline, coloured by test preparation status
- `px.bar()` — Average score by parental education with a Viridis colour scale
- `px.pie()` — Donut chart for grade distribution with percentage labels

All Plotly charts use the `plotly_white` template for a clean, professional appearance.

---

### 3.7 Web Dashboard Framework

| Library | Version | Purpose |
|---------|---------|---------|
| **Streamlit** | ≥ 1.30.0 | Rapid web application framework for building the interactive data dashboard |

#### How it was used:
The Streamlit dashboard (`src/app.py`) provides:

| Feature | Streamlit Components Used |
|---------|--------------------------|
| **Page configuration** | `st.set_page_config()` — wide layout, custom title & icon |
| **KPI summary cards** | `st.markdown()` with custom HTML/CSS gradient cards |
| **Sidebar filters** | `st.multiselect()` — filter by gender, parental education, test preparation |
| **Interactive charts** | `st.plotly_chart()` — 4 Plotly figures in a 2×2 grid layout |
| **Grade Predictor** | `st.slider()` + `st.markdown()` — real-time prediction display |
| **Data table** | `st.dataframe()` inside `st.expander()` with `st.download_button()` |
| **Data caching** | `@st.cache_data` decorator for efficient data loading |
| **Custom CSS** | Injected via `st.markdown(unsafe_allow_html=True)` for gradient KPI cards |

---

### 3.8 Version Control & Collaboration

| Tool | Purpose |
|------|---------|
| **Git** | Local version control — tracking changes, branching, commit history |
| **GitHub** | Remote hosting — code sharing, collaboration, and portfolio visibility |

---

### 3.9 Development Environment

| Tool | Purpose |
|------|---------|
| **Virtual Environment** (`venv`) | Isolated Python environment to avoid dependency conflicts |
| **pip** | Package installer for Python dependencies |

---

## 4. Data Pipeline — Step by Step

```mermaid
flowchart LR
    A["🔧 generate_dataset.py"] --> B["📄 student_data.csv\n500 records, ~1% nulls"]
    B --> C["🔬 student_analysis.py"]
    C --> D["📄 student_data_cleaned.csv"]
    C --> E["📊 4× Visualisation PNGs\n300 DPI"]
    C --> F["📈 Pearson r, OLS Slope"]
    D --> G["🖥️ app.py\nStreamlit Dashboard"]
    F --> H["📝 project_report.md"]
```

### Stage 1: Data Generation (`src/generate_dataset.py`)
- Generates 500 synthetic student records with a fixed random seed (`SEED=42`) for reproducibility
- Features: `student_id`, `gender`, `parental_education`, `test_preparation`, `attendance_percentage`, `study_hours_per_week`, `final_score`
- Final score is mathematically correlated: `score = 20 + 0.35×attendance + 1.2×study_hours + education_bonus + prep_bonus + noise`
- Injects ~1% null values across numeric columns for data-cleaning demonstration
- **Output:** `data/student_data.csv`

### Stage 2: Analysis & Visualisation (`notebooks/student_analysis.py`)
- **Cleaning:** Detects nulls, applies column-median imputation
- **Statistics:** Pearson correlation test (attendance ↔ score), OLS regression
- **Visualisation:** Generates 4 high-resolution charts (300 DPI) with consistent styling
- **Output:** `data/student_data_cleaned.csv` + `visualizations/*.png`

### Stage 3: Interactive Dashboard (`src/app.py`)
- Loads the cleaned dataset with Streamlit caching
- Displays 4 gradient KPI cards (avg score, attendance, study hours, pass rate)
- Renders 4 interactive Plotly charts in a 2×2 grid
- Provides sidebar multi-select filters for dynamic data slicing
- Includes a real-time Grade Predictor powered by scikit-learn's LinearRegression
- Offers a data table with CSV download capability

---

## 5. Dataset Schema

| Column | Data Type | Range / Values | Description |
|--------|-----------|----------------|-------------|
| `student_id` | String | STU0001 – STU0500 | Unique student identifier |
| `gender` | Categorical | male, female | Student gender |
| `parental_education` | Categorical | 6 levels (some high school → master's degree) | Highest parental education level |
| `test_preparation` | Categorical | none, completed | Whether the student completed test prep |
| `attendance_percentage` | Float | 30.0 – 100.0 | Class attendance rate |
| `study_hours_per_week` | Float | 1.0 – 35.0 | Weekly self-study hours |
| `final_score` | Float | 0.0 – 100.0 | Final examination score |

---

## 6. Statistical Methodology

### 6.1 Data Cleaning
- **Method:** Column-median imputation
- **Rationale:** Median is robust to outliers (unlike mean) and preserves the central tendency of the distribution. Suitable for the ~1% missing data rate in this dataset.

### 6.2 Pearson Correlation
- **Null Hypothesis (H₀):** There is no linear relationship between attendance and final score (ρ = 0)
- **Alternative Hypothesis (H₁):** There is a linear relationship (ρ ≠ 0)
- **Result:** r ≈ 0.50, p < 0.001 → **Reject H₀** at α = 0.01 significance level
- **Interpretation:** Moderate-to-strong positive linear correlation — higher attendance is associated with higher scores

### 6.3 OLS Regression
- **Model:** final_score = β₀ + β₁ × attendance_percentage
- **Result:** β₁ ≈ 0.35 — for every 1% increase in attendance, the final score increases by ~0.35 points
- **Practical implication:** A student improving attendance from 65% to 85% (+20%) can expect ~7 additional points

---

## 7. Actionable Recommendations

| # | Recommendation | Target | Expected Impact |
|---|---------------|--------|-----------------|
| 1 | **Attendance Early-Warning System** — automated SMS/email alerts when attendance drops below 70% | Students with < 70% attendance | 5–8% score improvement for at-risk cohort |
| 2 | **Expand Test Preparation Programs** — free mandatory test-prep workshops | Students without test prep completion | 2–3% uplift in overall pass rate |
| 3 | **Parental Engagement Initiatives** — workshops, resource kits, mentorship | Families with lower education backgrounds | 3–5 point score uplift over two semesters |

---

## 8. How to Run the Project

```bash
# Clone the repository
git clone https://github.com/chandusrilv-jpg/cognevance_studentPerformanceAnalysis.git
cd cognevance_studentPerformanceAnalysis

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Step 1: Generate dataset
python src/generate_dataset.py

# Step 2: Run analysis pipeline
python notebooks/student_analysis.py

# Step 3: Launch interactive dashboard
streamlit run src/app.py
```

---

## 9. Future Enhancements

- **Real-world data integration** — Replace synthetic data with actual institutional student records
- **Advanced ML models** — Implement Random Forest, Gradient Boosting for grade prediction
- **Feature engineering** — Add socioeconomic indicators, extracurricular activities
- **Deployment** — Host the Streamlit dashboard on Streamlit Cloud or a cloud VM
- **Automated reporting** — Generate PDF reports from the dashboard with one click

---

*Documentation prepared by Marripally Chandu — Cognevance Analytics Internship, August 2026*
