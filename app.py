
import streamlit as st
from graph import app
from langgraph.types import Command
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

config = {
    "configurable": {
        "thread_id": "streamlit-run"
    }
}


def display_results(result, role, location):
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

    with open("market_report.json", "rb") as file:
        st.download_button(
            "Download JSON Report",
            file,
            file_name="market_report.json"
        )

    with open("market_report.md", "rb") as file:
        st.download_button(
            "Download Markdown Report",
            file,
            file_name="market_report.md"
        )


if st.button("Analyze Job Market"):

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
        with st.spinner("Searching and analyzing jobs..."):

            result = app.invoke(
                initial_state,
                config
            )

            if "__interrupt__" in result:
                st.session_state["awaiting_clarification"] = True
                st.info(
                    "More information is required. "
                    "Please confirm the job role and location, "
                    "then click Resume Analysis."
                )

            else:
                st.session_state["awaiting_clarification"] = False
                display_results(result, role, location)

    except Exception as e:
        st.error(f"Something went wrong: {e}")


if st.session_state.get("awaiting_clarification", False):

    st.subheader("Human-in-the-Loop Clarification")

    st.write("Please provide the missing information.")

    if st.button("Resume Analysis"):

        if role.strip() and location.strip():

            try:
                with st.spinner("Resuming analysis..."):

                    result = app.invoke(
                        Command(
                            resume={
                                "role": role,
                                "location": location
                            }
                        ),
                        config
                    )

                    st.session_state["awaiting_clarification"] = False

                    display_results(result, role, location)

            except Exception as e:
                st.error(f"Something went wrong: {e}")

        else:
            st.warning("Please enter both job role and location.")
