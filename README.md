# Product Analytics Intelligence Platform

## Overview

The Product Analytics Intelligence Platform is an end-to-end analytics solution designed to simulate how modern SaaS companies monitor product usage, customer behavior, conversion performance, retention, and churn risk.

This project replicates a real-world product analytics environment by generating realistic user and behavioral event data, storing it in PostgreSQL, performing SQL-based business analysis, building an interactive analytics dashboard, and integrating machine learning for churn prediction.

It demonstrates practical experience in product analytics, business intelligence, data engineering, machine learning, and cloud deployment.

---

## Business Problem

SaaS companies need to answer critical business questions such as:

- How many users convert from signup to paid subscription?
- Where do users drop off in the onboarding funnel?
- Which acquisition channels bring the highest-value customers?
- Which features are most frequently used?
- How well are users retained over time?
- Which users are at risk of churning?

This platform provides a centralized solution for answering these questions.

---

## Project Architecture

```text
Data Generation
      ↓
PostgreSQL Database
      ↓
SQL Analytics Layer
      ↓
Machine Learning Churn Prediction
      ↓
Interactive Streamlit Dashboard
      ↓
Cloud Deployment
```

---

## Features

### Product Funnel Analytics
Track the complete customer journey:

- Signup
- Email Verification
- Onboarding Started
- Onboarding Completed
- Workspace Creation
- Free Trial Started
- Subscription Started
- Payment Success

Helps identify conversion bottlenecks.

---

### Customer Churn Analysis
Measure:

- churned users
- churn rate
- cancellation trends
- segment-level churn insights

Supports retention strategy planning.

---

### Acquisition Channel Performance
Analyze conversion performance across:

- Google Ads
- LinkedIn
- Organic
- Referral
- Email

Helps optimize marketing spend.

---

### Feature Adoption Analytics
Track feature usage for:

- Dashboard
- Report Builder
- Alerts
- API Access
- Export CSV
- Team Collaboration

Supports product roadmap decisions.

---

### Cohort Retention Analysis
Visualize retention over time using cohort heatmaps.

Answers:

- Do users come back?
- How sticky is the product?
- Which cohorts retain better?

---

### Interactive Dashboard
Business-friendly dashboard with filters for:

- Country
- Device Type
- Acquisition Channel
- Plan Type
- Signup Date Range

Includes:

- KPI cards
- Funnel visualization
- Feature usage trends
- Retention heatmaps
- Churn insights
- Conversion analysis

---

### Machine Learning Churn Prediction
Predict users likely to cancel using behavioral features.

Enables proactive retention strategies.

---

## Tech Stack

### Programming
- Python

### Database
- PostgreSQL
- Neon (Cloud PostgreSQL)

### Analytics
- SQL
- Pandas
- NumPy

### Visualization
- Streamlit
- Plotly

### Machine Learning
- Scikit-learn

### Deployment
- GitHub
- Streamlit Cloud / Railway
- Neon PostgreSQL

---

## Dataset

Synthetic SaaS product dataset:

- **50,000 users**
- **1,247,378 behavioral events**

### Users Table
Contains:

- user_id
- signup_date
- country
- device_type
- acquisition_channel
- plan_type
- age
- company_size

### Events Table
Contains:

- event_id
- user_id
- event_name
- event_time
- feature_name

---

## Key Business Metrics

Tracked metrics include:

- Total Users
- Total Events
- Funnel Conversion Rate
- Paid Conversion Rate
- Churn Rate
- Retention Rate
- Feature Adoption
- Acquisition Channel Performance

---

## Example Insights

Sample findings:

- 50,000 total users
- 1.24M+ product events
- 7.93% churn rate
- LinkedIn highest conversion channel
- Feature adoption concentrated around dashboard/reporting tools

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Ajaytata07/product-analytics-intelligence-platform.git
cd product-analytics-intelligence-platform
```

---

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database Setup

Create PostgreSQL database:

```sql
CREATE DATABASE product_analytics_db;
```

Load schema and data.

Or connect directly to cloud PostgreSQL via Neon.

---

## Configure Environment

Create:

```text
.streamlit/secrets.toml
```

Add:

```toml
DB_URL="your_postgresql_connection_string"
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Deployment

Cloud-ready deployment using:

- Neon PostgreSQL
- GitHub
- Streamlit Cloud / Railway

---

## Skills Demonstrated

This project demonstrates:

- Product Analytics
- Business Intelligence
- SQL Querying
- Data Modeling
- Funnel Analysis
- Retention Analytics
- Cohort Analysis
- Churn Analysis
- Machine Learning
- Dashboard Development
- Cloud Deployment
- Data Engineering

---

## Use Cases

Relevant for roles such as:

- Data Analyst
- Product Analyst
- Business Intelligence Analyst
- Analytics Engineer
- Product Data Scientist
- Growth Analyst

---

## Future Improvements

Potential enhancements:

- real-time event streaming (Kafka)
- A/B testing framework
- customer lifetime value prediction
- anomaly detection
- recommendation engine
- role-based dashboard access
- automated reporting

---

## Author

**Ajay Tata**

Master’s in Data Science  
University of Colorado Boulder

GitHub: https://github.com/Ajaytata07
