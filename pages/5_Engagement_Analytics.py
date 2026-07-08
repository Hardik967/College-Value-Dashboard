import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.filters import *
from utils.charts import *

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="Engagement Analytics",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Engagement Analytics")

st.markdown(
    "Analyze student portal usage, profile completion, resume uploads and engagement."
)

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

data = load_data()

students = data["students"]
activity = data["activity"]

# -------------------------------------------------------
# FILTERS
# -------------------------------------------------------

st.sidebar.header("Student Filters")

students = department_filter(students)
students = gender_filter(students)
students = placement_filter(students)

student_ids = students["student_id"].tolist()

activity = activity[
    activity["student_id"].isin(student_ids)
]

# -------------------------------------------------------
# KPI CARDS
# -------------------------------------------------------

total_logins = activity["login_count"].sum()

avg_completion = round(
    activity["profile_completion"].mean(),
    2
)

resume_uploaded = (
    activity["resume_uploaded"] == "Yes"
).sum()

mock_tests = activity["mock_tests"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Logins",
    total_logins
)

c2.metric(
    "Profile Completion",
    f"{avg_completion}%"
)

c3.metric(
    "Resume Uploads",
    resume_uploaded
)

c4.metric(
    "Mock Tests",
    mock_tests
)

st.divider()

# -------------------------------------------------------
# LOGIN TREND
# -------------------------------------------------------

activity["login_date"] = pd.to_datetime(
    activity["login_date"]
)

daily = (

    activity

    .groupby("login_date")

    .agg(

        {

            "login_count":"sum"

        }

    )

    .reset_index()

)

st.subheader("Daily Login Trend")

