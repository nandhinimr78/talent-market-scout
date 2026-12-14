
import json
from pathlib import Path

from models import MarketBrief, MarketInsight


def generate_report(analysis, role, location):
    total_jobs = analysis.get("total_jobs", 0)
    top_skills = analysis.get("top_skills", [])
    average_salary = analysis.get("average_salary")

    minimum_salary = analysis.get("minimum_salary")
    maximum_salary = analysis.get("maximum_salary")

    if minimum_salary is not None and maximum_salary is not None:
        salary_band = f"₹{minimum_salary:,.0f} - ₹{maximum_salary:,.0f}"
    else:
        salary_band = "Salary data unavailable"

    if total_jobs >= 30:
        outlook = "Favourable"
    elif total_jobs >= 10:
        outlook = "Competitive"
    else:
        outlook = "Hard to fill"

    insights = [
        MarketInsight(
            finding=f"{total_jobs} job postings found",
            confidence="High" if total_jobs >= 10 else "Low",
            postings_count=total_jobs,
            reason="Based on the retrieved Adzuna job postings."
        )
    ]

    brief = MarketBrief(
        summary=f"Found {total_jobs} job postings for {role} in {location}.",
        insights=insights,
        recommended_title=role,
        salary_band=salary_band,
        average_salary=average_salary,
        top_skills=top_skills,
        hiring_outlook=outlook,
        outlook_reason=f"The search returned {total_jobs} job postings.",
        run_notes=[
            "Data retrieved using Adzuna Jobs API.",
            "Duplicate job postings were removed.",
            "Salary analysis uses available minimum salary values."
        ]
    )

    report = {
        "job_role": role,
        "location": location,
        **brief.model_dump()
    }

    Path("market_report.json").write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    markdown = f"""# Talent Market Scout Report

## Search Details
- **Role:** {role}
- **Location:** {location}

## Market Summary
{brief.summary}

- **Total Jobs:** {total_jobs}
- **Average Salary:** {"₹{:,.0f}".format(average_salary) if average_salary is not None else "Unavailable"}
- **Salary Band:** {salary_band}

## Top Skills
{chr(10).join('- ' + skill for skill in top_skills)}

## Hiring Outlook
- **Outlook:** {brief.hiring_outlook}
- **Reason:** {brief.outlook_reason}

## Insights
{chr(10).join('- ' + item.finding + ' (' + item.confidence + ' confidence)' for item in brief.insights)}

## Run Notes
{chr(10).join('- ' + note for note in brief.run_notes)}
"""

    Path("market_report.md").write_text(
        markdown,
        encoding="utf-8"
    )

    return report
