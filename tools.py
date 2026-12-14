
import os
import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()


@tool
def search_jobs(role: str, location: str, results_count: int = 20) -> dict:
    """Search real job postings using the Adzuna Jobs API."""

    app_id = os.getenv("ADZUNA_APP_ID")
    app_key = os.getenv("ADZUNA_APP_KEY")

    if not app_id or not app_key:
        return {
            "error": "Adzuna API credentials are missing.",
            "results": []
        }

    url = "https://api.adzuna.com/v1/api/jobs/in/search/1"

    params = {
        "app_id": app_id,
        "app_key": app_key,
        "results_per_page": min(results_count, 50),
        "what": role,
        "where": location,
        "content-type": "application/json"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )
        response.raise_for_status()

        data = response.json()
        jobs = []

        for job in data.get("results", []):
            jobs.append({
                "title": job.get("title"),
                "company": job.get("company", {}).get("display_name"),
                "location": job.get("location", {}).get("display_name"),
                "salary_min": job.get("salary_min"),
                "salary_max": job.get("salary_max"),
                "created": job.get("created"),
                "description": job.get("description"),
                "url": job.get("redirect_url")
            })

        return {
            "total_available": data.get("count", len(jobs)),
            "results": jobs
        }

    except requests.exceptions.RequestException as error:
        return {
            "error": str(error),
            "results": []
        }
