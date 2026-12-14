
import streamlit as st
from graph import app
from report import generate_report

st.set_page_config(
    page_title="Talent Market Scout",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Talent Market Scout Agent")
st.write("Explore job market demand, salary trends and top skills.")

role = st.text_input("Enter Job Role", "Python Developer")
location = st.text_input("Enter Location", "Chennai")

if st.button("Analyze Job Market"):
    if role and location:
        with st.spinner("Searching and analyzing jobs..."):
            initial_state = {
                "role": role,
                "location": location,
                "seniority": None,
                "remote_type": None,
                "currency": "INR",
                "clarification_needed": False,
                "clarification_answers": None,
                "search_plan": None,
                "postings": [],
                "retry_count": 0,
                "analysis": None,
                "final_brief": None,
                "messages": [],
                "error": None
            }

            try:
                result = app.invoke(
                    initial_state,
                    {"configurable": {"thread_id": "streamlit-run"}}
                )

                analysis = result["analysis"]

                report = generate_report(
                    analysis, role, location
                )

                st.success("Analysis completed!")

                st.metric(
                    "Total Job Postings",
                    analysis["total_jobs"]
                )

                st.subheader("Top Skills in Demand")
                st.write(", ".join(analysis["top_skills"]))

                st.subheader("Salary Analysis (INR)")

                col1, col2, col3 = st.columns(3)

                average = analysis["average_salary"]
                minimum = analysis["minimum_salary"]
                maximum = analysis["maximum_salary"]

                col1.metric(
                    "Average Salary",
                    f"₹{average:,}" if average is not None else "N/A"
                )

                col2.metric(
                    "Minimum Salary",
                    f"₹{minimum:,}" if minimum is not None else "N/A"
                )

                col3.metric(
                    "Maximum Salary",
                    f"₹{maximum:,}" if maximum is not None else "N/A"
                )

                st.subheader("Hiring Outlook")
                st.write(report["hiring_outlook"])
                st.write(report["outlook_reason"])

                st.download_button(
                    "Download JSON Report",
                    open("market_report.json", "rb"),
                    file_name="market_report.json"
                )

                st.download_button(
                    "Download Markdown Report",
                    open("market_report.md", "rb"),
                    file_name="market_report.md"
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter both role and location.")
