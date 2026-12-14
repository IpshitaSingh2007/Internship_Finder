
import json
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def ask_ollama(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0
            }
        },
        timeout=240
    )

    response.raise_for_status()

    result = response.json().get("response", "")

    if not result:
        raise ValueError("Ollama returned an empty response.")

    return json.loads(result)


def generate_resume_profile(resume_sections):

    if not resume_sections or not resume_sections.strip():
        raise ValueError("Resume sections are empty.")

    prompt = f"""
You are an accurate resume information extraction assistant.

The input contains text separated into resume sections.
Extract information only from the supplied text.

STRICT RULES:

GENERAL:
1. Never invent or assume information.
2. Do not transfer dates between sections.
3. Do not create placeholder text.
4. Missing information must be an empty string or empty list.
5. Preserve important details from the resume.
6. Do not add information that is not explicitly supported.

NAME:
Extract the person's actual name from the resume sections if present.
Otherwise return an empty string.

EDUCATION:
Preserve degree, institution, location and dates accurately.
Do not confuse education dates with experience dates.

SKILLS:
1. Keep skills as concise, individual technical skill names.
2. Remove implementation characteristics and generic qualities.
3. Remove category headings such as "Frameworks & Web".
4. Preserve genuine programming languages, frameworks, tools,
   libraries, databases and technical concepts.
5. Do not invent skills from project descriptions.

PROJECTS:
1. Preserve each project's actual title and description.
2. Keep descriptions meaningful and concise.
3. For every project, include ONLY technologies explicitly
   associated with that specific project in the resume.
4. Never copy technologies from the general skills section
   or another project.
5. Do not infer technologies from a project description.
6. If technologies are not explicitly associated with a project,
   return an empty list.

EXPERIENCE:
1. Preserve job title, company and location.
2. Preserve dates only when explicitly stated for that experience.
3. Never use education dates as experience dates.
4. Never generate placeholder dates.
5. Preserve meaningful responsibilities.
6. Do not shorten important technical contributions excessively.

CERTIFICATIONS:
Include only certifications explicitly listed in the resume.
Do not treat projects or achievements as certifications.

ACHIEVEMENTS:
1. Preserve awards, rankings and outcomes explicitly stated.
2. Do not omit the word Winner when the resume identifies
   an achievement as a win.
3. Preserve leadership roles and meaningful contributions.
4. Do not reduce achievements to vague words.

DOMAINS:
1. Include only domains strongly supported by the resume.
2. Use a maximum of 5 relevant domains.
3. Do not include a domain merely because it is listed as an example.
4. Avoid redundant domains.
5. Do not assume expertise from a single keyword.

Return valid JSON using exactly this structure:

{{
    "name": "",
    "education": [
        {{
            "title": "",
            "institution": "",
            "location": "",
            "date": ""
        }}
    ],
    "skills": [],
    "projects": [
        {{
            "title": "",
            "description": "",
            "technologies": []
        }}
    ],
    "experience": [
        {{
            "title": "",
            "company": "",
            "location": "",
            "date": "",
            "responsibilities": []
        }}
    ],
    "certifications": [],
    "achievements": [
        {{
            "title": "",
            "description": ""
        }}
    ],
    "domains": []
}}

RESUME SECTIONS:
{resume_sections}
"""

    profile = ask_ollama(prompt)

    required_fields = [
        "name",
        "education",
        "skills",
        "projects",
        "experience",
        "certifications",
        "achievements",
        "domains"
    ]

    for field in required_fields:
        if field not in profile:
            raise ValueError(
                f"Missing field in Ollama response: {field}"
            )

    # Ensure all list fields have the correct type.
    list_fields = [
        "education",
        "skills",
        "projects",
        "experience",
        "certifications",
        "achievements",
        "domains"
    ]

    for field in list_fields:
        if not isinstance(profile[field], list):
            profile[field] = []

    # Clean experience dates.
    for job in profile["experience"]:
        if not isinstance(job, dict):
            continue

        date = str(job.get("date", "")).strip().lower()

        if (
            not date
            or "month year" in date
            or "[" in date
            or "]" in date
        ):
            job["date"] = ""

    # Remove duplicate skills while preserving order.
    cleaned_skills = []
    seen_skills = set()

    for skill in profile["skills"]:
        if not isinstance(skill, str):
            continue

        skill = skill.strip()

        if skill and skill.lower() not in seen_skills:
            cleaned_skills.append(skill)
            seen_skills.add(skill.lower())

    profile["skills"] = cleaned_skills

    # Remove duplicate domains while preserving order.
    cleaned_domains = []
    seen_domains = set()

    for domain in profile["domains"]:
        if not isinstance(domain, str):
            continue

        domain = domain.strip()

        if domain and domain.lower() not in seen_domains:
            cleaned_domains.append(domain)
            seen_domains.add(domain.lower())

    profile["domains"] = cleaned_domains[:5]

    return profile


if __name__ == "__main__":

    sample_sections = {
        "education": "B.Tech Computer Science, Example University, 2024-2028",
        "skills": "Python, Flask, MySQL, HTML, CSS",
        "projects": (
            "Internship Finder - Built a Flask application "
            "for internship discovery."
        ),
        "experience": "Software Intern at Example Company.",
        "certifications": "",
        "achievements": "Winner of a college hackathon."
    }

    try:
        result = generate_resume_profile(
            json.dumps(sample_sections, ensure_ascii=False)
        )

        print("\nGenerated Resume Profile:\n")
        print(json.dumps(result, indent=4, ensure_ascii=False))

    except (
        ValueError,
        requests.RequestException,
        json.JSONDecodeError
    ) as error:
        print("Error:", error)
