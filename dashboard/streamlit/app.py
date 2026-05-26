import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px
import plotly.graph_objects as go

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Product Analytics Intelligence Platform",
    page_icon="📊",
    layout="wide"
)

# =========================
# DATABASE CONNECTION
# =========================
@st.cache_resource
def get_engine():
    return create_engine(st.secrets["DB_URL"])

engine = get_engine()

# =========================
# PAGE TITLE
# =========================
st.title(" Product Analytics Intelligence Platform")
st.caption("Executive product intelligence dashboard for growth, retention, and conversion monitoring")

# =========================
# LOAD FILTER DATA
# =========================
@st.cache_data
def load_filter_data():
    countries = pd.read_sql(
        "SELECT DISTINCT country FROM users ORDER BY country", engine
    )
    devices = pd.read_sql(
        "SELECT DISTINCT device_type FROM users ORDER BY device_type", engine
    )
    channels = pd.read_sql(
        "SELECT DISTINCT acquisition_channel FROM users ORDER BY acquisition_channel",
        engine
    )
    plans = pd.read_sql(
        "SELECT DISTINCT plan_type FROM users ORDER BY plan_type", engine
    )

    min_date = pd.read_sql(
        "SELECT MIN(signup_date) AS min_date FROM users", engine
    )
    max_date = pd.read_sql(
        "SELECT MAX(signup_date) AS max_date FROM users", engine
    )

    return countries, devices, channels, plans, min_date, max_date


countries, devices, channels, plans, min_date, max_date = load_filter_data()

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.header(" Global Filters")

selected_country = st.sidebar.multiselect(
    "Country",
    countries["country"].tolist(),
    default=countries["country"].tolist()
)

selected_device = st.sidebar.multiselect(
    "Device Type",
    devices["device_type"].tolist(),
    default=devices["device_type"].tolist()
)

selected_channel = st.sidebar.multiselect(
    "Acquisition Channel",
    channels["acquisition_channel"].tolist(),
    default=channels["acquisition_channel"].tolist()
)

selected_plan = st.sidebar.multiselect(
    "Plan Type",
    plans["plan_type"].tolist(),
    default=plans["plan_type"].tolist()
)

selected_dates = st.sidebar.date_input(
    "Signup Date Range",
    value=(
        min_date["min_date"].iloc[0],
        max_date["max_date"].iloc[0]
    )
)

# =========================
# DATE HANDLING
# =========================
if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date = selected_dates
    end_date = selected_dates

# =========================
# FILTER HELPERS
# =========================
def sql_list(values):
    return "(" + ", ".join([f"'{v}'" for v in values]) + ")"


country_filter = sql_list(selected_country)
device_filter = sql_list(selected_device)
channel_filter = sql_list(selected_channel)
plan_filter = sql_list(selected_plan)

joined_filter_clause = f"""
WHERE u.country IN {country_filter}
AND u.device_type IN {device_filter}
AND u.acquisition_channel IN {channel_filter}
AND u.plan_type IN {plan_filter}
AND u.signup_date BETWEEN '{start_date}' AND '{end_date}'
"""

users_filter_clause = f"""
WHERE country IN {country_filter}
AND device_type IN {device_filter}
AND acquisition_channel IN {channel_filter}
AND plan_type IN {plan_filter}
AND signup_date BETWEEN '{start_date}' AND '{end_date}'
"""

# =========================
# KPI QUERY
# =========================
kpi_query = f"""
SELECT
    COUNT(*) AS total_users,

    (
        SELECT COUNT(*)
        FROM events e
        JOIN users u ON e.user_id = u.user_id
        {joined_filter_clause}
    ) AS total_events,

    (
        SELECT ROUND(
            100.0 *
            COUNT(DISTINCT CASE
                WHEN e.event_name = 'cancellation'
                THEN e.user_id
            END)
            /
            COUNT(DISTINCT e.user_id),
            2
        )
        FROM events e
        JOIN users u ON e.user_id = u.user_id
        {joined_filter_clause}
    ) AS churn_rate,

    (
        SELECT ROUND(
            100.0 *
            COUNT(DISTINCT CASE
                WHEN e.event_name = 'payment_success'
                THEN e.user_id
            END)
            /
            COUNT(DISTINCT CASE
                WHEN e.event_name = 'signup'
                THEN e.user_id
            END),
            2
        )
        FROM events e
        JOIN users u ON e.user_id = u.user_id
        {joined_filter_clause}
    ) AS paid_conversion

FROM users
{users_filter_clause}
"""

