import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.filters import *
from utils.charts import *

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="Student Analytics",
    page_icon="👨‍🎓",
    layout="wide"
)

st.title("👨‍🎓 Student Analytics")

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

data = load_data()

students = data["students"]

# -------------------------------------------------------
# FILTERS
# -------------------------------------------------------

st.sidebar.header("Filters")

students = department_filter(students)
students = gender_filter(students)
students = placement_filter(students)
students = degree_filter(students)
students = workex_filter(students)

# -------------------------------------------------------
# KPIs
# -------------------------------------------------------

placed = len(
    students[
        students["placement_status"] == "Placed"
    ]
)

not_placed = len(
    students[
        students["placement_status"] == "Not Placed"
    ]
)

avg_cgpa = round(
    students["degree_percentage"].mean(),
    2
)

avg_mba = round(
    students["mba_percentage"].mean(),
    2
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Students", len(students))
c2.metric("Placed", placed)
c3.metric("Not Placed", not_placed)
c4.metric("Avg Degree %", avg_cgpa)

st.divider()

# -------------------------------------------------------
# GENDER & WORK EXPERIENCE
# -------------------------------------------------------

left, right = st.columns(2)

with left:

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

with right:

    work = (
        students["work_experience"]
        .value_counts()
        .reset_index()
    )

    work.columns = [
        "Work Experience",
        "Students"
    ]

    st.plotly_chart(

        donut_chart(

            work,

            "Work Experience",

            "Students",

            "Work Experience"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# DEPARTMENT
# -------------------------------------------------------

dept = (
    students
    .groupby("department")
    .size()
    .reset_index(name="Students")
)

st.subheader("Department Distribution")

st.plotly_chart(

    bar_chart(

        dept,

        "department",

        "Students",

        "Students by Department"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# DEGREE TYPE
# -------------------------------------------------------

degree = (
    students
    .groupby("degree_type")
    .size()
    .reset_index(name="Students")
)

left, right = st.columns(2)

with left:

    st.plotly_chart(

        bar_chart(

            degree,

            "degree_type",

            "Students",

            "Degree Type"

        ),

        use_container_width=True

    )

with right:

    spec = (
        students
        .groupby("mba_specialization")
        .size()
        .reset_index(name="Students")
    )

    st.plotly_chart(

        pie_chart(

            spec,

            "mba_specialization",

            "Students",

            "MBA Specialization"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# ACADEMIC PERFORMANCE
# -------------------------------------------------------

left, right = st.columns(2)

with left:

    st.plotly_chart(

        histogram(

            students,

            "degree_percentage",

            "Degree Percentage"

        ),

        use_container_width=True

    )

with right:

    st.plotly_chart(

        histogram(

            students,

            "mba_percentage",

            "MBA Percentage"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# SSC VS HSC
# -------------------------------------------------------

st.subheader("SSC Percentage vs HSC Percentage")

st.plotly_chart(

    scatter_chart(

        students,

        "ssc_percentage",

        "hsc_percentage",

        "placement_status",

        "SSC vs HSC"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# SALARY ANALYSIS
# -------------------------------------------------------

salary = students.dropna(subset=["salary"])

salary_degree = (
    salary
    .groupby("department")["salary"]
    .mean()
    .reset_index()
)

st.subheader("Average Salary by Department")

st.plotly_chart(

    bar_chart(

        salary_degree,

        "department",

        "salary",

        "Department Salary"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# CORRELATION
# -------------------------------------------------------

numeric = students[
    [
        "ssc_percentage",
        "hsc_percentage",
        "degree_percentage",
        "employability_test",
        "mba_percentage"
    ]
]

st.subheader("Academic Correlation")

st.plotly_chart(

    heatmap(

        numeric,

        "Correlation Matrix"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# TABLE
# -------------------------------------------------------

st.subheader("Student Records")

st.dataframe(
    students,
    use_container_width=True,
    height=350
)

st.download_button(
    "Download Student Dataset",
    students.to_csv(index=False),
    "students.csv",
    "text/csv"
)