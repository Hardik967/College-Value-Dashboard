import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.filters import *
from utils.charts import *
from utils.metrics import *

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="Placement Analytics",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Placement Analytics")

st.markdown(
    "Analyze the complete placement lifecycle from applications to final offers."
)

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

data = load_data()

students = data["students"]
applications = data["applications"]
interviews = data["interviews"]
offers = data["offers"]
recruiters = data["recruiters"]

# -------------------------------------------------------
# FILTERS
# -------------------------------------------------------

st.sidebar.header("Placement Filters")

students = department_filter(students)
students = gender_filter(students)
students = placement_filter(students)

# Filter related datasets based on visible students

student_ids = students["student_id"].tolist()

applications = applications[
    applications["student_id"].isin(student_ids)
]

interviews = interviews[
    interviews["student_id"].isin(student_ids)
]

offers = offers[
    offers["student_id"].isin(student_ids)
]

# -------------------------------------------------------
# KPI CARDS
# -------------------------------------------------------

st.subheader("Placement KPIs")

placement = placement_rate(students)

applications_count = len(applications)

interviews_count = len(interviews)

offers_count = len(offers)

offer_rate = offer_acceptance_rate(offers)

average_package = average_salary(students)

highest_package = highest_salary(students)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Placement Rate",
    f"{placement}%"
)

c2.metric(
    "Applications",
    applications_count
)

c3.metric(
    "Interviews",
    interviews_count
)

c4.metric(
    "Offers",
    offers_count
)

c5, c6, c7 = st.columns(3)

c5.metric(
    "Offer Acceptance",
    f"{offer_rate}%"
)

c6.metric(
    "Average Package",
    f"{average_package} LPA"
)

c7.metric(
    "Highest Package",
    f"{highest_package} LPA"
)

st.divider()

# -------------------------------------------------------
# APPLICATION STATUS
# -------------------------------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Application Status")

    application_status = (

        applications["status"]

        .value_counts()

        .reset_index()

    )

    application_status.columns = [

        "Status",

        "Count"

    ]

    st.plotly_chart(

        donut_chart(

            application_status,

            "Status",

            "Count",

            "Application Status"

        ),

        use_container_width=True

    )

