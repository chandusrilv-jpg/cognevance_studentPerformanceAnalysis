"""
Student Performance Interactive Dashboard
==========================================
A Streamlit application featuring:
  • KPI summary cards (mean score, attendance, study hours, pass rate)
  • Interactive Plotly charts (distribution, scatter, bar, pie)
  • Real-time "Student Grade Predictor" with interactive sliders

Launch:  streamlit run src/app.py
"""

import os
import sys

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from scipy import stats

# ── Paths ────────────────────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_CLEAN = os.path.join(ROOT, "data", "student_data_cleaned.csv")

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Cognevance · Student Performance Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ══════════════════════════════════════════════════════════════════════════════
# LOAD DATA
# ══════════════════════════════════════════════════════════════════════════════
@st.cache_data
def load_data() -> pd.DataFrame:
    if not os.path.exists(DATA_CLEAN):
        st.error(f"Cleaned data not found at `{DATA_CLEAN}`. "
                 "Run the analysis pipeline first.")
        st.stop()
    df = pd.read_csv(DATA_CLEAN)
    # Grade categories
    bins = [0, 40, 60, 80, 100]
    labels = ["Fail", "Pass", "Good", "Excellent"]
    df["grade"] = pd.cut(df["final_score"], bins=bins, labels=labels,
                         include_lowest=True)
    return df


df = load_data()


# ══════════════════════════════════════════════════════════════════════════════
# CUSTOM CSS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
    .kpi-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 24px 20px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(102,126,234,0.4);
    }
    .kpi-card h2 { margin: 0; font-size: 2rem; }
    .kpi-card p  { margin: 4px 0 0; font-size: 0.9rem; opacity: 0.85; }
    .section-header {
        border-left: 4px solid #764ba2;
        padding-left: 12px;
        margin: 32px 0 16px;
    }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR FILTERS
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/graduation-cap.png", width=64)
    st.title("🎓 Cognevance")
    st.caption("Student Performance Analytics")
    st.markdown("---")

    gender_filter = st.multiselect(
        "Gender", options=df["gender"].unique(), default=df["gender"].unique()
    )
    edu_filter = st.multiselect(
        "Parental Education",
        options=sorted(df["parental_education"].unique()),
        default=sorted(df["parental_education"].unique()),
    )
    prep_filter = st.multiselect(
        "Test Preparation",
        options=df["test_preparation"].unique(),
        default=df["test_preparation"].unique(),
    )

# Apply filters
mask = (
    df["gender"].isin(gender_filter)
    & df["parental_education"].isin(edu_filter)
    & df["test_preparation"].isin(prep_filter)
)
filtered = df[mask]


# ══════════════════════════════════════════════════════════════════════════════
# KPI CARDS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("<h1 style='text-align:center'>📊 Student Performance Dashboard</h1>",
            unsafe_allow_html=True)
