"""
Afifa Anjum - Portfolio website
Run with:  python app.py   then open http://127.0.0.1:5000
"""
import csv
import re
from datetime import datetime
from pathlib import Path

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

MESSAGES_FILE = Path(__file__).parent / "messages.csv"
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# ---------------------------------------------------------------
# Your details: edit these and the page updates automatically.
# ---------------------------------------------------------------
PROFILE = {
    "name": "Afifa Anjum",
    "title": "B.Tech Computer Science & Engineering Student",
    "college": "Shadan Women's College of Engineering and Technology",
    "tagline": "I build practical tools with Python and Flask, and I love turning ideas into working software.",
    "about": (
        "I'm a 3rd-year B.Tech Computer Science & Engineering student at Shadan "
        "Women's College of Engineering and Technology. I enjoy backend development "
        "with Python and Flask, working with data, and building tools that solve "
        "real problems, like an AI resume analyzer. Outside of coding, I love "
        "creating imaginary stories, solving puzzles and exploring mysteries, and "
        "I'm deeply interested in psychology and how people think."
    ),
    "interests": ["Creating imaginary stories", "Puzzles", "Mysteries", "Psychology"],
    "email": "your.email@example.com",
    "github": "https://github.com/your-username",
    "linkedin": "https://www.linkedin.com/in/your-profile",
    "resume": "/static/resume.pdf",
}

PROJECTS = [
    {
        "name": "ResumeForge AI",
        "description": (
            "An AI resume analyzer and job matcher. I built the backend with Python "
            "and Flask, created an API that analyzes uploaded resumes, used PyMuPDF to "
            "parse PDF resumes and extract skills, and compared them with job "
            "descriptions to calculate a resume match percentage."
        ),
        "tech": ["Python", "Flask", "REST API", "PyMuPDF", "Git", "GitHub"],
        "code": "https://github.com/your-username/resumeforge-ai",
        "demo": "",
    },
    {
        "name": "Hufino",
        "description": (
            "A website concept for a coffee and novel store. Designed with HTML and "
            "CSS, focusing on the coffee-and-books theme while exploring website "
            "layout design and user experience."
        ),
        "tech": ["HTML", "CSS", "UI/UX"],
        "code": "https://github.com/your-username/hufino",
        "demo": "",
    },
]

SKILLS = {
    "Programming": ["Python", "SQL (learning)"],
    "Web Development": ["HTML", "CSS"],
    "Backend": ["Flask", "Django (basic exposure)"],
    "Data Analysis": ["Excel", "Pandas"],
    "Tools": ["VS Code", "Jupyter Notebook", "Git", "GitHub"],
}

EDUCATION = [
    {
        "degree": "B.Tech, Computer Science & Engineering",
        "place": "Shadan Women's College of Engineering and Technology",
        "years": "Pursuing",
        "detail": "3rd year",
    },
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        profile=PROFILE,
        projects=PROJECTS,
        skills=SKILLS,
        education=EDUCATION,
        year=datetime.now().year,
    )


@app.route("/contact", methods=["POST"])
def contact():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    message = str(data.get("message", "")).strip()

    if not name or not email or not message:
        return jsonify(ok=False, error="Please fill in every field."), 400
    if not EMAIL_PATTERN.match(email):
        return jsonify(ok=False, error="Please enter a valid email address."), 400
    if len(message) > 2000:
        return jsonify(ok=False, error="Message is too long (max 2000 characters)."), 400

    new_file = not MESSAGES_FILE.exists()
    with MESSAGES_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["time", "name", "email", "message"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), name, email, message])

    return jsonify(ok=True, message=f"Thanks {name}! I'll get back to you soon.")


if __name__ == "__main__":
    app.run(debug=True)