import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.metrics import *
from utils.charts import *

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="College Value Score",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 College Value Score")

st.markdown("""
The College Value Score is a composite KPI that evaluates overall college
placement performance based on multiple placement indicators.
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

# -------------------------------------------------------
# CALCULATE METRICS
# -------------------------------------------------------

placement = placement_rate(students)

offer_rate = offer_acceptance_rate(offers)

recruiter_rate = recruiter_fill_rate(recruiters)

profile_completion = average_profile_completion(activity)

interview_rate = interview_pass_rate(interviews)

college_score = college_value_score(
    students,
    recruiters,
    offers,
    activity,
    interviews
)

grade = performance_grade(college_score)

# -------------------------------------------------------
# KPI CARDS
# -------------------------------------------------------

st.subheader("Overall Performance")

c1, c2, c3 = st.columns(3)

c1.metric(
    "College Score",
    f"{college_score}/100"
)

c2.metric(
    "Performance Grade",
    grade
)

c3.metric(
    "Placement Rate",
    f"{placement}%"
)

st.divider()

# -------------------------------------------------------
# GAUGE CHART
# -------------------------------------------------------

st.subheader("College Value Score")

st.plotly_chart(

    gauge_chart(

        college_score,

        "College Value Score"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# SCORE COMPONENTS
# -------------------------------------------------------

st.subheader("Score Components")

score_df = pd.DataFrame({

    "Component":[

        "Placement Rate",

        "Offer Acceptance",

        "Recruiter Efficiency",

        "Profile Completion",

        "Interview Success"

    ],

    "Score":[

        placement,

        offer_rate,

        recruiter_rate,

        profile_completion,

        interview_rate

    ]

})

st.plotly_chart(

    bar_chart(

        score_df,

        "Component",

        "Score",

        "Component Scores"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# WEIGHTAGE
# -------------------------------------------------------

weights = pd.DataFrame({

    "Metric":[

        "Placement Rate",

        "Offer Acceptance",

        "Recruiter Efficiency",

        "Profile Completion",

        "Interview Success"

    ],

    "Weight":[

        35,

        20,

        20,

        15,

        10

    ]

})

left, right = st.columns(2)

with left:

    st.plotly_chart(

        pie_chart(

            weights,

            "Metric",

            "Weight",

            "Weight Distribution"

        ),

        use_container_width=True

    )

with right:

    st.table(weights)

st.divider()

# -------------------------------------------------------
# PERFORMANCE SCALE
# -------------------------------------------------------

st.subheader("Performance Scale")

performance = pd.DataFrame({

    "Grade":[

        "A+",

        "A",

        "B",

        "C",

        "D",

        "Needs Improvement"

    ],

    "Range":[

        "90-100",

        "80-89",

        "70-79",

        "60-69",

        "50-59",

        "<50"

    ]

})

st.table(performance)

st.divider()

# -------------------------------------------------------
# RADAR CHART
# -------------------------------------------------------

st.subheader("Performance Radar")

radar = go.Figure()

radar.add_trace(

    go.Scatterpolar(

        r=[
            placement,
            offer_rate,
            recruiter_rate,
            profile_completion,
            interview_rate
        ],

        theta=[
            "Placement",
            "Offer",
            "Recruiter",
            "Profile",
            "Interview"
        ],

        fill="toself",

        name="College"

    )

)

radar.update_layout(

    polar=dict(

        radialaxis=dict(

            visible=True,

            range=[0,100]

        )

    ),

    showlegend=False,

    height=550

)

st.plotly_chart(
    radar,
    use_container_width=True
)

st.divider()

# -------------------------------------------------------
# STRENGTHS & WEAKNESSES
# -------------------------------------------------------

st.subheader("Strength Analysis")

strength = score_df.sort_values(
    "Score",
    ascending=False
).head(3)

weakness = score_df.sort_values(
    "Score"
).head(2)

left, right = st.columns(2)

with left:

    st.success("### Top Strengths")

    for _, row in strength.iterrows():

        st.write(
            f"✅ {row['Component']} : {row['Score']:.2f}"
        )

with right:

    st.error("### Improvement Areas")

    for _, row in weakness.iterrows():

        st.write(
            f"⚠ {row['Component']} : {row['Score']:.2f}"
        )

st.divider()

# -------------------------------------------------------
# DEPARTMENT PERFORMANCE
# -------------------------------------------------------

st.subheader("Department-wise Placement Rate")

department = (

    students

    .groupby("department")

    .apply(

        lambda x:

        (x["placement_status"]=="Placed").mean()*100

    )

    .reset_index(name="Placement Rate")

)

st.plotly_chart(

    bar_chart(

        department,

        "department",

        "Placement Rate",

        "Department Placement Rate"

    ),

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# RECOMMENDATIONS
# -------------------------------------------------------

st.subheader("Recommendations")

recommendations = []

if placement < 75:

    recommendations.append(
        "Improve overall placement rate through stronger recruiter engagement."
    )

if offer_rate < 70:

    recommendations.append(
        "Increase interview preparation to improve offer acceptance."
    )

if recruiter_rate < 80:

    recommendations.append(
        "Strengthen partnerships with recruiters to improve hiring efficiency."
    )

if profile_completion < 85:

    recommendations.append(
        "Encourage students to complete their profiles and resumes."
    )

if interview_rate < 70:

    recommendations.append(
        "Conduct more mock interviews and aptitude sessions."
    )

if len(recommendations) == 0:

    st.success(
        "Excellent overall performance. Continue maintaining the current strategy."
    )

else:

    for item in recommendations:

        st.warning(item)

st.divider()

# -------------------------------------------------------
# SCORE BREAKDOWN
# -------------------------------------------------------

st.subheader("Score Breakdown")

breakdown = score_df.copy()

breakdown["Weight (%)"] = [

    35,

    20,

    20,

    15,

    10

]

breakdown["Contribution"] = (

    breakdown["Score"]

    *

    breakdown["Weight (%)"]

    /100

).round(2)

st.dataframe(

    breakdown,

    use_container_width=True

)

st.divider()

# -------------------------------------------------------
# EXPORT
# -------------------------------------------------------

st.download_button(

    "⬇ Download College Score Report",

    breakdown.to_csv(index=False),

    file_name="college_value_score.csv",

    mime="text/csv"

)

st.divider()

# -------------------------------------------------------
# FINAL INSIGHTS
# -------------------------------------------------------

st.subheader("Overall Assessment")

if college_score >= 90:

    message = """
The college demonstrates outstanding placement performance,
excellent recruiter engagement and strong student readiness.
"""

elif college_score >= 80:

    message = """
The college performs well overall with minor areas that can
be improved to achieve excellent performance.
"""

elif college_score >= 70:

    message = """
The college has a solid placement ecosystem but should focus
on improving recruiter participation and interview success.
"""

elif college_score >= 60:

    message = """
Moderate performance. Strategic improvements are needed in
placement activities and student engagement.
"""

else:

    message = """
Immediate attention is required across placement activities,
student engagement and recruiter collaboration.
"""

st.info(message)

st.divider()

st.caption(
    "College Value Score • College Value Dashboard"
)