
# Talent Market Scout Agent

An AI-powered job market research tool built using Python, LangGraph, LangChain, and the Adzuna Jobs API.

## Features

- Search real job postings using Adzuna API.
- Remove duplicate job postings.
- Broaden job searches when fewer results are found.
- Analyze job demand and salary information.
- Identify top in-demand technical skills.
- Generate structured reports using Pydantic.
- Export reports in JSON and Markdown formats.
- Simple Streamlit user interface.

## Technologies Used

- Python
- LangGraph
- LangChain
- Pydantic
- Streamlit
- Adzuna Jobs API

## Project Structure

```text
talent-market-scout/
│
├── app.py
├── graph.py
├── state.py
├── tools.py
├── models.py
├── report.py
├── .env.example
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd talent-market-scout
```

2. Create a virtual environment.

```bash
python -m venv venv
```

3. Activate the environment.

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

4. Install dependencies.

```bash
pip install langgraph langchain langchain-google-genai pydantic python-dotenv requests streamlit
```

5. Create a `.env` file using `.env.example` and add your Adzuna API credentials.

## Run the Application

```bash
streamlit run app.py
```

## Reports

The application generates:

- `market_report.json`
- `market_report.md`

## API

Job postings are retrieved using the Adzuna Jobs API.

## Author

Nandhini Rajkumar
