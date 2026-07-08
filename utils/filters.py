import streamlit as st


# ---------------------------------------------------------
# DEPARTMENT FILTER
# ---------------------------------------------------------

def department_filter(df):

    departments = ["All"] + sorted(df["department"].dropna().unique().tolist())

    selected = st.sidebar.selectbox(
        "Department",
        departments
    )

    if selected != "All":
        df = df[df["department"] == selected]

    return df


# ---------------------------------------------------------
# GENDER FILTER
# ---------------------------------------------------------

def gender_filter(df):

    genders = ["All"] + sorted(df["gender"].dropna().unique().tolist())

    selected = st.sidebar.selectbox(
        "Gender",
        genders
    )

    if selected != "All":
        df = df[df["gender"] == selected]

    return df


# ---------------------------------------------------------
# PLACEMENT STATUS FILTER
# ---------------------------------------------------------

def placement_filter(df):

    status = ["All"] + sorted(df["placement_status"].dropna().unique().tolist())

    selected = st.sidebar.selectbox(
        "Placement Status",
        status
    )

    if selected != "All":
        df = df[df["placement_status"] == selected]

    return df


# ---------------------------------------------------------
# DEGREE FILTER
# ---------------------------------------------------------

def degree_filter(df):

    degree = ["All"] + sorted(df["degree_type"].dropna().unique().tolist())

    selected = st.sidebar.selectbox(
        "Degree",
        degree
    )

    if selected != "All":
        df = df[df["degree_type"] == selected]

    return df


# ---------------------------------------------------------
# MBA SPECIALIZATION
# ---------------------------------------------------------

def specialization_filter(df):

    spec = ["All"] + sorted(df["mba_specialization"].dropna().unique().tolist())

    selected = st.sidebar.selectbox(
        "MBA Specialization",
        spec
    )

    if selected != "All":
        df = df[df["mba_specialization"] == selected]

    return df


# ---------------------------------------------------------
# WORK EXPERIENCE
# ---------------------------------------------------------

def workex_filter(df):

    values = ["All"] + sorted(df["work_experience"].dropna().unique().tolist())

    selected = st.sidebar.selectbox(
        "Work Experience",
        values
    )

    if selected != "All":
        df = df[df["work_experience"] == selected]

    return df


# ---------------------------------------------------------
# SALARY RANGE
# ---------------------------------------------------------

def salary_filter(df):

    salary = df["salary"].fillna(0)

    minimum = int(salary.min())

    maximum = int(salary.max())

    selected = st.sidebar.slider(

        "Salary Range",

        minimum,

        maximum,

        (minimum, maximum)

    )

    df = df[
        salary.between(
            selected[0],
            selected[1]
        )
    ]

    return df


# ---------------------------------------------------------
# COMPANY FILTER
# ---------------------------------------------------------

def company_filter(df, recruiters):

    companies = ["All"] + sorted(
        recruiters["company_name"].unique().tolist()
    )

    selected = st.sidebar.selectbox(
        "Company",
        companies
    )

    if selected != "All":

        company_id = recruiters.loc[
            recruiters["company_name"] == selected,
            "company_id"
        ].iloc[0]

        df = df[df["company_id"] == company_id]

    return df


# ---------------------------------------------------------
# INDUSTRY FILTER
# ---------------------------------------------------------

def industry_filter(df):

    industries = ["All"] + sorted(df["industry"].unique().tolist())

    selected = st.sidebar.selectbox(
        "Industry",
        industries
    )

    if selected != "All":
        df = df[df["industry"] == selected]

    return df


# ---------------------------------------------------------
# DATE FILTER
# ---------------------------------------------------------

def date_filter(df, column):

    if column not in df.columns:
        return df

    df[column] = df[column].astype("datetime64[ns]")

    minimum = df[column].min()

    maximum = df[column].max()

    dates = st.sidebar.date_input(

        "Date Range",

        value=(minimum, maximum)

    )

    if len(dates) == 2:

        start, end = dates

        df = df[
            (df[column] >= str(start))
            &
            (df[column] <= str(end))
        ]

    return df


# ---------------------------------------------------------
# RESET BUTTON
# ---------------------------------------------------------

def reset_filters():

    if st.sidebar.button("Reset Filters"):

        st.cache_data.clear()

        st.rerun()