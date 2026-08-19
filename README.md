# 🎓 Cognevance – Student Performance Analysis

> **End-to-end Data Analytics project** analysing the drivers of student
> academic performance through statistical analysis, publication-quality
> visualisations, and an interactive Streamlit dashboard.

---

## 📁 Project Architecture

```
cognevance_studentPerformanceAnalysis/
│
├── data/                        # Raw & cleaned datasets
│   ├── student_data.csv             ← generated (500 records, ~1% nulls)
│   └── student_data_cleaned.csv     ← imputed & export-ready
│
├── notebooks/                   # Analysis & visualisation pipeline
│   └── student_analysis.py          ← EDA, Pearson test, 4× plots
│
├── src/                         # Source code
│   ├── generate_dataset.py          ← synthetic data generator
│   └── app.py                       ← Streamlit interactive dashboard
│
├── visualizations/              # Exported 300-DPI charts
│   ├── 01_score_distribution.png
│   ├── 02_attendance_vs_score.png
│   ├── 03_parental_education_impact.png
│   └── 04_grade_distribution_pie.png
│
├── reports/
│   └── project_report.md           ← full analytical report
│
├── requirements.txt
└── README.md                    ← you are here
```

---

## ⚙️ Installation

### Prerequisites

- **Python 3.10+**
- **pip** (or any Python package manager)

### Steps

```bash
# 1. Clone / navigate to the project directory
cd cognevance_studentPerformanceAnalysis

# 2. (Recommended) Create a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Workflow (Run in Order)

### Step 1 – Generate the Dataset

```bash
python src/generate_dataset.py
```

Creates `data/student_data.csv` with 500 synthetic student records and ~1%
injected null values.

### Step 2 – Run the Analysis Pipeline

```bash
python notebooks/student_analysis.py
```

- Cleans data (median imputation)
- Computes Pearson correlation (attendance ↔ score)
- Exports 4 high-resolution plots to `visualizations/`
- Saves `data/student_data_cleaned.csv`

### Step 3 – Launch the Interactive Dashboard

```bash
streamlit run src/app.py
```

Opens a browser-based dashboard featuring:
- 📊 **KPI Summary Cards** – Mean score, attendance, study hours, pass rate
- 📈 **Interactive Plotly Charts** – Histogram, scatter, bar, donut
- 🔮 **Grade Predictor** – Sliders to predict score in real-time
- 🔍 **Sidebar Filters** – Gender, parental education, test preparation

---

## 📊 Visual Previews

| Score Distribution | Attendance vs Score |
|:-:|:-:|
| ![](visualizations/01_score_distribution.png) | ![](visualizations/02_attendance_vs_score.png) |

| Parental Education Impact | Grade Distribution |
|:-:|:-:|
| ![](visualizations/03_parental_education_impact.png) | ![](visualizations/04_grade_distribution_pie.png) |

---

## 📋 Key Findings

| Metric | Value |
|--------|-------|
| Pearson r (Attendance ↔ Score) | ~0.50 (p < 0.001) |
| OLS Slope | ~0.35 per attendance % point |
| Top Parental Education Group | Master's Degree (~+10 pts) |
| Test Preparation Bonus | ~+5 points |
| Overall Pass Rate | ~96% |

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| Language | Python 3.10+ |
| Data Manipulation | pandas, NumPy |
| Statistics | SciPy |
| Static Plots | Matplotlib, Seaborn |
| Interactive Plots | Plotly |
| Dashboard | Streamlit |

---

## 📄 License

This project is provided for educational and demonstration purposes.

---

*Built with ❤️ by Cognevance Analytics*
