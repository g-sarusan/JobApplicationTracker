import streamlit as st
import pandas as pd 
from database import get_connection

st.set_page_config(
    page_title = "Job Application Tracker",
    page_icon = "📊",
    layout = "wide"
)

st.title("Job Application Tracker")
st.write("Application analytics and performance")

conn = get_connection()
df = pd.read_sql(
    "SELECT * FROM applications",
    conn
)

conn.close()

st.subheader("Application Records")
st.dataframe(df)

st.subheader("Applications by Resume Family")

resume_counts = (
    df.groupby("resume_family")
    .size()
    .reset_index(name="total_applications")
)

st.bar_chart(
    resume_counts,
    x="resume_family",
    y="total_applications"
)

total_applications = len(df)

total_interviews = df[
    df["current_status"].isin(["Interview", "Final Round"])
].shape[0]

interview_rate = (total_interviews/total_applications)*100

total_offers = df[
    df["current_status"] == "Offer"
].shape[0]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Applications", total_applications)
col2.metric("Total Interviews", total_interviews)
col3.metric("Interview Rate", f"{interview_rate:.1f}%")
col4.metric("Total Offers", total_offers)

# line graph
df["applied_at"] = pd.to_datetime(df["applied_at"])

monthly_apps = (
    df.groupby(df["applied_at"].dt.to_period("M"))
    .size()
    .reset_index(name="total_applications")
)

monthly_apps["applied_at"] = (
    monthly_apps["applied_at"].dt.to_timestamp()
)

st.subheader("Applications Over Time")
st.line_chart(
    monthly_apps,
    x="applied_at",
    y="total_applications"
)

time_period = st.selectbox(
    "Select time period",
    ["Daily", "Weekly", "Monthly", "Quarterly"]
)

if time_period == "Daily":
    df["period"] = df["applied_at"].dt.to_period("D")

if time_period == "Weekly":
    df["period"] = df["applied_at"].dt.to_period("W")

if time_period == "Monthly":
    df["period"] = df["applied_at"].dt.to_period("M")

if time_period == "Quarterly":
    df["period"] = df["applied_at"].dt.to_period("Q")


resume_trends = df.pivot_table(
    index = "period",
    columns = "resume_family",
    values = "application_id",
    aggfunc = "count",
    fill_value = 0
)

resume_trends.index = resume_trends.index.to_timestamp()
st.subheader("Applications by Resume Family Over Time")
st.line_chart(resume_trends)

