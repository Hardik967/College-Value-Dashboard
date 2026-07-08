import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.metrics import dashboard_summary
from utils.filters import *
from utils.charts import *

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="Overview",
    page_icon="📊",
    layout="wide"
)

st.title("📊 College Overview Dashboard")

st.markdown(
    "Monitor the overall placement performance, recruiter activity and college value."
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

# -------------------------------------------------------
# SIDEBAR FILTERS
# -------------------------------------------------------

st.sidebar.header("Filters")

students = department_filter(students)
students = gender_filter(students)
students = placement_filter(students)
students = degree_filter(students)
students = workex_filter(students)

# -------------------------------------------------------
# KPI SUMMARY
# -------------------------------------------------------

summary = dashboard_summary(
    students,
    recruiters,
    applications,
    interviews,
    offers,
    activity
)

st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Students",
    summary["Total Students"]
)

c2.metric(
    "Placement Rate",
    f"{summary['Placement Rate']}%"
)

c3.metric(
    "Recruiters",
    summary["Recruiters"]
)

c4.metric(
    "College Score",
    f"{summary['College Value Score']}/100"
)

c5, c6, c7, c8 = st.columns(4)

c5.metric(
    "Applications",
    summary["Applications"]
)

c6.metric(
    "Interviews",
    summary["Interviews"]
)

c7.metric(
    "Offers",
    summary["Offers"]
)

c8.metric(
    "Average Salary",
    f"{summary['Average Salary']} LPA"
)

st.divider()

# -------------------------------------------------------
# PLACEMENT STATUS
# -------------------------------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Placement Status")

    placement = (
        students["placement_status"]
        .value_counts()
        .reset_index()
    )

    placement.columns = [
        "Placement Status",
        "Students"
    ]

    st.plotly_chart(

        donut_chart(

            placement,

            "Placement Status",

            "Students",

            "Placement Status Distribution"

        ),

        use_container_width=True

    )

with right:

    st.subheader("Gender Distribution")

    gender = (

        students["gender"]

        .value_counts()

        .reset_index()

    )

    gender.columns = [

        "Gender",

        "Students"

    ]

    st.plotly_chart(

        pie_chart(

            gender,

            "Gender",

            "Students",

            "Gender Distribution"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# DEPARTMENT ANALYSIS
# -------------------------------------------------------

st.subheader("Department-wise Students")

dept = (

    students

    .groupby("department")

    .size()

    .reset_index(name="Students")

)

st.plotly_chart(

    bar_chart(

        dept,

        "department",

        "Students",

        "Department Distribution"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# SALARY ANALYSIS
# -------------------------------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Salary Distribution")

    salary = students.dropna(subset=["salary"])

    st.plotly_chart(

        histogram(

            salary,

            "salary",

            "Salary Distribution"

        ),

        use_container_width=True

    )

with right:

    st.subheader("Degree vs Salary")

    salary_degree = (

        salary

        .groupby("degree_type")["salary"]

        .mean()

        .reset_index()

    )

    st.plotly_chart(

        bar_chart(

            salary_degree,

            "degree_type",

            "salary",

            "Average Salary by Degree"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# RECRUITER SUMMARY
# -------------------------------------------------------

st.subheader("Top Recruiters")

top = recruiters.sort_values(
    "jobs_filled",
    ascending=False
).head(10)

st.plotly_chart(

    bar_chart(

        top,

        "company_name",

        "jobs_filled",

        "Top Recruiters"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# APPLICATION FUNNEL
# -------------------------------------------------------

st.subheader("Placement Funnel")

labels = [

    "Applications",

    "Interviews",

    "Offers"

]

values = [

    summary["Applications"],

    summary["Interviews"],

    summary["Offers"]

]

st.plotly_chart(

    funnel_chart(

        labels,

        values,

        "Placement Funnel"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# COLLEGE VALUE SCORE
# -------------------------------------------------------

st.subheader("College Value Score")

st.plotly_chart(

    gauge_chart(

        summary["College Value Score"],

        "College Value Score"

    ),

    use_container_width=True

)

st.success(

    f"""
Overall Grade : **{summary['Grade']}**

The score is calculated using placement rate,
offer acceptance,
recruiter efficiency,
profile completion
and interview success.
"""
)

st.divider()

# -------------------------------------------------------
# DATA PREVIEW
# -------------------------------------------------------

st.subheader("Student Dataset Preview")

st.dataframe(

    students,

    use_container_width=True,

    height=350

)

st.download_button(

    "⬇ Download Student Data",

    students.to_csv(index=False),

    "students.csv",

    "text/csv"

)

st.divider()

st.caption(
    "Overview Dashboard • College Value Dashboard"
)