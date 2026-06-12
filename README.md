# AI Resume Screening and Recruitment System

A modern, professional Flask + Bootstrap web application concept for HR departments and recruiters. It supports candidate registration, resume uploads, job applications, HR job management, candidate shortlisting, interview scheduling, analytics, and a future-ready AI resume screening module.

## Tech Stack

- Frontend: HTML, CSS, Bootstrap 5, JavaScript
- Backend: Python Flask
- Database: MySQL
- Future AI: NLP resume parsing, skill matching, ATS scoring, candidate ranking

## Project Structure

```text
ai-resume-screening-system/
  app.py
  requirements.txt
  database_schema.sql
  README.md
  docs/
    SDLC_PROJECT_BLUEPRINT.md
  static/
    css/styles.css
    js/app.js
  templates/
    base.html
    landing.html
    login.html
    register.html
    candidate_dashboard.html
    jobs.html
    application_status.html
    interview_schedule.html
    admin_dashboard.html
    admin_jobs.html
    admin_candidates.html
    admin_applications.html
    resume_screening.html
    reports.html
```

## Run Locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

## Demo Logins

- Candidate: use any email and password on `/login/candidate`
- HR/Admin: use any email and password on `/login/admin`

This project uses sample in-memory data for UI demonstration. Use `database_schema.sql` to create the MySQL database for full implementation.
