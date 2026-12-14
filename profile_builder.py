
import json
import re
from resume_parser import extract_resume_text
from ollama_service import generate_resume_profile


SECTION_NAMES = {
    "education": ["education", "academic details"],
    "skills": ["skills", "technical skills"],
    "projects": ["projects", "personal projects"],
    "experience": ["experience", "work experience", "internships"],
    "certifications": ["certifications", "certificates"],
    "achievements": ["achievements", "leadership & achievements"]
}


def extract_sections(text):
    sections = {name: [] for name in SECTION_NAMES}
    current_section = None

    for line in text.splitlines():
        cleaned = line.strip()

        if not cleaned:
            continue

        heading = cleaned.lower().strip(": ")

        matched = None
        for section, headings in SECTION_NAMES.items():
            if heading in headings:
                matched = section
                break

        if matched:
            current_section = matched
            continue

        # Stop collecting if a new section heading is encountered.
        if current_section:
            sections[current_section].append(cleaned)

    return {
        name: "\n".join(lines)
        for name, lines in sections.items()
    }


def build_profile(file_path):
    resume_text = extract_resume_text(file_path)

    if not resume_text:
        raise ValueError("No text extracted from PDF.")

    sections = extract_sections(resume_text)

    profile = generate_resume_profile(
        json.dumps(sections, ensure_ascii=False)
    )

    # Name is taken from the first non-empty line.
    for line in resume_text.splitlines():
        cleaned = line.strip()
        if cleaned:
            profile["name"] = cleaned
            break

    # Never allow an education date to become an internship date.
    education_dates = {
        item.get("date", "").strip()
        for item in profile.get("education", [])
        if isinstance(item, dict) and item.get("date")
    }

    for job in profile.get("experience", []):
        if isinstance(job, dict):
            if job.get("date", "").strip() in education_dates:
                job["date"] = ""

            if "[Month Year" in job.get("date", ""):
                job["date"] = ""

    return profile


if __name__ == "__main__":
    file_path = input("Enter resume PDF path: ")

    try:
        profile = build_profile(file_path)
        print("\nGenerated Resume Profile:\n")
        print(json.dumps(profile, indent=4, ensure_ascii=False))

    except Exception as error:
        print("Error:", error)
