import pandas as pd


# -------------------------------------------------------
# REQUIRED COLUMNS
# -------------------------------------------------------

def check_required_columns(df, required_columns):

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    return missing


# -------------------------------------------------------
# MISSING VALUES
# -------------------------------------------------------

def missing_values(df):

    return df.isnull().sum()


# -------------------------------------------------------
# DUPLICATE RECORDS
# -------------------------------------------------------

def duplicate_records(df):

    return df[df.duplicated()]


# -------------------------------------------------------
# EMPTY DATAFRAME
# -------------------------------------------------------

def is_empty(df):

    return len(df) == 0


# -------------------------------------------------------
# NEGATIVE NUMBERS
# -------------------------------------------------------

def negative_values(df, column):

    if column not in df.columns:
        return pd.DataFrame()

    return df[df[column] < 0]


# -------------------------------------------------------
# INVALID SALARY
# -------------------------------------------------------

def invalid_salary(df):

    if "salary" not in df.columns:
        return pd.DataFrame()

    return df[
        (df["salary"] < 0)
    ]


# -------------------------------------------------------
# INVALID PROFILE COMPLETION
# -------------------------------------------------------

def invalid_profile_completion(df):

    if "profile_completion" not in df.columns:
        return pd.DataFrame()

    return df[
        (df["profile_completion"] < 0)
        |
        (df["profile_completion"] > 100)
    ]


# -------------------------------------------------------
# INVALID LOGIN COUNT
# -------------------------------------------------------

def invalid_login(df):

    if "login_count" not in df.columns:
        return pd.DataFrame()

    return df[
        df["login_count"] < 0
    ]


# -------------------------------------------------------
# INVALID DATE
# -------------------------------------------------------

def invalid_dates(df, column):

    if column not in df.columns:
        return pd.DataFrame()

    try:

        pd.to_datetime(df[column])

        return pd.DataFrame()

    except Exception:

        return df


# -------------------------------------------------------
# SUMMARY
# -------------------------------------------------------

def validation_summary(data):

    summary = {}

    for name, df in data.items():

        summary[name] = {

            "Rows": len(df),

            "Columns": len(df.columns),

            "Missing Values": int(
                df.isnull().sum().sum()
            ),

            "Duplicate Rows": int(
                df.duplicated().sum()
            )

        }

    return pd.DataFrame(summary).T