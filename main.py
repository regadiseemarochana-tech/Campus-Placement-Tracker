
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# Create Database Tables

def create_table():
    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dsa_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            problem_name TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS aptitude_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            questions INTEGER NOT NULL,
            difficulty TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS job_applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL,
            date_applied TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interview_tracker (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            interview_date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


create_table()


# Dashboard Data and Progress Calculations

def get_dashboard_data():
    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM dsa_progress")
    dsa_problems = cursor.fetchall()

    cursor.execute("SELECT * FROM aptitude_progress")
    aptitude_problems = cursor.fetchall()

    cursor.execute("SELECT * FROM job_applications")
    job_applications = cursor.fetchall()

    cursor.execute("SELECT * FROM interview_tracker")
    interview_records = cursor.fetchall()

    conn.close()

    # Total Counts

    total_dsa = len(dsa_problems)
    total_aptitude = len(aptitude_problems)
    total_jobs = len(job_applications)
    total_interviews = len(interview_records)

    # DSA Progress

    completed_dsa = sum(
        1 for p in dsa_problems if p[4] == "Completed"
    )

    dsa_percentage = round(
        completed_dsa / total_dsa * 100
    ) if total_dsa else 0

    # Aptitude Progress

    completed_aptitude = sum(
        1 for p in aptitude_problems if p[4] == "Completed"
    )

    aptitude_percentage = round(
        completed_aptitude / total_aptitude * 100
    ) if total_aptitude else 0

    # Job Application Progress

    selected_jobs = sum(
        1 for j in job_applications if j[3] == "Selected"
    )

    job_percentage = round(
        selected_jobs / total_jobs * 100
    ) if total_jobs else 0

    # Interview Progress

    completed_interviews = sum(
        1 for i in interview_records
        if i[4] in ("Completed", "Selected")
    )

    interview_percentage = round(
        completed_interviews / total_interviews * 100
    ) if total_interviews else 0

    return {
        "dsa_problems": dsa_problems,
        "aptitude_problems": aptitude_problems,
        "job_applications": job_applications,
        "interview_records": interview_records,
        "total_dsa": total_dsa,
        "total_aptitude": total_aptitude,
        "total_jobs": total_jobs,
        "total_interviews": total_interviews,
        "dsa_percentage": dsa_percentage,
        "aptitude_percentage": aptitude_percentage,
        "job_percentage": job_percentage,
        "interview_percentage": interview_percentage
    }


# Add DSA Problem

@app.route("/add_dsa", methods=["POST"])
def add_dsa():
    topic = request.form["topic"]
    problem = request.form["problem"]
    difficulty = request.form["difficulty"]
    status = request.form["status"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO dsa_progress (topic, problem_name, difficulty, status) VALUES (?, ?, ?, ?)",
        (topic, problem, difficulty, status)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Delete DSA Problem

@app.route("/delete_dsa/<int:problem_id>", methods=["POST"])
def delete_dsa(problem_id):
    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM dsa_progress WHERE id = ?",
        (problem_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Update DSA Status

@app.route("/update_dsa/<int:problem_id>", methods=["POST"])
def update_dsa(problem_id):
    status = request.form["status"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE dsa_progress SET status = ? WHERE id = ?",
        (status, problem_id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Search DSA Problem

@app.route("/search_dsa", methods=["POST"])
def search_dsa():
    search_name = request.form["search_name"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM dsa_progress WHERE problem_name LIKE ?",
        ("%" + search_name + "%",)
    )

    results = cursor.fetchall()
    conn.close()

    dashboard_data = get_dashboard_data()
    dashboard_data["dsa_problems"] = results

    return render_template("index.html", **dashboard_data)


# Add Aptitude Progress

@app.route("/add_aptitude", methods=["POST"])
def add_aptitude():
    topic = request.form["topic"]
    questions = request.form["questions"]
    difficulty = request.form["difficulty"]
    status = request.form["status"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO aptitude_progress (topic, questions, difficulty, status) VALUES (?, ?, ?, ?)",
        (topic, questions, difficulty, status)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Update Aptitude Status

@app.route("/update_aptitude/<int:aptitude_id>", methods=["POST"])
def update_aptitude(aptitude_id):
    status = request.form["status"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE aptitude_progress SET status = ? WHERE id = ?",
        (status, aptitude_id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Delete Aptitude

@app.route("/delete_aptitude/<int:aptitude_id>", methods=["POST"])
def delete_aptitude(aptitude_id):
    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM aptitude_progress WHERE id = ?",
        (aptitude_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Add Job Application

@app.route("/add_job", methods=["POST"])
def add_job():
    company = request.form["company"]
    role = request.form["role"]
    status = request.form["status"]
    date_applied = request.form["date_applied"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO job_applications (company, role, status, date_applied) VALUES (?, ?, ?, ?)",
        (company, role, status, date_applied)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Update Job Status

@app.route("/update_job/<int:job_id>", methods=["POST"])
def update_job(job_id):
    status = request.form["status"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE job_applications SET status = ? WHERE id = ?",
        (status, job_id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Delete Job Application

@app.route("/delete_job/<int:job_id>", methods=["POST"])
def delete_job(job_id):
    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM job_applications WHERE id = ?",
        (job_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Add Interview

@app.route("/add_interview", methods=["POST"])
def add_interview():
    company = request.form["company"]
    role = request.form["role"]
    interview_date = request.form["interview_date"]
    status = request.form["status"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO interview_tracker (company, role, interview_date, status) VALUES (?, ?, ?, ?)",
        (company, role, interview_date, status)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Update Interview Status

@app.route("/update_interview/<int:interview_id>", methods=["POST"])
def update_interview(interview_id):
    status = request.form["status"]

    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE interview_tracker SET status = ? WHERE id = ?",
        (status, interview_id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Delete Interview

@app.route("/delete_interview/<int:interview_id>", methods=["POST"])
def delete_interview(interview_id):
    conn = sqlite3.connect("placement.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM interview_tracker WHERE id = ?",
        (interview_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Home Page

@app.route("/")
def home():
    dashboard_data = get_dashboard_data()

    return render_template(
        "index.html",
        **dashboard_data
    )


if __name__ == "__main__":
    app.run(debug=True)