st.markdown("")

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""<div class="kpi-card">
        <h2>{filtered['final_score'].mean():.1f}</h2>
        <p>Average Score</p></div>""", unsafe_allow_html=True)
with k2:
    st.markdown(f"""<div class="kpi-card" style="background:linear-gradient(135deg,#f093fb,#f5576c)">
        <h2>{filtered['attendance_percentage'].mean():.1f}%</h2>
        <p>Avg Attendance</p></div>""", unsafe_allow_html=True)
with k3:
    st.markdown(f"""<div class="kpi-card" style="background:linear-gradient(135deg,#4facfe,#00f2fe)">
        <h2>{filtered['study_hours_per_week'].mean():.1f} h</h2>
        <p>Avg Study Hours / Week</p></div>""", unsafe_allow_html=True)
with k4:
    pass_rate = (filtered["final_score"] >= 40).mean() * 100
    st.markdown(f"""<div class="kpi-card" style="background:linear-gradient(135deg,#43e97b,#38f9d7)">
        <h2>{pass_rate:.1f}%</h2>
        <p>Pass Rate (≥40)</p></div>""", unsafe_allow_html=True)

st.markdown("")


# ══════════════════════════════════════════════════════════════════════════════
# INTERACTIVE CHARTS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header"><h3>📈 Exploratory Charts</h3></div>',
            unsafe_allow_html=True)

c1, c2 = st.columns(2)

with c1:
    fig1 = px.histogram(
        filtered, x="final_score", nbins=30, color_discrete_sequence=["#4361EE"],
        title="Final Score Distribution", marginal="box",
        labels={"final_score": "Final Score"},
    )
    fig1.update_layout(template="plotly_white", showlegend=False)
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    fig2 = px.scatter(
        filtered, x="attendance_percentage", y="final_score",
        color="test_preparation", trendline="ols",
        color_discrete_sequence=["#4361EE", "#F72585"],
        title="Attendance vs Final Score",
        labels={"attendance_percentage": "Attendance (%)",
                "final_score": "Final Score",
                "test_preparation": "Test Prep"},
    )
    fig2.update_layout(template="plotly_white")
    st.plotly_chart(fig2, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    edu_order = [
        "some high school", "high school", "some college",
        "associate's degree", "bachelor's degree", "master's degree",
    ]
    edu_means = (
        filtered.groupby("parental_education")["final_score"]
        .mean()
        .reindex(edu_order)
        .reset_index()
    )
    fig3 = px.bar(
        edu_means, x="parental_education", y="final_score",
        color="final_score", color_continuous_scale="Viridis",
        title="Avg Score by Parental Education",
        labels={"parental_education": "Education Level",
                "final_score": "Avg Score"},
    )
    fig3.update_layout(template="plotly_white", coloraxis_showscale=False)
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    grade_counts = filtered["grade"].value_counts()
    fig4 = px.pie(
        names=grade_counts.index, values=grade_counts.values,
        title="Grade Distribution",
        color_discrete_sequence=["#EF476F", "#FFD166", "#06D6A0", "#118AB2"],
        hole=0.4,
    )
    fig4.update_traces(textinfo="percent+label")
    fig4.update_layout(template="plotly_white")
    st.plotly_chart(fig4, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# GRADE PREDICTOR
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header"><h3>🔮 Student Grade Predictor</h3></div>',
            unsafe_allow_html=True)

st.info("Adjust the sliders below to predict a student's final score based on "
        "the linear model fitted on the dataset.")

# Fit a quick multivariate model
from sklearn.linear_model import LinearRegression  # noqa: E402

feature_cols = ["attendance_percentage", "study_hours_per_week"]
X = df[feature_cols].values
y = df["final_score"].values
model = LinearRegression().fit(X, y)

p1, p2, p3 = st.columns([1, 1, 1])

with p1:
    att_input = st.slider("Attendance (%)", 30, 100, 75)
with p2:
    study_input = st.slider("Study Hours / Week", 1, 35, 12)
with p3:
    pred = model.predict(np.array([[att_input, study_input]]))[0]
    pred = np.clip(pred, 0, 100)

    if pred >= 80:
        grade_label, color = "Excellent 🌟", "#118AB2"
    elif pred >= 60:
        grade_label, color = "Good 👍", "#06D6A0"
    elif pred >= 40:
        grade_label, color = "Pass ✅", "#FFD166"
    else:
        grade_label, color = "Fail ❌", "#EF476F"

    st.markdown(f"""
    <div style="background:{color}; border-radius:16px; padding:24px;
                color:white; text-align:center; margin-top:8px;">
        <h2 style="margin:0">{pred:.1f}</h2>
        <p style="margin:4px 0 0; font-size:1.1rem">{grade_label}</p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# RAW DATA TABLE
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header"><h3>📋 Raw Data Table</h3></div>',
            unsafe_allow_html=True)

with st.expander("View / Download Filtered Data"):
    st.dataframe(filtered, use_container_width=True, height=400)
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Download CSV", csv, "filtered_student_data.csv",
                       "text/csv")

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("Cognevance · Student Performance Analytics Dashboard · Built with Streamlit & Plotly")
