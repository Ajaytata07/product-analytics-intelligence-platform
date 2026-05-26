import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import timedelta

fake = Faker()
random.seed(42)
np.random.seed(42)

NUM_USERS = 50000

countries = ["USA", "Canada", "UK", "India", "Germany"]
devices = ["Desktop", "Mobile", "Tablet"]
channels = ["Google Ads", "LinkedIn", "Organic", "Referral", "Email"]
plans = ["Free", "Pro", "Enterprise"]

event_types = [
    "signup",
    "email_verified",
    "onboarding_started",
    "onboarding_completed",
    "workspace_created",
    "feature_used",
    "trial_started",
    "subscription_started",
    "payment_success",
    "support_ticket",
    "cancellation"
]

features = [
    "dashboard",
    "report_builder",
    "team_collaboration",
    "export_csv",
    "alerts",
    "api_access"
]

# -------------------------
# USERS
# -------------------------
users = []

for user_id in range(1, NUM_USERS + 1):
    signup_date = fake.date_between(start_date='-2y', end_date='today')

    users.append({
        "user_id": user_id,
        "signup_date": signup_date,
        "country": random.choice(countries),
        "device_type": random.choice(devices),
        "acquisition_channel": random.choice(channels),
        "plan_type": random.choice(plans),
        "age": random.randint(20, 60),
        "company_size": random.choice(["1-10", "11-50", "51-200", "201+"])
    })

users_df = pd.DataFrame(users)
users_df.to_csv("data/raw/users.csv", index=False)

print("Users generated")

# -------------------------
# EVENTS
# -------------------------
events = []
event_id = 1

for _, user in users_df.iterrows():
    base_date = pd.to_datetime(user["signup_date"])

    num_events = random.randint(10, 40)

    user_events = ["signup"]

    if random.random() < 0.95:
        user_events.append("email_verified")

    if random.random() < 0.90:
        user_events.append("onboarding_started")

    if random.random() < 0.75:
        user_events.append("onboarding_completed")

    if random.random() < 0.70:
        user_events.append("workspace_created")

    if random.random() < 0.50:
        user_events.append("trial_started")

    if random.random() < 0.35:
        user_events.append("subscription_started")

    if random.random() < 0.30:
        user_events.append("payment_success")

    if random.random() < 0.10:
        user_events.append("support_ticket")

    if random.random() < 0.08:
        user_events.append("cancellation")

    while len(user_events) < num_events:
        user_events.append("feature_used")

    for event in user_events:
        event_time = base_date + timedelta(days=random.randint(0, 365))

        events.append({
            "event_id": event_id,
            "user_id": user["user_id"],
            "event_time": event_time,
            "event_name": event,
            "session_id": random.randint(100000, 999999),
            "feature_name": random.choice(features) if event == "feature_used" else None,
            "experiment_variant": random.choice(["A", "B"])
        })

        event_id += 1

events_df = pd.DataFrame(events)

events_df.to_csv("data/raw/events.csv", index=False)

print(events_df.shape)
print("Events generated successfully")