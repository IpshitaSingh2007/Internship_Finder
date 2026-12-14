
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone

PROFILE_FILE = Path("data/profiles.json")


def load_profiles():
    PROFILE_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not PROFILE_FILE.exists():
        return {}

    with open(PROFILE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_profiles(profiles):
    PROFILE_FILE.parent.mkdir(parents=True, exist_ok=True)

    temp_file = PROFILE_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(profiles, file, indent=4, ensure_ascii=False)

    temp_file.replace(PROFILE_FILE)


def save_approved_profile(profile):
    if not isinstance(profile, dict):
        raise ValueError("Profile must be a JSON object.")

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
            raise ValueError(f"Missing profile field: {field}")

    if not isinstance(profile["name"], str) or not profile["name"].strip():
        raise ValueError("Profile name is required.")

    for field in required_fields[1:]:
        if not isinstance(profile[field], list):
            raise ValueError(f"{field} must be a list.")

    profile_id = str(uuid.uuid4())

    saved_profile = {
        "profile_id": profile_id,
        "approved": True,
        "approved_at": datetime.now(timezone.utc).isoformat(),
        "profile": profile
    }

    profiles = load_profiles()
    profiles[profile_id] = saved_profile
    save_profiles(profiles)

    return saved_profile


def get_approved_profile(profile_id):
    profiles = load_profiles()
    return profiles.get(profile_id)
