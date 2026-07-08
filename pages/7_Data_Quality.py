import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.validations import *

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="Data Quality",
    page_icon="✅",
    layout="wide"
)

st.title("✅ Data Quality Dashboard")

st.markdown("""
Monitor dataset quality, completeness, duplicates,
missing values and validation status.
""")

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

datasets = {
    "Students": students,
    "Recruiters": recruiters,
    "Applications": applications,
    "Interviews": interviews,
    "Offers": offers,
    "Activity": activity
}

# -------------------------------------------------------
# DATASET OVERVIEW
# -------------------------------------------------------

st.subheader("Dataset Overview")

summary = validation_summary(datasets)

st.dataframe(
    summary,
    use_container_width=True
)

st.divider()

# -------------------------------------------------------
# KPI CARDS
# -------------------------------------------------------

total_rows = sum(len(df) for df in datasets.values())

total_columns = sum(len(df.columns) for df in datasets.values())

missing = sum(
    df.isnull().sum().sum()
    for df in datasets.values()
)

duplicates = sum(
    df.duplicated().sum()
    for df in datasets.values()
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Datasets",
    len(datasets)
)

c2.metric(
    "Rows",
    total_rows
)

c3.metric(
    "Missing Values",
    int(missing)
)

c4.metric(
    "Duplicate Rows",
    int(duplicates)
)

st.divider()

# -------------------------------------------------------
# MISSING VALUES
# -------------------------------------------------------

st.subheader("Missing Values")

for name, df in datasets.items():

    miss = missing_values(df)

    miss = miss[miss > 0]

    with st.expander(name):

        if len(miss) == 0:

            st.success("No missing values found.")

        else:

            st.dataframe(
                miss,
                use_container_width=True
            )

st.divider()

# -------------------------------------------------------
# DUPLICATES
# -------------------------------------------------------

st.subheader("Duplicate Records")

for name, df in datasets.items():

    dup = duplicate_records(df)

    with st.expander(name):

        if len(dup) == 0:

            st.success("No duplicate rows found.")

        else:

            st.dataframe(
                dup,
                use_container_width=True
            )

st.divider()

# -------------------------------------------------------
# SALARY VALIDATION
# -------------------------------------------------------

st.subheader("Salary Validation")

invalid = invalid_salary(students)

if len(invalid) == 0:

    st.success("No invalid salary values detected.")

else:

    st.dataframe(
        invalid,
        use_container_width=True
    )

st.divider()

# -------------------------------------------------------
# PROFILE COMPLETION
# -------------------------------------------------------

st.subheader("Profile Completion Validation")

profile = invalid_profile_completion(activity)

if len(profile) == 0:

    st.success("Profile completion values are valid.")

else:

    st.dataframe(
        profile,
        use_container_width=True
    )

st.divider()

# -------------------------------------------------------
# LOGIN VALIDATION
# -------------------------------------------------------

st.subheader("Login Validation")

login = invalid_login(activity)

if len(login) == 0:

    st.success("Login values are valid.")

else:

    st.dataframe(
        login,
        use_container_width=True
    )

st.divider()

# -------------------------------------------------------
# REQUIRED COLUMNS
# -------------------------------------------------------

st.subheader("Required Column Validation")

required = {

    "Students":[
        "student_id",
        "department",
        "placement_status",
        "salary"
    ],

    "Recruiters":[
        "company_id",
        "company_name",
        "jobs_posted"
    ],

    "Applications":[
        "application_id",
        "student_id",
        "company_id"
    ],

    "Interviews":[
        "interview_id",
        "student_id",
        "company_id"
    ],

    "Offers":[
        "offer_id",
        "student_id",
        "company_id"
    ],

    "Activity":[
        "activity_id",
        "student_id",
        "login_count"
    ]

}

for name, df in datasets.items():

    missing_cols = check_required_columns(
        df,
        required[name]
    )

    with st.expander(name):

        if len(missing_cols) == 0:

            st.success("All required columns available.")

        else:

            st.error(
                f"Missing Columns : {missing_cols}"
            )

st.divider()

# -------------------------------------------------------
# DATA PREVIEW
# -------------------------------------------------------

selected = st.selectbox(

    "Preview Dataset",

    list(datasets.keys())

)

st.dataframe(

    datasets[selected],

    use_container_width=True,

    height=350

)

st.download_button(

    "⬇ Download Dataset",

    datasets[selected].to_csv(index=False),

    f"{selected.lower()}.csv",

    "text/csv"

)

st.divider()

# -------------------------------------------------------
# QUALITY SCORE
# -------------------------------------------------------

st.subheader("Overall Data Quality Score")

quality = 100

quality -= min(missing,20)

quality -= min(duplicates,20)

quality = max(quality,0)

st.progress(quality/100)

st.metric(
    "Quality Score",
    f"{quality}/100"
)

if quality >= 95:

    st.success(
        "Excellent data quality."
    )

elif quality >= 85:

    st.info(
        "Good quality with minor issues."
    )

elif quality >= 70:

    st.warning(
        "Moderate quality."
    )

else:

    st.error(
        "Poor quality. Review datasets."
    )

st.divider()

# -------------------------------------------------------
# FINAL SUMMARY
# -------------------------------------------------------

st.subheader("Validation Summary")

summary_table = pd.DataFrame({

    "Validation":[

        "Missing Values",

        "Duplicate Records",

        "Salary Validation",

        "Profile Validation",

        "Login Validation"

    ],

    "Status":[

        "Passed" if missing==0 else "Failed",

        "Passed" if duplicates==0 else "Failed",

        "Passed" if len(invalid)==0 else "Failed",

        "Passed" if len(profile)==0 else "Failed",

        "Passed" if len(login)==0 else "Failed"

    ]

})

st.table(summary_table)

st.divider()

st.caption(
    "Data Quality Dashboard • College Value Dashboard"
)