with right:

    st.subheader("Interview Results")

    interview_result = (

        interviews["result"]

        .value_counts()

        .reset_index()

    )

    interview_result.columns = [

        "Result",

        "Count"

    ]

    st.plotly_chart(

        pie_chart(

            interview_result,

            "Result",

            "Count",

            "Interview Results"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# PLACEMENT FUNNEL
# -------------------------------------------------------

st.subheader("Placement Funnel")

labels = [

    "Applications",

    "Interviews",

    "Offers"

]

values = [

    applications_count,

    interviews_count,

    offers_count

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
# MONTHLY APPLICATION TREND
# -------------------------------------------------------

applications["application_date"] = pd.to_datetime(
    applications["application_date"]
)

monthly_applications = (

    applications

    .groupby(

        applications["application_date"].dt.to_period("M")

    )

    .size()

    .reset_index(name="Applications")

)

monthly_applications["application_date"] = (

    monthly_applications["application_date"]

    .astype(str)

)

st.subheader("Monthly Applications")

st.plotly_chart(

    line_chart(

        monthly_applications,

        "application_date",

        "Applications",

        "Monthly Application Trend"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# MONTHLY INTERVIEW TREND
# -------------------------------------------------------

interviews["interview_date"] = pd.to_datetime(
    interviews["interview_date"]
)

monthly_interviews = (

    interviews

    .groupby(

        interviews["interview_date"].dt.to_period("M")

    )

    .size()

    .reset_index(name="Interviews")

)

monthly_interviews["interview_date"] = (

    monthly_interviews["interview_date"]

    .astype(str)

)

left, right = st.columns(2)

with left:

    st.plotly_chart(

        area_chart(

            monthly_interviews,

            "interview_date",

            "Interviews",

            "Monthly Interviews"

        ),

        use_container_width=True

    )

with right:

    offers["offer_date"] = pd.to_datetime(
        offers["offer_date"]
    )

    monthly_offers = (

        offers

        .groupby(

            offers["offer_date"].dt.to_period("M")

        )

        .size()

        .reset_index(name="Offers")

    )

    monthly_offers["offer_date"] = (

        monthly_offers["offer_date"]

        .astype(str)

    )

    st.plotly_chart(

        area_chart(

            monthly_offers,

            "offer_date",

            "Offers",

            "Monthly Offers"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# DEPARTMENT-WISE PLACEMENTS
# -------------------------------------------------------

st.subheader("Department-wise Placement")

placed_students = students[
    students["placement_status"] == "Placed"
]

dept = (
    placed_students
    .groupby("department")
    .size()
    .reset_index(name="Placed Students")
)

st.plotly_chart(

    bar_chart(

        dept,

        "department",

        "Placed Students",

        "Department-wise Placements"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# AVERAGE PACKAGE BY DEPARTMENT
# -------------------------------------------------------

salary = students.dropna(subset=["salary"])

salary_dept = (

    salary

    .groupby("department")["salary"]

    .mean()

    .reset_index()

)

left, right = st.columns(2)

with left:

    st.plotly_chart(

        bar_chart(

            salary_dept,

            "department",

            "salary",

            "Average Package"

        ),

        use_container_width=True

    )

with right:

    st.plotly_chart(

        box_plot(

            salary,

            "department",

            "salary",

            "Salary Distribution"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# OFFER ACCEPTANCE
# -------------------------------------------------------

st.subheader("Offer Acceptance")

offer_status = (

    offers["accepted"]

    .value_counts()

    .reset_index()

)

offer_status.columns = [

    "Accepted",

    "Students"

]

left, right = st.columns(2)

with left:

    st.plotly_chart(

        pie_chart(

            offer_status,

            "Accepted",

            "Students",

            "Offer Acceptance"

        ),

        use_container_width=True

    )

with right:

    joining = (

        offers["joining_status"]

        .value_counts()

        .reset_index()

    )

    joining.columns = [

        "Joining Status",

        "Students"

    ]

    st.plotly_chart(

        donut_chart(

            joining,

            "Joining Status",

            "Students",

            "Joining Status"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# COMPANY-WISE HIRING
# -------------------------------------------------------

st.subheader("Top Hiring Companies")

company = (

    offers

    .groupby("company_id")

    .size()

    .reset_index(name="Offers")

)

company = company.merge(

    recruiters[["company_id", "company_name"]],

    on="company_id",

    how="left"

)

company = company.sort_values(

    "Offers",

    ascending=False

).head(10)

st.plotly_chart(

    bar_chart(

        company,

        "company_name",

        "Offers",

        "Top Hiring Companies"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# PLACEMENT SUCCESS BY DEPARTMENT
# -------------------------------------------------------

st.subheader("Placement Success")

department_summary = (

    students

    .groupby(

        ["department", "placement_status"]

    )

    .size()

    .reset_index(name="Students")

)

st.plotly_chart(

    bar_chart(

        department_summary,

        "department",

        "Students",

        "Placement Status by Department",

        color="placement_status"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# TOP PACKAGES
# -------------------------------------------------------

st.subheader("Top Salary Packages")

top_salary = (

    salary

    .sort_values(

        "salary",

        ascending=False

    )

    .head(10)

)

st.dataframe(

    top_salary[

        [

            "student_id",

            "department",

            "degree_type",

            "salary"

        ]

    ],

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# PLACEMENT SUMMARY TABLE
# -------------------------------------------------------

st.subheader("Placement Summary")

summary = pd.DataFrame({

    "Metric": [

        "Applications",

        "Interviews",

        "Offers",

        "Placement Rate",

        "Offer Acceptance",

        "Average Package",

        "Highest Package"

    ],

    "Value": [

        applications_count,

        interviews_count,

        offers_count,

        f"{placement}%",

        f"{offer_rate}%",

        f"{average_package} LPA",

        f"{highest_package} LPA"

    ]

})

st.table(summary)

st.divider()

# -------------------------------------------------------
# DATA PREVIEW
# -------------------------------------------------------

st.subheader("Offer Records")

preview = offers.merge(

    recruiters[["company_id", "company_name"]],

    on="company_id",

    how="left"

)

st.dataframe(

    preview,

    use_container_width=True,

    height=350

)

st.download_button(

    "⬇ Download Placement Data",

    preview.to_csv(index=False),

    file_name="placement_analytics.csv",

    mime="text/csv"

)

st.divider()

st.caption("Placement Analytics • College Value Dashboard")