st.plotly_chart(

    line_chart(

        daily,

        "login_date",

        "login_count",

        "Daily Logins"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# PROFILE COMPLETION
# -------------------------------------------------------

left, right = st.columns(2)

with left:

    profile = (

        activity

        .groupby("student_id")["profile_completion"]

        .mean()

        .reset_index()

    )

    st.plotly_chart(

        histogram(

            profile,

            "profile_completion",

            "Profile Completion"

        ),

        use_container_width=True

    )

with right:

    completion = pd.DataFrame({

        "Status":[

            "Completed",

            "Incomplete"

        ],

        "Students":[

            len(

                profile[
                    profile["profile_completion"] >= 80
                ]
            ),

            len(

                profile[
                    profile["profile_completion"] < 80
                ]
            )

        ]

    })

    st.plotly_chart(

        pie_chart(

            completion,

            "Status",

            "Students",

            "Profile Completion Status"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# RESUME UPLOADS
# -------------------------------------------------------

resume = (

    activity["resume_uploaded"]

    .value_counts()

    .reset_index()

)

resume.columns = [

    "Resume",

    "Students"

]

left, right = st.columns(2)

with left:

    st.plotly_chart(

        donut_chart(

            resume,

            "Resume",

            "Students",

            "Resume Upload Status"

        ),

        use_container_width=True

    )

with right:

    upload = (

        activity

        .groupby("student_id")

        .agg(

            {

                "resume_uploaded":"count"

            }

        )

        .reset_index()

    )

    st.plotly_chart(

        histogram(

            upload,

            "resume_uploaded",

            "Resume Upload Frequency"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# LOGIN DISTRIBUTION
# -------------------------------------------------------

st.subheader("Student Login Distribution")

student_login = (

    activity

    .groupby("student_id")["login_count"]

    .sum()

    .reset_index()

)

st.plotly_chart(

    histogram(

        student_login,

        "login_count",

        "Total Logins per Student"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# DEPARTMENT ENGAGEMENT
# -------------------------------------------------------

engagement = activity.merge(

    students[

        [

            "student_id",

            "department"

        ]

    ],

    on="student_id",

    how="left"

)

department = (

    engagement

    .groupby("department")["login_count"]

    .sum()

    .reset_index()

)

st.subheader("Department Engagement")

st.plotly_chart(

    bar_chart(

        department,

        "department",

        "login_count",

        "Department-wise Engagement"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# MOCK TEST ANALYTICS
# -------------------------------------------------------

st.subheader("Mock Test Analysis")

mock = (

    activity

    .groupby("student_id")["mock_tests"]

    .sum()

    .reset_index()

)

left, right = st.columns(2)

with left:

    st.plotly_chart(

        histogram(

            mock,

            "mock_tests",

            "Mock Tests Taken"

        ),

        use_container_width=True

    )

with right:

    top_mock = (

        mock

        .sort_values(

            "mock_tests",

            ascending=False

        )

        .head(10)

    )

    st.plotly_chart(

        bar_chart(

            top_mock,

            "student_id",

            "mock_tests",

            "Top Mock Test Participants"

        ),

        use_container_width=True

    )

st.divider()

# -------------------------------------------------------
# STUDENT ENGAGEMENT SCORE
# -------------------------------------------------------

engagement_score = (

    activity

    .groupby("student_id")

    .agg({

        "login_count":"sum",

        "profile_completion":"mean",

        "mock_tests":"sum"

    })

    .reset_index()

)

engagement_score["Engagement Score"] = (

    engagement_score["login_count"] * 0.40 +

    engagement_score["profile_completion"] * 0.40 +

    engagement_score["mock_tests"] * 5

)

engagement_score["Engagement Score"] = (

    engagement_score["Engagement Score"]

    .round(2)

)

st.subheader("Top Engaged Students")

top_students = (

    engagement_score

    .sort_values(

        "Engagement Score",

        ascending=False

    )

    .head(10)

)

st.plotly_chart(

    bar_chart(

        top_students,

        "student_id",

        "Engagement Score",

        "Top Student Engagement"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# WEEKLY ACTIVITY
# -------------------------------------------------------

activity["Week"] = (

    activity["login_date"]

    .dt.isocalendar()

    .week

)

weekly = (

    activity

    .groupby("Week")

    .agg({

        "login_count":"sum"

    })

    .reset_index()

)

st.subheader("Weekly Activity")

st.plotly_chart(

    area_chart(

        weekly,

        "Week",

        "login_count",

        "Weekly Portal Activity"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# PROFILE COMPLETION LEADERBOARD
# -------------------------------------------------------

leaderboard = (

    activity

    .groupby("student_id")["profile_completion"]

    .mean()

    .reset_index()

)

leaderboard = leaderboard.sort_values(

    "profile_completion",

    ascending=False

).head(15)

st.subheader("Profile Completion Leaderboard")

st.plotly_chart(

    bar_chart(

        leaderboard,

        "student_id",

        "profile_completion",

        "Top Profile Completion"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# CORRELATION HEATMAP
# -------------------------------------------------------

numeric = activity[

    [

        "login_count",

        "profile_completion",

        "mock_tests",

        "applications_today"

    ]

]

st.subheader("Activity Correlation")

st.plotly_chart(

    heatmap(

        numeric,

        "Activity Correlation"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# STUDENT ACTIVITY TABLE
# -------------------------------------------------------

st.subheader("Student Activity")

activity_table = (

    activity

    .groupby("student_id")

    .agg({

        "login_count":"sum",

        "profile_completion":"mean",

        "mock_tests":"sum",

        "applications_today":"sum"

    })

    .reset_index()

)

st.dataframe(

    activity_table,

    use_container_width=True,

    height=350

)

st.download_button(

    "⬇ Download Activity Report",

    activity_table.to_csv(index=False),

    file_name="engagement_report.csv",

    mime="text/csv"

)

st.divider()

# -------------------------------------------------------
# KEY INSIGHTS
# -------------------------------------------------------

st.subheader("Key Insights")

highest_login = activity_table.loc[
    activity_table["login_count"].idxmax()
]

highest_profile = activity_table.loc[
    activity_table["profile_completion"].idxmax()
]

highest_mock = activity_table.loc[
    activity_table["mock_tests"].idxmax()
]

st.success(f"""
**Highest Portal Usage:** Student {highest_login['student_id']} ({int(highest_login['login_count'])} logins)

**Best Profile Completion:** Student {highest_profile['student_id']} ({highest_profile['profile_completion']:.2f}%)

**Most Mock Tests:** Student {highest_mock['student_id']} ({int(highest_mock['mock_tests'])} tests)

**Average Profile Completion:** {avg_completion:.2f}%

**Total Resume Uploads:** {resume_uploaded}
""")

st.divider()

st.caption(
    "Engagement Analytics • College Value Dashboard"
)