kpi_df = pd.read_sql(kpi_query, engine)

# =========================
# KPI CARDS
# =========================
st.subheader("Executive Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Users", f"{kpi_df['total_users'][0]:,}")
col2.metric("Total Events", f"{kpi_df['total_events'][0]:,}")
col3.metric("Churn Rate", f"{kpi_df['churn_rate'][0]}%")
col4.metric("Paid Conversion", f"{kpi_df['paid_conversion'][0]}%")

# =========================
# FUNNEL QUERY
# =========================
funnel_query = f"""
SELECT *
FROM (
    SELECT 1, 'Signup', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'signup'

    UNION ALL

    SELECT 2, 'Email Verified', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'email_verified'

    UNION ALL

    SELECT 3, 'Onboarding Started', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'onboarding_started'

    UNION ALL

    SELECT 4, 'Onboarding Completed', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'onboarding_completed'

    UNION ALL

    SELECT 5, 'Workspace Created', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'workspace_created'

    UNION ALL

    SELECT 6, 'Trial Started', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'trial_started'

    UNION ALL

    SELECT 7, 'Subscription Started', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'subscription_started'

    UNION ALL

    SELECT 8, 'Payment Success', COUNT(DISTINCT e.user_id)
    FROM events e
    JOIN users u ON e.user_id = u.user_id
    {joined_filter_clause}
    AND e.event_name = 'payment_success'
) funnel(step_order, event_name, users)
ORDER BY step_order
"""

funnel_df = pd.read_sql(funnel_query, engine)

st.subheader("Conversion Funnel")

fig_funnel = px.funnel(
    funnel_df,
    x="users",
    y="event_name",
    title="Customer Conversion Journey"
)

st.plotly_chart(fig_funnel, use_container_width=True)

# =========================
# ACQUISITION QUERY
# =========================
acquisition_query = f"""
SELECT
    u.acquisition_channel,
    ROUND(
        100.0 *
        COUNT(DISTINCT CASE
            WHEN e.event_name = 'subscription_started'
            THEN e.user_id
        END)
        /
        COUNT(DISTINCT u.user_id),
        2
    ) AS conversion_rate
FROM users u
LEFT JOIN events e ON u.user_id = e.user_id
{joined_filter_clause}
GROUP BY u.acquisition_channel
ORDER BY conversion_rate DESC
"""

acq_df = pd.read_sql(acquisition_query, engine)

# =========================
# FEATURE QUERY
# =========================
feature_query = f"""
SELECT
    e.feature_name,
    COUNT(*) AS usage_count
FROM events e
JOIN users u ON e.user_id = u.user_id
{joined_filter_clause}
AND e.event_name = 'feature_used'
GROUP BY e.feature_name
ORDER BY usage_count DESC
"""

feature_df = pd.read_sql(feature_query, engine)

st.subheader("Business Intelligence Insights")

col5, col6 = st.columns(2)

with col5:
    fig_acq = px.bar(
        acq_df,
        x="acquisition_channel",
        y="conversion_rate",
        title="Acquisition Channel Conversion",
        text="conversion_rate"
    )
    fig_acq.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
    st.plotly_chart(fig_acq, use_container_width=True)

with col6:
    fig_feature = px.bar(
        feature_df,
        x="usage_count",
        y="feature_name",
        orientation="h",
        title="Feature Adoption"
    )
    st.plotly_chart(fig_feature, use_container_width=True)

# =========================
# MAU QUERY
# =========================
mau_query = f"""
SELECT
    DATE_TRUNC('month', e.event_time) AS month,
    COUNT(DISTINCT e.user_id) AS mau
FROM events e
JOIN users u ON e.user_id = u.user_id
{joined_filter_clause}
GROUP BY month
ORDER BY month
"""

mau_df = pd.read_sql(mau_query, engine)

# =========================
# CHURN QUERY
# =========================
churn_query = f"""
SELECT
    u.plan_type,
    COUNT(DISTINCT CASE
        WHEN e.event_name = 'cancellation'
        THEN e.user_id
    END) AS churned_users
FROM users u
LEFT JOIN events e ON u.user_id = e.user_id
{joined_filter_clause}
GROUP BY u.plan_type
ORDER BY churned_users DESC
"""

