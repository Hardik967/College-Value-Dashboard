import pandas as pd
import streamlit as st


# -----------------------------------------------------
# Generic CSV Loader
# -----------------------------------------------------

@st.cache_data
def load_csv(path):
    """
    Load a CSV file with Streamlit caching.
    """

    return pd.read_csv(path)


# -----------------------------------------------------
# Load All Datasets
# -----------------------------------------------------

@st.cache_data
def load_data():

    students = load_csv("data/students.csv")

    recruiters = load_csv("data/recruiters.csv")

    applications = load_csv("data/applications.csv")

    interviews = load_csv("data/interviews.csv")

    offers = load_csv("data/offers.csv")

    activity = load_csv("data/activity.csv")

    return {
        "students": students,
        "recruiters": recruiters,
        "applications": applications,
        "interviews": interviews,
        "offers": offers,
        "activity": activity
    }


# -----------------------------------------------------
# Individual Loaders
# -----------------------------------------------------

@st.cache_data
def get_students():

    return load_csv("data/students.csv")


@st.cache_data
def get_recruiters():

    return load_csv("data/recruiters.csv")


@st.cache_data
def get_applications():

    return load_csv("data/applications.csv")


@st.cache_data
def get_interviews():

    return load_csv("data/interviews.csv")


@st.cache_data
def get_offers():

    return load_csv("data/offers.csv")


@st.cache_data
def get_activity():

    return load_csv("data/activity.csv")


# -----------------------------------------------------
# Dashboard Refresh
# -----------------------------------------------------

def refresh_cache():

    st.cache_data.clear()