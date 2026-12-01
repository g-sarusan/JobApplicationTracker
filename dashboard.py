import streamlit as st
import pandas as pd 
from database import get_connection
from applications import update_application_status
from datetime import datetime, time, timezone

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

# update status
st.subheader("Update Application Status")

status_options = [
    "Applied",
    "Assessment",
    "Interview",
    "Final Round",
    "Offer",
    "Rejected",
    "Withdrawn"
]

if df.empty:
    st.info("There are no applications available to update")

else:
    application_labels = {
        row.application_id: (
            f"{row.company} - {row.role} "
            f"(Current Status: {row.current_status})"
        )
        for row in df.itertuples()
    }

    with st.form("status_update_form"):
        application_id = st.selectbox(
            "Select Application",
            options=df["application_id"].tolist(),
            format_func=lambda x: application_labels[x]
        )

        current_status = df.loc[
            df["application_id"] == application_id,
            "current_status"
        ].iloc[0]

        st.write(f"**Current Status:** {current_status}")

        new_status = st.selectbox(
            "New Status",
            options=status_options
        )

        update_date = st.date_input(
            "Date of Status Update",
            value=datetime.now().date()
        )

        notes = st.text_area(
            "Notes",
            placeholder="Enter details about this status update..."
        )

        submitted = st.form_submit_button("Update Status")

        if submitted:
            if new_status == current_status:
                st.warning(
                    "This application already has that status"
                )
            else:
                updated_at = datetime.combine(
                    update_date,
                    time.min,
                    tzinfo=timezone.utc
                )

                update_application_status(
                    application_id=application_id,
                    new_status=new_status,
                    notes=notes,
                    updated_at=updated_at
                )

                st.success(
                    f"Application status updated to {new_status}"
                )

                st.rerun()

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
    df["current_status"].isin(["Interview", "Final Round", "Offer"])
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

