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
    page_title="Recruiter Analytics",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Recruiter Analytics")

st.markdown(
    "Analyze recruiter participation, hiring activity and company performance."
)

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

data = load_data()

recruiters = data["recruiters"]
applications = data["applications"]
offers = data["offers"]
interviews = data["interviews"]

# -------------------------------------------------------
# FILTERS
# -------------------------------------------------------

st.sidebar.header("Recruiter Filters")

recruiters = industry_filter(recruiters)

# -------------------------------------------------------
# KPI CARDS
# -------------------------------------------------------

st.subheader("Recruiter KPIs")

total_companies = recruiters["company_name"].nunique()

jobs_posted_count = recruiters["jobs_posted"].sum()

jobs_filled_count = recruiters["jobs_filled"].sum()

fill_rate = recruiter_fill_rate(recruiters)

avg_package = round(
    recruiters["average_package"].mean(),
    2
)

highest_package = round(
    recruiters["average_package"].max(),
    2
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Recruiters",
    total_companies
)

c2.metric(
    "Jobs Posted",
    jobs_posted_count
)

c3.metric(
    "Jobs Filled",
    jobs_filled_count
)

c4, c5, c6 = st.columns(3)

c4.metric(
    "Hiring Efficiency",
    f"{fill_rate}%"
)

c5.metric(
    "Average Package",
    f"{avg_package} LPA"
)

c6.metric(
    "Highest Package",
    f"{highest_package} LPA"
)

st.divider()

# -------------------------------------------------------
# INDUSTRY DISTRIBUTION
# -------------------------------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Industry Distribution")

    industry = (

        recruiters["industry"]

        .value_counts()

        .reset_index()

    )

    industry.columns = [

        "Industry",

        "Companies"

    ]

    st.plotly_chart(

        pie_chart(

            industry,

            "Industry",

            "Companies",

            "Industry Distribution"

        ),

        use_container_width=True

    )

with right:

    st.subheader("Recruiter Locations")

    location = (

        recruiters["location"]

        .value_counts()

        .reset_index()

    )

    location.columns = [

        "Location",

        "Companies"

    ]

    st.plotly_chart(

        donut_chart(

            location,

            "Location",

            "Companies",

            "Recruiter Locations"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# JOBS POSTED VS FILLED
# -------------------------------------------------------

st.subheader("Jobs Posted vs Jobs Filled")

comparison = recruiters[

    [

        "company_name",

        "jobs_posted",

        "jobs_filled"

    ]

]

comparison = comparison.melt(

    id_vars="company_name",

    var_name="Metric",

    value_name="Count"

)

st.plotly_chart(

    bar_chart(

        comparison,

        "company_name",

        "Count",

        "Jobs Posted vs Jobs Filled",

        color="Metric"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# TOP RECRUITERS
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
# JOB SHARE
# -------------------------------------------------------

st.subheader("Recruiter Job Share")

share = recruiters[

    [

        "company_name",

        "jobs_posted"

    ]

]

st.plotly_chart(

    treemap(

        share,

        path=["company_name"],

        values="jobs_posted",

        title="Jobs Posted by Recruiter"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# MONTHLY VISITS
# -------------------------------------------------------

recruiters["visit_date"] = pd.to_datetime(
    recruiters["visit_date"]
)

monthly = (

    recruiters

    .groupby(

        recruiters["visit_date"].dt.to_period("M")

    )

    .size()

    .reset_index(name="Recruiters")

)

monthly["visit_date"] = monthly[
    "visit_date"
].astype(str)

st.subheader("Monthly Recruiter Visits")

st.plotly_chart(

    line_chart(

        monthly,

        "visit_date",

        "Recruiters",

        "Recruiter Visits"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# HIRING EFFICIENCY
# -------------------------------------------------------

st.subheader("Hiring Efficiency by Recruiter")

efficiency = recruiters.copy()

efficiency["Hiring Efficiency (%)"] = (
    efficiency["jobs_filled"] /
    efficiency["jobs_posted"] * 100
).round(2)

efficiency = efficiency.sort_values(
    "Hiring Efficiency (%)",
    ascending=False
)

st.plotly_chart(

    bar_chart(

        efficiency,

        "company_name",

        "Hiring Efficiency (%)",

        "Recruiter Hiring Efficiency"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# PACKAGE ANALYSIS
# -------------------------------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Average Package Offered")

    package = recruiters.sort_values(
        "average_package",
        ascending=False
    )

    st.plotly_chart(

        bar_chart(

            package,

            "company_name",

            "average_package",

            "Average Package by Recruiter"

        ),

        use_container_width=True

    )

with right:

    st.subheader("Package Distribution")

    st.plotly_chart(

        histogram(

            recruiters,

            "average_package",

            "Package Distribution"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# INDUSTRY PACKAGE ANALYSIS
# -------------------------------------------------------

industry_package = (

    recruiters

    .groupby("industry")["average_package"]

    .mean()

    .reset_index()

)

st.subheader("Average Package by Industry")

st.plotly_chart(

    bar_chart(

        industry_package,

        "industry",

        "average_package",

        "Industry Package Comparison"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# COMPANY OFFER DISTRIBUTION
# -------------------------------------------------------

st.subheader("Offers by Company")

offer_company = (

    offers

    .groupby("company_id")

    .size()

    .reset_index(name="Offers")

)

offer_company = offer_company.merge(

    recruiters[

        [

            "company_id",

            "company_name"

        ]

    ],

    on="company_id",

    how="left"

)

offer_company = offer_company.sort_values(

    "Offers",

    ascending=False

)

st.plotly_chart(

    bar_chart(

        offer_company,

        "company_name",

        "Offers",

        "Company-wise Offers"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# RECRUITER SUMMARY
# -------------------------------------------------------

st.subheader("Recruiter Performance Summary")

summary = recruiters[

    [

        "company_name",

        "industry",

        "location",

        "jobs_posted",

        "jobs_filled",

        "average_package"

    ]

].copy()

summary["Hiring Efficiency (%)"] = (

    summary["jobs_filled"]

    /

    summary["jobs_posted"]

    * 100

).round(2)

st.dataframe(

    summary,

    use_container_width=True,

    height=350

)

st.divider()

# -------------------------------------------------------
# TOP RECRUITERS TABLE
# -------------------------------------------------------

st.subheader("Top 10 Recruiters")

top10 = summary.sort_values(

    "Hiring Efficiency (%)",

    ascending=False

).head(10)

st.table(top10)

st.divider()

# -------------------------------------------------------
# DOWNLOAD REPORT
# -------------------------------------------------------

st.download_button(

    "⬇ Download Recruiter Report",

    summary.to_csv(index=False),

    file_name="recruiter_report.csv",

    mime="text/csv"

)

st.divider()

# -------------------------------------------------------
# INSIGHTS
# -------------------------------------------------------

st.subheader("Key Insights")

highest_company = recruiters.loc[
    recruiters["average_package"].idxmax(),
    "company_name"
]

highest_package = recruiters["average_package"].max()

best_efficiency = efficiency.iloc[0]

st.success(f"""
**Highest Paying Recruiter:** {highest_company} ({highest_package:.2f} LPA)

**Best Hiring Efficiency:** {best_efficiency['company_name']} ({best_efficiency['Hiring Efficiency (%)']:.2f}%)

**Total Recruiters:** {len(recruiters)}

**Jobs Posted:** {recruiters['jobs_posted'].sum()}

**Jobs Filled:** {recruiters['jobs_filled'].sum()}
""")

st.divider()

st.caption(
    "Recruiter Analytics • College Value Dashboard"
)