from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-secret-key"

jobs = [
    {
        "id": 1,
        "title": "Python Developer",
        "department": "Engineering",
        "location": "Bengaluru",
        "type": "Full Time",
        "skills": ["Python", "Flask", "MySQL", "REST API"],
        "status": "Active",
        "applications": 42,
    },
    {
        "id": 2,
        "title": "Data Analyst",
        "department": "Analytics",
        "location": "Hyderabad",
        "type": "Full Time",
        "skills": ["SQL", "Excel", "Power BI", "Python"],
        "status": "Active",
        "applications": 31,
    },
    {
        "id": 3,
        "title": "HR Operations Executive",
        "department": "Human Resources",
        "location": "Pune",
        "type": "Hybrid",
        "skills": ["Recruitment", "ATS", "Communication"],
        "status": "Draft",
        "applications": 18,
    },
]

candidates = [
    {
        "id": 101,
        "name": "Aarav Sharma",
        "email": "aarav@example.com",
        "skills": ["Python", "Flask", "MySQL", "HTML"],
        "score": 88,
        "status": "Shortlisted",
        "job": "Python Developer",
    },
    {
        "id": 102,
        "name": "Meera Iyer",
        "email": "meera@example.com",
        "skills": ["SQL", "Power BI", "Excel", "Statistics"],
        "score": 91,
        "status": "Shortlisted",
        "job": "Data Analyst",
    },
    {
        "id": 103,
        "name": "Rohan Verma",
        "email": "rohan@example.com",
        "skills": ["Communication", "Recruitment", "ATS"],
        "score": 73,
        "status": "Under Review",
        "job": "HR Operations Executive",
    },
    {
        "id": 104,
        "name": "Nisha Khan",
        "email": "nisha@example.com",
        "skills": ["Java", "Spring", "SQL"],
        "score": 51,
        "status": "Rejected",
        "job": "Python Developer",
    },
]

applications = [
    {"id": 501, "candidate": "Aarav Sharma", "job": "Python Developer", "status": "Shortlisted", "date": "2026-06-02"},
    {"id": 502, "candidate": "Meera Iyer", "job": "Data Analyst", "status": "Interview Scheduled", "date": "2026-06-05"},
    {"id": 503, "candidate": "Rohan Verma", "job": "HR Operations Executive", "status": "Under Review", "date": "2026-06-08"},
    {"id": 504, "candidate": "Nisha Khan", "job": "Python Developer", "status": "Rejected", "date": "2026-06-10"},
]

interviews = [
    {"candidate": "Meera Iyer", "job": "Data Analyst", "date": "2026-06-18", "time": "11:00 AM", "mode": "Google Meet"},
    {"candidate": "Aarav Sharma", "job": "Python Developer", "date": "2026-06-19", "time": "03:30 PM", "mode": "In Office"},
]


def stats():
    return {
        "total_jobs": len(jobs),
        "total_candidates": len(candidates),
        "total_applications": len(applications),
        "shortlisted": len([c for c in candidates if c["status"] == "Shortlisted"]),
        "rejected": len([c for c in candidates if c["status"] == "Rejected"]),
    }


def calculate_match(resume_skills, job_skills):
    if not job_skills:
        return 0
    matched = set(skill.lower() for skill in resume_skills) & set(skill.lower() for skill in job_skills)
    return round((len(matched) / len(job_skills)) * 100)


@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/login/<role>", methods=["GET", "POST"])
def login(role):
    if request.method == "POST":
        if role == "admin":
            return redirect(url_for("admin_dashboard"))
        return redirect(url_for("candidate_dashboard"))
    return render_template("login.html", role=role)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        flash("Registration submitted successfully. Please login to continue.", "success")
        return redirect(url_for("login", role="candidate"))
    return render_template("register.html")


@app.route("/candidate/dashboard")
def candidate_dashboard():
    return render_template("candidate_dashboard.html", jobs=jobs, applications=applications, interviews=interviews)


@app.route("/candidate/jobs")
def candidate_jobs():
    return render_template("jobs.html", jobs=jobs)


@app.route("/candidate/apply/<int:job_id>", methods=["POST"])
def apply_job(job_id):
    flash("Application submitted successfully. Resume screening will begin shortly.", "success")
    return redirect(url_for("candidate_jobs"))


@app.route("/candidate/status")
def application_status():
    return render_template("application_status.html", applications=applications)


@app.route("/candidate/interviews")
def interview_schedule():
    return render_template("interview_schedule.html", interviews=interviews)


@app.route("/admin/dashboard")
def admin_dashboard():
    return render_template("admin_dashboard.html", stats=stats(), jobs=jobs, candidates=candidates)


@app.route("/admin/jobs")
def admin_jobs():
    return render_template("admin_jobs.html", jobs=jobs)


@app.route("/admin/jobs/create", methods=["POST"])
def create_job():
    new_job = {
        "id": len(jobs) + 1,
        "title": request.form.get("title", "New Job"),
        "department": request.form.get("department", "General"),
        "location": request.form.get("location", "Remote"),
        "type": request.form.get("type", "Full Time"),
        "skills": [skill.strip() for skill in request.form.get("skills", "").split(",") if skill.strip()],
        "status": "Active",
        "applications": 0,
    }
    jobs.append(new_job)
    flash("Job post created successfully.", "success")
    return redirect(url_for("admin_jobs"))


@app.route("/admin/candidates")
def admin_candidates():
    query = request.args.get("q", "").lower()
    filtered = [
        candidate for candidate in candidates
        if not query or query in candidate["name"].lower() or query in candidate["job"].lower()
    ]
    return render_template("admin_candidates.html", candidates=filtered, query=query)


@app.route("/admin/applications")
def admin_applications():
    return render_template("admin_applications.html", applications=applications)


@app.route("/admin/screening", methods=["GET", "POST"])
def resume_screening():
    result = None
    if request.method == "POST":
        resume_skills = [skill.strip() for skill in request.form.get("resume_skills", "").split(",") if skill.strip()]
        selected_job = next((job for job in jobs if job["id"] == int(request.form["job_id"])), jobs[0])
        match = calculate_match(resume_skills, selected_job["skills"])
        result = {
            "candidate": request.form.get("candidate_name", "Candidate"),
            "job": selected_job,
            "resume_skills": resume_skills,
            "match": match,
            "score": min(100, match + 8),
            "recommendation": "Shortlist" if match >= 70 else "Review Manually" if match >= 45 else "Reject",
        }
    return render_template("resume_screening.html", jobs=jobs, result=result)


@app.route("/admin/reports")
def reports():
    return render_template("reports.html", stats=stats(), jobs=jobs, candidates=candidates)


if __name__ == "__main__":
    app.run(debug=True)
