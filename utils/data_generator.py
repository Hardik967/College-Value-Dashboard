import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)


# -------------------------------------------------------
# Load Original Dataset
# -------------------------------------------------------

df = pd.read_csv("data/Placement_Data_Full_Class.csv")

df.columns = [c.strip().lower() for c in df.columns]

# -------------------------------------------------------
# Generate Students Dataset
# -------------------------------------------------------

students = df.copy()

students.rename(columns={
    "sl_no": "student_id",
    "ssc_p": "ssc_percentage",
    "ssc_b": "ssc_board",
    "hsc_p": "hsc_percentage",
    "hsc_b": "hsc_board",
    "hsc_s": "hsc_stream",
    "degree_p": "degree_percentage",
    "degree_t": "degree_type",
    "workex": "work_experience",
    "etest_p": "employability_test",
    "specialisation": "mba_specialization",
    "mba_p": "mba_percentage",
    "status": "placement_status"
}, inplace=True)

departments = [
    "Computer Science",
    "Information Technology",
    "Electronics",
    "Mechanical",
    "Civil",
    "Electrical"
]

students["department"] = np.random.choice(
    departments,
    len(students)
)

students["student_name"] = [
    f"Student_{i:03d}"
    for i in range(1, len(students)+1)
]

students["registration_date"] = pd.to_datetime(
    np.random.choice(
        pd.date_range("2024-01-01", "2024-12-31"),
        len(students)
    )
)

students.to_csv("data/students.csv", index=False)

print("students.csv created")


# -------------------------------------------------------
# Recruiters
# -------------------------------------------------------

companies = [
"TCS","Infosys","Wipro","Accenture","Capgemini",
"Cognizant","IBM","Amazon","Google","Microsoft",
"Deloitte","EY","KPMG","PwC","Oracle",
"Adobe","Zoho","HCL","Tech Mahindra","L&T",
"Flipkart","Reliance","PhonePe","Paytm",
"Cisco","Intel","SAP","Bosch","Siemens","Hexaware"
]

industries = [
"IT","Consulting","Finance",
"Manufacturing","E-Commerce"
]

locations = [
"Bangalore",
"Pune",
"Hyderabad",
"Chennai",
"Noida",
"Gurgaon",
"Mumbai"
]

recruiters = []

for i, company in enumerate(companies):

    recruiters.append({

        "company_id": f"C{i+1:03d}",

        "company_name": company,

        "industry": random.choice(industries),

        "location": random.choice(locations),

        "jobs_posted": random.randint(10,35),

        "jobs_filled": random.randint(5,25),

        "average_package": round(random.uniform(4,18),2),

        "visit_date": datetime(2025,1,1)+timedelta(
            days=random.randint(0,180)
        )

    })

recruiters = pd.DataFrame(recruiters)

recruiters.to_csv("data/recruiters.csv",index=False)

print("recruiters.csv created")


# -------------------------------------------------------
# Applications
# -------------------------------------------------------

roles = [
"Software Engineer",
"Data Analyst",
"Business Analyst",
"ML Engineer",
"Cloud Engineer",
"QA Engineer",
"Backend Developer",
"Frontend Developer"
]

statuses = [
"Applied",
"Shortlisted",
"Interview",
"Rejected",
"Offer"
]

applications=[]

application_id=1

for sid in students.student_id:

    applied=random.randint(8,20)

    selected=random.sample(
        list(recruiters.company_id),
        applied
    )

    for company in selected:

        applications.append({

            "application_id":application_id,

            "student_id":sid,

            "company_id":company,

            "job_role":random.choice(roles),

            "application_date":datetime(2025,1,1)+timedelta(
                days=random.randint(0,180)
            ),

            "status":random.choice(statuses)

        })

        application_id+=1

applications=pd.DataFrame(applications)

applications.to_csv(
    "data/applications.csv",
    index=False
)

print("applications.csv created")


# -------------------------------------------------------
# Interviews
# -------------------------------------------------------

rounds=[
"Aptitude",
"Technical",
"Managerial",
"HR"
]

results=[
"Pass",
"Fail"
]

interviews=[]

iid=1

for _,row in applications.iterrows():

    if row["status"] in [
        "Interview",
        "Offer"
    ]:

        interviews.append({

            "interview_id":iid,

            "student_id":row.student_id,

            "company_id":row.company_id,

            "round":random.choice(rounds),

            "interview_date":row.application_date+
                timedelta(days=random.randint(5,25)),

            "result":random.choice(results)

        })

        iid+=1

interviews=pd.DataFrame(interviews)

interviews.to_csv(
    "data/interviews.csv",
    index=False
)

print("interviews.csv created")


# -------------------------------------------------------
# Offers
# -------------------------------------------------------

offers=[]

oid=1

for _,row in interviews.iterrows():

    if random.random()<0.35:

        offers.append({

            "offer_id":oid,

            "student_id":row.student_id,

            "company_id":row.company_id,

            "package_lpa":round(
                random.uniform(4,20),2
            ),

            "offer_date":row.interview_date+
                timedelta(days=5),

            "accepted":random.choice(
                ["Yes","No"]
            ),

            "joining_status":random.choice(

                ["Joined",
                 "Pending",
                 "Declined"]

            )

        })

        oid+=1

offers=pd.DataFrame(offers)

offers.to_csv(
    "data/offers.csv",
    index=False
)

print("offers.csv created")


# -------------------------------------------------------
# Activity Dataset
# -------------------------------------------------------

activity=[]

aid=1

for sid in students.student_id:

    days=random.randint(15,50)

    for _ in range(days):

        activity.append({

            "activity_id":aid,

            "student_id":sid,

            "login_date":datetime(2025,1,1)+timedelta(
                days=random.randint(0,180)
            ),

            "login_count":random.randint(1,5),

            "resume_uploaded":random.choice(
                ["Yes","No"]
            ),

            "profile_completion":random.randint(
                50,100
            ),

            "mock_tests":random.randint(
                0,8
            ),

            "applications_today":random.randint(
                0,2
            )

        })

        aid+=1

activity=pd.DataFrame(activity)

activity.to_csv(
    "data/activity.csv",
    index=False
)

print("activity.csv created")


print("\n-----------------------------------")
print("All datasets generated successfully")
print("-----------------------------------")