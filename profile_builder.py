
import re
import json
from resume_parser import extract_resume_text

def build_profile(resume_text):

    profile = {
        "name": "",
        "email": "",
        "phone": "",
        "education": [],
        "skills": [],
        "projects": [],
        "experience": [],
        "certifications": [],
        "achievements": [],
        "workshops": [],
        "publications": []
    }

    email = re.search(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        resume_text
    )

    phone = re.search(
        r'\+?\d[\d\s-]{8,14}\d',
        resume_text
    )

    if email:
        profile["email"] = email.group()

    if phone:
        profile["phone"] = phone.group().strip()

    sections = {
        "education": ["education", "academic details"],
        "skills": ["skills", "technical skills"],
        "projects": ["projects", "personal projects"],
        "experience": ["experience", "work experience", "internships"],
        "certifications": ["certifications", "certificates"],
        "achievements": ["achievements", "leadership & achievements"],
        "workshops": ["workshops & training", "workshops"],
        "publications": ["publications", "research publications"]
    }

    current_section = None

    for line in resume_text.splitlines():

        cleaned = line.strip()

        if not cleaned:
            continue

        heading = cleaned.lower().strip(": ")

        matched_section = None

        for section, keywords in sections.items():
            if heading in keywords:
                matched_section = section
                break

        if matched_section:
            current_section = matched_section
            continue

        if current_section:
            profile[current_section].append(cleaned)

    lines = resume_text.splitlines()

    for line in lines:
        cleaned = line.strip()

        if cleaned and not cleaned.startswith(("•", "-", "◦")):
            profile["name"] = cleaned
            break

    return profile


if __name__ == "__main__":

    file_path = input("Enter resume PDF path: ")

    resume_text = extract_resume_text(file_path)

    profile = build_profile(resume_text)

    print(json.dumps(profile, indent=4, ensure_ascii=False))
