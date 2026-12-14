
# Talent Market Scout Agent – Architecture

## 1. Overview
Talent Market Scout is a job market research agent that retrieves real job postings, analyzes market demand, identifies important skills, and generates structured reports.

## 2. Architecture Flow

```text
User Input
    |
    v
Clarification Node
    |
    v
Job Search Node
    |
    v
Adzuna Jobs API
    |
    v
Deduplication
    |
    v
Retry Decision
    |
    v
Market Analysis
    |
    v
Pydantic Structured Brief
    |
    v
JSON and Markdown Reports
    |
    v
Streamlit Interface
```

## 3. Main Components

- **app.py:** Provides the Streamlit user interface.
- **state.py:** Defines the typed agent state.
- **tools.py:** Connects to the Adzuna API using a LangChain tool.
- **graph.py:** Controls workflow using LangGraph StateGraph, nodes, and conditional edges.
- **models.py:** Defines structured Pydantic output models.
- **report.py:** Generates JSON and Markdown reports.

## 4. Workflow

1. The user enters a job role and location.
2. The clarification node checks whether required details are available.
3. The search node retrieves job postings from Adzuna.
4. Duplicate postings are removed.
5. If fewer than 10 jobs are found, the workflow broadens the search to India, with a maximum of two retries.
6. The analysis node calculates salary statistics and identifies frequently requested skills.
7. Pydantic validates the structured market brief.
8. Reports are generated in JSON and Markdown formats.

## 5. Error Handling

- API request errors are captured.
- Missing salary information is handled.
- Duplicate postings are filtered.
- Search retries are limited to two attempts.

## 6. Technologies

Python, LangGraph, LangChain, Pydantic, Streamlit, and Adzuna Jobs API.
