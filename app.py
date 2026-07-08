import streamlit as st
from utils.data_loader import load_data
from utils.metrics import dashboard_summary

# -------------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------------

st.set_page_config(
    page_title="College Value Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

data = load_data()

students = data["students"]
recruiters = data["recruiters"]
applications = data["applications"]
interviews = data["interviews"]
offers = data["offers"]
activity = data["activity"]

summary = dashboard_summary(
    students,
    recruiters,
    applications,
    interviews,
    offers,
    activity
)

# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

with st.sidebar:

    st.title("🎓 College Value Dashboard")

    st.markdown("---")

    st.success("PlaceMux • Task 20")

    st.markdown(
        """
        ### Navigation

        Select a page from the sidebar.

        • Overview

        • Student Analytics

        • Placement Analytics

        • Recruiter Analytics

        • Engagement Analytics

        • College Value Score

        • Data Quality
        """
    )

    st.markdown("---")

    st.caption("Developed using Python & Streamlit")

# -------------------------------------------------------
# HEADER
# -------------------------------------------------------

st.title("🎓 College Value Dashboard")

st.markdown("""
### College Placement Intelligence Platform

The College Value Dashboard provides an integrated view of student placement performance,
recruiter engagement, student activity, salary insights, and overall college effectiveness.

The dashboard is built using real placement data and automatically generated relational datasets
to simulate a real college placement management system.
""")

st.divider()

# -------------------------------------------------------
# QUICK OVERVIEW
# -------------------------------------------------------

st.subheader("Quick Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Students",
        summary["Total Students"]
    )

with col2:

    st.metric(
        "Placement Rate",
        f"{summary['Placement Rate']}%"
    )

with col3:

    st.metric(
        "Recruiters",
        summary["Recruiters"]
    )

with col4:

    st.metric(
        "College Score",
        f"{summary['College Value Score']}/100"
    )

st.divider()

# -------------------------------------------------------
# PROJECT FEATURES
# -------------------------------------------------------

st.subheader("Dashboard Modules")

c1, c2 = st.columns(2)

with c1:

    st.markdown("""
### 📊 Analytics

- Overview Dashboard
- Student Analytics
- Placement Analytics
- Recruiter Analytics
- Engagement Analytics
- College Value Score
""")

with c2:

    st.markdown("""
### ⚙ Features

- Interactive Filters
- KPI Cards
- Plotly Visualizations
- Data Validation
- Salary Insights
- Export Ready
""")

st.divider()

# -------------------------------------------------------
# PROJECT WORKFLOW
# -------------------------------------------------------

st.subheader("Project Workflow")

st.markdown("""

```text
Placement Dataset
        │
        ▼
Generate Relational Datasets
        │
        ▼
Load Data
        │
        ▼
Validate Data
        │
        ▼
Calculate KPIs
        │
        ▼
Interactive Dashboard
        │
        ▼
Insights & Decisions
```

""")

st.divider()

# -------------------------------------------------------
# DATASETS
# -------------------------------------------------------

st.subheader("Datasets Used")

dataset_df = {
    "Dataset": [
        "Students",
        "Recruiters",
        "Applications",
        "Interviews",
        "Offers",
        "Activity"
    ],
    "Description": [
        "Student academic & placement information",
        "Recruiter details",
        "Job applications",
        "Interview history",
        "Offer records",
        "Portal activity"
    ]
}

st.table(dataset_df)

st.divider()

# -------------------------------------------------------
# ABOUT
# -------------------------------------------------------

st.subheader("About This Dashboard")

st.info(
"""
This dashboard has been developed to help placement officers
monitor college placement performance using interactive analytics.

Navigate using the sidebar to explore detailed dashboards and insights.
"""
)

# -------------------------------------------------------
# FOOTER
# -------------------------------------------------------

st.markdown("---")

st.caption(
    "© 2026 College Value Dashboard | Built with Streamlit"
)