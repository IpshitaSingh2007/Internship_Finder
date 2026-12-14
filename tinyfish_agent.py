
import json
from dotenv import load_dotenv
from tinyfish import TinyFish, RunStatus

load_dotenv()

client = TinyFish()

def find_internships():
    goal = """
    Visit the publicly accessible Internshala internship listings page.
    Find up to 2 currently visible software or web development internships
    suitable for college students.

    Extract the title, company, location, required skills, duration,
    stipend and application link.

    Use only information visible on the website.
    Return an empty string for unavailable fields.
    Do not log in, bypass access restrictions or submit applications.
    """

    output_schema = {
        "type": "object",
        "properties": {
            "internships": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "company": {"type": "string"},
                        "location": {"type": "string"},
                        "skills": {"type": "string"},
                        "duration": {"type": "string"},
                        "stipend": {"type": "string"},
                        "application_link": {"type": "string"}
                    },
                    "required": [
                        "title",
                        "company",
                        "location",
                        "skills",
                        "duration",
                        "stipend",
                        "application_link"
                    ]
                }
            }
        },
        "required": ["internships"]
    }

    response = client.agent.run(
        url="https://internshala.com/internships/",
        goal=goal,
        output_schema=output_schema
    )

    if response.status == RunStatus.COMPLETED:
        return response.result

    raise RuntimeError(f"TinyFish agent failed: {response.status}")


if __name__ == "__main__":
    results = find_internships()
    print(json.dumps(results, indent=4))
