
import os
import json
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
PORT = int(os.getenv("PORT", "5000"))

DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_FILE = DATA_DIR / "submissions.json"


def read_submissions():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_submissions(submissions):
    with open(DATA_FILE, "w") as file:
        json.dump(submissions, file, indent=4)


@app.route("/")
def home():
    return jsonify({
        "message": "Assignment Submission Portal Running"
    })


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}

    if not data.get("student"):
        return jsonify({"error": "Student name required"}), 400

    if not data.get("assignment"):
        return jsonify({"error": "Assignment required"}), 400

    submissions = read_submissions()

    new_submission = {
        "id": len(submissions) + 1,
        "student": data["student"],
        "assignment": data["assignment"]
    }

    submissions.append(new_submission)
    save_submissions(submissions)

    return jsonify(new_submission), 201


@app.route("/submissions")
def get_submissions():
    return jsonify(read_submissions())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
