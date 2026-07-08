import pandas as pd


# -----------------------------------------------------
# BASIC COUNTS
# -----------------------------------------------------

def total_students(students):
    return len(students)


def total_recruiters(recruiters):
    return recruiters["company_id"].nunique()


def total_applications(applications):
    return len(applications)


def total_interviews(interviews):
    return len(interviews)


def total_offers(offers):
    return len(offers)


# -----------------------------------------------------
# PLACEMENT METRICS
# -----------------------------------------------------

def placed_students(students):
    return len(
        students[
            students["placement_status"] == "Placed"
        ]
    )


def placement_rate(students):

    total = len(students)

    placed = placed_students(students)

    if total == 0:
        return 0

    return round((placed / total) * 100, 2)


def average_salary(students):

    salary = students["salary"].dropna()

    if len(salary) == 0:
        return 0

    return round(salary.mean() / 100000, 2)


def highest_salary(students):

    salary = students["salary"].dropna()

    if len(salary) == 0:
        return 0

    return round(salary.max() / 100000, 2)


# -----------------------------------------------------
# APPLICATION METRICS
# -----------------------------------------------------

def shortlisted_count(applications):

    return len(
        applications[
            applications["status"] == "Shortlisted"
        ]
    )


def rejected_count(applications):

    return len(
        applications[
            applications["status"] == "Rejected"
        ]
    )


def interview_count(applications):

    return len(
        applications[
            applications["status"] == "Interview"
        ]
    )


def application_success_rate(applications):

    total = len(applications)

    shortlisted = shortlisted_count(applications)

    if total == 0:
        return 0

    return round(
        shortlisted / total * 100,
        2
    )


# -----------------------------------------------------
# INTERVIEW METRICS
# -----------------------------------------------------

def interview_pass_rate(interviews):

    total = len(interviews)

    passed = len(

        interviews[
            interviews["result"] == "Pass"
        ]

    )

    if total == 0:
        return 0

    return round(
        passed / total * 100,
        2
    )


# -----------------------------------------------------
# OFFER METRICS
# -----------------------------------------------------

def accepted_offers(offers):

    return len(

        offers[
            offers["accepted"] == "Yes"
        ]

    )


def offer_acceptance_rate(offers):

    total = len(offers)

    accepted = accepted_offers(offers)

    if total == 0:
        return 0

    return round(
        accepted / total * 100,
        2
    )


# -----------------------------------------------------
# RECRUITER METRICS
# -----------------------------------------------------

def jobs_posted(recruiters):

    return recruiters["jobs_posted"].sum()


def jobs_filled(recruiters):

    return recruiters["jobs_filled"].sum()


def recruiter_fill_rate(recruiters):

    posted = jobs_posted(recruiters)

    filled = jobs_filled(recruiters)

    if posted == 0:
        return 0

    return round(
        filled / posted * 100,
        2
    )


# -----------------------------------------------------
# ENGAGEMENT
# -----------------------------------------------------

def total_logins(activity):

    return activity["login_count"].sum()


def average_profile_completion(activity):

    return round(

        activity[
            "profile_completion"
        ].mean(),

        2

    )


def resume_upload_rate(activity):

    total = len(activity)

    uploaded = len(

        activity[
            activity["resume_uploaded"] == "Yes"
        ]

    )

    if total == 0:
        return 0

    return round(
        uploaded / total * 100,
        2
    )


# -----------------------------------------------------
# COLLEGE VALUE SCORE
# -----------------------------------------------------

def college_value_score(

        students,
        recruiters,
        offers,
        activity,
        interviews

):

    score = (

        placement_rate(students) * 0.35 +

        offer_acceptance_rate(offers) * 0.20 +

        recruiter_fill_rate(recruiters) * 0.20 +

        average_profile_completion(activity) * 0.15 +

        interview_pass_rate(interviews) * 0.10

    )

    return round(score, 2)


# -----------------------------------------------------
# PERFORMANCE GRADE
# -----------------------------------------------------

def performance_grade(score):

    if score >= 90:
        return "A+"

    elif score >= 80:
        return "A"

    elif score >= 70:
        return "B"

    elif score >= 60:
        return "C"

    elif score >= 50:
        return "D"

    return "Needs Improvement"


# -----------------------------------------------------
# KPI SUMMARY
# -----------------------------------------------------

def dashboard_summary(

        students,
        recruiters,
        applications,
        interviews,
        offers,
        activity

):

    score = college_value_score(
        students,
        recruiters,
        offers,
        activity,
        interviews
    )

    return {

        "Total Students":
            total_students(students),

        "Placed Students":
            placed_students(students),

        "Placement Rate":
            placement_rate(students),

        "Average Salary":
            average_salary(students),

        "Highest Salary":
            highest_salary(students),

        "Recruiters":
            total_recruiters(recruiters),

        "Applications":
            total_applications(applications),

        "Interviews":
            total_interviews(interviews),

        "Offers":
            total_offers(offers),

        "Offer Acceptance":
            offer_acceptance_rate(offers),

        "Recruiter Fill Rate":
            recruiter_fill_rate(recruiters),

        "Resume Upload Rate":
            resume_upload_rate(activity),

        "Profile Completion":
            average_profile_completion(activity),

        "College Value Score":
            score,

        "Grade":
            performance_grade(score)

    }