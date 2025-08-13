from datetime import datetime
from dataclasses import dataclass
from typing import List

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@dataclass
class LogEntry:
    date: str
    part: str
    weight: float
    reps: int

@dataclass
class Profile:
    goal: str = ""
    status: str = ""

logs: List[LogEntry] = []
profile = Profile()

@app.route("/")
def home():
    return render_template("home.html", title="ホーム")

@app.route("/log/", methods=["GET", "POST"])
def log():
    if request.method == "POST":
        part = request.form["part"]
        weight = float(request.form["weight"])
        reps = int(request.form["reps"])
        logs.append(LogEntry(datetime.now().strftime("%Y-%m-%d"), part, weight, reps))
        return redirect(url_for("log"))
    return render_template("log.html", title="ログ", entries=logs)

@app.route("/progress/")
def progress():
    return render_template("progress.html", title="進捗", entries=logs)

@app.route("/community/")
def community():
    return render_template("community.html", title="コミュニティ")

@app.route("/profile/", methods=["GET", "POST"])
def profile_page():
    if request.method == "POST":
        profile.goal = request.form.get("goal", profile.goal)
        profile.status = request.form.get("status", profile.status)
        return redirect(url_for("profile_page"))
    return render_template("profile.html", title="プロフィール", profile=profile)

if __name__ == "__main__":
    app.run(debug=True)
