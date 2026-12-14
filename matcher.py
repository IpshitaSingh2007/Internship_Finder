
import json
import re
from pathlib import Path

from profile_store import get_approved_profile

DATA_FILE = Path("data/internships.json")


def normalize(value):
    """Convert text into a consistent searchable format."""
    return re.sub(r"\s+", " ", str(value).lower()).strip()


def to_list(value):
    """Convert a string or list into a clean list of strings."""
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]

    if isinstance(value, str):
        return [
            item.strip()
            for item in re.split(r"[,;\n]", value)
            if item.strip()
        ]

    return []


def load_internships():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Support both {"internships": [...]} and [...] formats.
    if isinstance(data, dict):
        return data.get("internships", [])

    if isinstance(data, list):
        return data

    return []


def phrase_matches(phrase, text):
    """Check for a whole phrase rather than accidental substrings."""
    phrase = normalize(phrase)
    text = normalize(text)

    if not phrase or not text:
        return False

    pattern = r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])"

    return bool(re.search(pattern, text))


def get_profile_information(profile):
    profile_skills = to_list(profile.get("skills", []))

    # Include technologies explicitly associated with projects.
    project_technologies = []

    for project in profile.get("projects", []):
        if isinstance(project, dict):
            project_technologies.extend(
                to_list(project.get("technologies", []))
            )

    searchable_skills = list(dict.fromkeys(
        profile_skills + project_technologies
    ))

    domains = to_list(profile.get("domains", []))

    # Build additional context from projects and experience.
    context = []

    for project in profile.get("projects", []):
        if isinstance(project, dict):
            context.append(project.get("title", ""))
            context.append(project.get("description", ""))

    for experience in profile.get("experience", []):
        if isinstance(experience, dict):
            context.append(experience.get("title", ""))
            context.append(experience.get("company", ""))
            context.extend(
                to_list(experience.get("responsibilities", []))
            )

    return searchable_skills, domains, " ".join(context)


def calculate_match(profile, internship):
    skills, domains, experience_context = get_profile_information(profile)

    internship_skills = to_list(internship.get("skills", ""))

    title = str(internship.get("title", ""))
    listing_text = normalize(
        title + " " +
        " ".join(internship_skills) + " " +
        experience_context
    )

    matching_skills = []
    missing_skills = []

    for skill in internship_skills:
        if any(
            phrase_matches(skill, user_skill)
            or phrase_matches(skill, " ".join(skills))
            for user_skill in skills
        ):
            matching_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Skill coverage: 75% of the total score.
    if internship_skills:
        skill_score = (
            len(matching_skills) / len(internship_skills)
        ) * 75
    else:
        skill_score = 0

    # Domain relevance: 25% of the total score.
    matching_domains = [
        domain for domain in domains
        if phrase_matches(domain, listing_text)
    ]

    domain_score = 25 if matching_domains else 0

    score = round(skill_score + domain_score)

    reasons = []

    if matching_skills:
        reasons.append(
            "Matching skills: " + ", ".join(matching_skills)
        )

    if matching_domains:
        reasons.append(
            "Relevant domains: " + ", ".join(matching_domains)
        )

    if missing_skills:
        reasons.append(
            "Skills not found in your profile: "
            + ", ".join(missing_skills)
        )

    if not internship_skills:
        reasons.append(
            "Internship skill requirements are not available."
        )

    return {
        "title": internship.get("title", ""),
        "company": internship.get("company", ""),
        "location": internship.get("location", ""),
        "skills": internship_skills,
        "duration": internship.get("duration", ""),
        "stipend": internship.get("stipend", ""),
        "application_link": internship.get("application_link", ""),
        "match_score": score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "matching_domains": matching_domains,
        "reasons": reasons
    }


def find_matches(profile_id):
    saved = get_approved_profile(profile_id)

    if not saved:
        raise ValueError("Approved profile not found.")

    if saved.get("approved") is not True:
        raise ValueError("Profile has not been approved.")

    profile = saved.get("profile", {})
    internships = load_internships()

    results = [
        calculate_match(profile, internship)
        for internship in internships
        if isinstance(internship, dict)
    ]

    results.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return results
