from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command

from state import AgentState
from tools import search_jobs


def clarify_requirements(state: AgentState):
    role = state.get("role", "")
    location = state.get("location", "")

    if not role or not location:
        answers = interrupt({
            "question": "Please provide job role and location.",
            "missing_role": not bool(role),
            "missing_location": not bool(location)
        })

        return {
            "role": answers.get("role", role),
            "location": answers.get("location", location)
        }

    return {}


def fetch_jobs(state: AgentState):
    retry_count = state.get("retry_count", 0)
    role = state["role"]
    location = state["location"]

    # First search: requested location
    if retry_count == 0:
        search_location = location
    else:
        # Retry: broaden search to India
        search_location = "India"

    result = search_jobs.invoke({
        "role": role,
        "location": search_location,
        "results_count": 50
    })

    jobs = result.get("results", [])

    unique_jobs = []
    seen = set()

    for job in jobs:
        key = (
            (job.get("title") or "").lower().strip(),
            (job.get("company") or "").lower().strip(),
            (job.get("location") or "").lower().strip()
        )

        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)

    return {
        "postings": unique_jobs,
        "error": result.get("error"),
        "retry_count": retry_count
    }


def analyze_market(state: AgentState):
    jobs = state.get("postings", [])

    salaries = [
        job.get("salary_min")
        for job in jobs
        if job.get("salary_min") is not None
        and job.get("salary_min") > 0
    ]

    skills = {}

    skill_list = [
        "python", "java", "sql", "aws",
        "react", "machine learning"
    ]

    for job in jobs:
        description = (job.get("description") or "").lower()

        for skill in skill_list:
            if skill in description:
                skills[skill] = skills.get(skill, 0) + 1

    average_salary = (
        round(sum(salaries) / len(salaries))
        if salaries else None
    )

    minimum_salary = min(salaries) if salaries else None
    maximum_salary = max(salaries) if salaries else None

    analysis = {
        "total_jobs": len(jobs),
        "salary_values": salaries,
        "average_salary": average_salary,
        "minimum_salary": minimum_salary,
        "maximum_salary": maximum_salary,
        "top_skills": sorted(
            skills,
            key=skills.get,
            reverse=True
        )[:5]
    }

    return {"analysis": analysis}


def route_after_fetch(state: AgentState):
    jobs = state.get("postings", [])
    retry_count = state.get("retry_count", 0)

    if len(jobs) < 10 and retry_count < 2:
        return "retry"

    return "analyze"


def prepare_retry(state: AgentState):
    return {
        "retry_count": state.get("retry_count", 0) + 1
    }


def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("clarify", clarify_requirements)
    workflow.add_node("fetch", fetch_jobs)
    workflow.add_node("retry_prepare", prepare_retry)
    workflow.add_node("analyze", analyze_market)

    workflow.add_edge(START, "clarify")
    workflow.add_edge("clarify", "fetch")

    workflow.add_conditional_edges(
        "fetch",
        route_after_fetch,
        {
            "retry": "retry_prepare",
            "analyze": "analyze"
        }
    )

    workflow.add_edge("retry_prepare", "fetch")
    workflow.add_edge("analyze", END)

    memory = MemorySaver()

    return workflow.compile(checkpointer=memory)


app = build_graph()