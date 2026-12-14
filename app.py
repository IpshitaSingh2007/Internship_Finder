
import json
from pathlib import Path
from flask import Flask, jsonify
from flask_cors import CORS
from tinyfish_agent import find_internships

app = Flask(__name__)
CORS(app)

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

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