churn_df = pd.read_sql(churn_query, engine)

st.subheader("Growth & Retention Intelligence")

col7, col8 = st.columns(2)

with col7:
    fig_mau = px.line(
        mau_df,
        x="month",
        y="mau",
        title="Monthly Active Users Trend",
        markers=True
    )
    st.plotly_chart(fig_mau, use_container_width=True)

with col8:
    fig_churn = px.bar(
        churn_df,
        x="plan_type",
        y="churned_users",
        title="Churn by Plan Type",
        text="churned_users"
    )
    st.plotly_chart(fig_churn, use_container_width=True)
# =========================
# COHORT RETENTION
# =========================
cohort_query = f"""
WITH user_cohorts AS (
    SELECT
        u.user_id,
        DATE_TRUNC('month', u.signup_date) AS cohort_month
    FROM users u
    {joined_filter_clause}
),

user_activity AS (
    SELECT
        e.user_id,
        DATE_TRUNC('month', e.event_time) AS activity_month
    FROM events e
    JOIN users u
    ON e.user_id = u.user_id
    {joined_filter_clause}
),

cohort_data AS (
    SELECT
        uc.cohort_month,
        ua.activity_month,
        COUNT(DISTINCT ua.user_id) AS active_users
    FROM user_cohorts uc
    JOIN user_activity ua
    ON uc.user_id = ua.user_id
    GROUP BY uc.cohort_month, ua.activity_month
)

SELECT *
FROM cohort_data
ORDER BY cohort_month, activity_month
"""
cohort_df = pd.read_sql(cohort_query, engine)
if not cohort_df.empty:
    cohort_df["cohort_month"] = pd.to_datetime(
    cohort_df["cohort_month"],
    utc=True
).dt.tz_localize(None)

cohort_df["activity_month"] = pd.to_datetime(
    cohort_df["activity_month"],
    utc=True
).dt.tz_localize(None)

cohort_df["cohort_index"] = (
        (cohort_df["activity_month"].dt.year - cohort_df["cohort_month"].dt.year) * 12
        +
        (cohort_df["activity_month"].dt.month - cohort_df["cohort_month"].dt.month)
    )

cohort_pivot = cohort_df.pivot_table(
        index="cohort_month",
        columns="cohort_index",
        values="active_users",
        aggfunc="sum"
    )

cohort_size = cohort_pivot[0]

retention_matrix = cohort_pivot.divide(cohort_size, axis=0) * 100
st.subheader("Cohort Retention Analysis")

fig_heatmap = px.imshow(
    retention_matrix,
    aspect="auto",
    color_continuous_scale="Blues",
    labels=dict(
        x="Months Since Signup",
        y="Signup Cohort",
        color="Retention %"
    )
)

fig_heatmap.update_traces(
    text=retention_matrix.round(1).values,
    texttemplate="%{text}"
)
st.plotly_chart(fig_heatmap, use_container_width=True)
# =========================
# EXECUTIVE INSIGHTS
# =========================
st.subheader("AI Business Insights")

top_channel = acq_df.iloc[0]["acquisition_channel"]
top_conversion = acq_df.iloc[0]["conversion_rate"]

top_feature = feature_df.iloc[0]["feature_name"]
top_feature_usage = feature_df.iloc[0]["usage_count"]

highest_churn_plan = churn_df.iloc[0]["plan_type"]
highest_churn_value = churn_df.iloc[0]["churned_users"]

latest_mau = mau_df.iloc[-1]["mau"]
previous_mau = mau_df.iloc[-2]["mau"]

mau_growth = round(((latest_mau - previous_mau) / previous_mau) * 100, 2)

st.info(f"""
 Best acquisition channel: **{top_channel}** with **{top_conversion}% conversion**

 Most used feature: **{top_feature}** with **{top_feature_usage:,} uses**

Highest churn segment: **{highest_churn_plan}** with **{highest_churn_value:,} churned users**

 Latest MAU growth: **{mau_growth}%**
""")
# =========================
# ALERTS
# =========================
if kpi_df["churn_rate"][0] > 10:
    st.error(" Churn rate is above acceptable threshold.")

if kpi_df["paid_conversion"][0] < 25:
    st.warning(" Paid conversion is below expected benchmark.")

if mau_growth < 0:
    st.error(" Monthly active users are declining.")
