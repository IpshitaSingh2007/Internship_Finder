
import json
import tempfile
from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.utils import secure_filename

from tinyfish_agent import find_internships
from profile_builder import build_profile
from profile_store import save_approved_profile, get_approved_profile
from matcher import find_matches

app = Flask(__name__)
CORS(app)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

DATA_FILE = Path("data/internships.json")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Internship Finder!",
        "status": "success"
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "Internship Finder API"
    })


@app.route("/api/internships", methods=["GET"])
def get_internships():
    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    return jsonify(data)


@app.route("/api/refresh", methods=["POST"])
def refresh_internships():
    try:
        results = find_internships()

        with open(DATA_FILE, "w") as file:
            json.dump(results, file, indent=4)

        return jsonify({
            "status": "success",
            "message": "Internships refreshed",
            "data": results
        })

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Could not refresh internships."
        }), 500


@app.route("/api/profile/preview", methods=["POST"])
def preview_profile():

    if "resume" not in request.files:
        return jsonify({
            "status": "error",
            "message": "Please upload a resume PDF."
        }), 400

    resume = request.files["resume"]

    if not resume.filename:
        return jsonify({
            "status": "error",
            "message": "No file selected."
        }), 400

    filename = secure_filename(resume.filename)

    if not filename.lower().endswith(".pdf"):
        return jsonify({
            "status": "error",
            "message": "Only PDF files are accepted."
        }), 400

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            delete=False
        ) as temp_file:
            temp_path = Path(temp_file.name)
            resume.save(temp_path)

        profile = build_profile(str(temp_path))

        return jsonify({
            "status": "success",
            "message": "Resume profile generated. Please review it.",
            "profile": profile
        })

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Could not process this resume. Please try another PDF."
        }), 500

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "status": "error",
        "message": "Resume must be smaller than 10 MB."
    }), 413


@app.route("/api/profile/save", methods=["POST"])
def save_profile():

    data = request.get_json(silent=True)

    if not data or not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid request body."
        }), 400

    if data.get("approved") is not True:
        return jsonify({
            "status": "error",
            "message": "User approval is required."
        }), 400

    profile = data.get("profile")

    try:
        saved = save_approved_profile(profile)

        return jsonify({
            "status": "success",
            "message": "Profile approved and saved.",
            "profile_id": saved["profile_id"],
            "approved": True
        }), 201

    except ValueError as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Could not save profile."
        }), 500


@app.route("/api/profile/<profile_id>", methods=["GET"])
def retrieve_profile(profile_id):

    saved = get_approved_profile(profile_id)

    if not saved:
        return jsonify({
            "status": "error",
            "message": "Profile not found."
        }), 404

    return jsonify({
        "status": "success",
        "data": saved
    })
@app.route("/api/matches/<profile_id>", methods=["GET"])
def get_matches(profile_id):
    try:
        matches = find_matches(profile_id)

        return jsonify({
            "status": "success",
            "count": len(matches),
            "matches": matches
        })

    except ValueError as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 404

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Could not generate internship matches."
        }), 500

if __name__ == "__main__":
    app.run(debug=True, port=5001)
