# AI Resume Screening and Recruitment System - SDLC Project Blueprint

## 1. Project Overview

The AI Resume Screening and Recruitment System is a web-based HR platform that automates candidate registration, resume upload, job applications, resume screening, candidate shortlisting, interview scheduling, and recruitment analytics. It contains two major modules: Candidate and HR/Admin.

## 2. Objectives

- Reduce manual resume screening effort.
- Provide a structured candidate application workflow.
- Help HR teams create jobs, view applicants, shortlist/reject candidates, and schedule interviews.
- Generate dashboard analytics and recruitment reports.
- Prepare the system for future NLP-based resume parsing and AI candidate ranking.

## 3. System Architecture

```text
User Browser
  |
  | HTML, CSS, Bootstrap, JavaScript
  v
Flask Web Application
  |
  | Routes, controllers, validation, business rules
  v
Service Layer
  |-- Authentication Service
  |-- Candidate Service
  |-- Job Service
  |-- Application Service
  |-- Resume Screening Service
  |-- Interview Service
  |-- Report Service
  |
  v
MySQL Database
  |-- candidates
  |-- admin_users
  |-- jobs
  |-- resumes
  |-- applications
  |-- interviews
  |-- notifications

Future AI Layer
  |-- Resume parser
  |-- Skill extractor
  |-- ATS score calculator
  |-- Candidate recommendation engine
  |-- AI chatbot
```

## 4. Module Structure

```text
Candidate Module
  Candidate Registration
  Candidate Login
  Candidate Dashboard
  Profile Management
  Resume Upload
  View Jobs
  Apply for Jobs
  Application Status
  Interview Schedule

HR/Admin Module
  HR Login
  Dashboard Analytics
  Job Post Management
  Candidate Management
  Application Management
  Candidate Search and Filter
  Shortlist or Reject Candidate
  Interview Scheduling
  Reports

Resume Screening Module
  Resume Upload
  Extract Resume Skills
  Match Skills with Job Requirements
  Display Matching Percentage
  Generate Candidate Score
  Rank Candidates
```

## 5. Page Flow

```text
Landing Page
  |-- Candidate Register
  |     |-- Candidate Login
  |     |-- Candidate Dashboard
  |           |-- Profile Management
  |           |-- Resume Upload
  |           |-- View Available Jobs
  |           |-- Apply for Job
  |           |-- Track Application Status
  |           |-- View Interview Schedule
  |
  |-- HR/Admin Login
        |-- HR Dashboard
              |-- Create/Edit/Delete Jobs
              |-- View Candidates
              |-- View Applications
              |-- Resume Screening
              |-- Shortlist/Reject
              |-- Schedule Interviews
              |-- Generate Reports
```

## 6. UI Wireframes

### Landing Page Wireframe

```text
+---------------------------------------------------------------+
| Logo: AI RecruitPro        Home | Jobs | Login | Register      |
+---------------------------------------------------------------+
|                                                               |
| AI Resume Screening and Recruitment System                    |
| Automate screening, applications, ranking, interviews.         |
| [Register as Candidate] [HR/Admin Login]                      |
|                                                               |
|                    Hiring Pipeline Summary Card                |
+---------------------------------------------------------------+
| About System                                                   |
| Short description of HR automation and AI readiness            |
+---------------------------------------------------------------+
| Features                                                       |
| [Resume Screening] [Application Tracking] [Analytics] [Reports]|
+---------------------------------------------------------------+
| Contact Form                                                   |
+---------------------------------------------------------------+
```

### Candidate Dashboard Wireframe

```text
+----------------------+----------------------------------------+
| Sidebar              | Candidate Dashboard                    |
| Dashboard            | [Upload Resume]                        |
| Available Jobs       |                                        |
| Applications         | [Available Jobs] [Applications]        |
| Interviews           | [Interviews]                           |
|                      |                                        |
|                      | Profile Management Form                |
|                      | Notifications                          |
+----------------------+----------------------------------------+
```

### HR/Admin Dashboard Wireframe

```text
+----------------------+----------------------------------------+
| Sidebar              | Recruitment Dashboard                  |
| Dashboard            | [Create Job]                           |
| Jobs                 |                                        |
| Candidates           | [Jobs] [Candidates] [Applications]     |
| Applications         | [Shortlisted] [Rejected]               |
| Resume Screening     |                                        |
| Reports              | Hiring Statistics Chart                |
|                      | Candidate Ranking List                 |
+----------------------+----------------------------------------+
```

### Resume Screening Wireframe

```text
+----------------------+----------------------------------------+
| Sidebar              | Resume Screening                       |
| Resume Screening     |                                        |
|                      | Upload Resume Form                     |
|                      | Candidate Name                         |
|                      | Extracted Skills                       |
|                      | Select Job                             |
|                      | [Calculate Match]                      |
|                      |                                        |
|                      | Match Percentage | Score | Ranking     |
+----------------------+----------------------------------------+
```

## 7. Dashboard Design

The HR/Admin dashboard contains:

- Total Jobs card
- Total Candidates card
- Total Applications card
- Shortlisted Candidates card
- Rejected Candidates card
- Hiring statistics bar chart
- Candidate ranking list
- Notification and status badges

The Candidate dashboard contains:

- Available jobs summary
- Application summary
- Interview summary
- Profile management form
- Resume upload action
- Recent notifications

## 8. Database Entities

### Candidates
Stores candidate personal details, login information, education, experience, and profile status.

### Jobs
Stores job title, department, description, location, employment type, required skills, experience, and status.

### Applications
Stores candidate-job applications, matching percentage, candidate score, status, and application date.

### Resumes
Stores uploaded resume file details, extracted text, extracted skills, and ATS score.

### Interviews
Stores scheduled interview date, time, mode, interviewer, meeting link, and interview status.

### Admin Users
Stores HR/Admin login details and role.

## 9. Resume Screening Algorithm

```text
Input: Resume file and selected job post
Step 1: Extract text from PDF/DOCX resume
Step 2: Clean extracted text
Step 3: Identify skills using NLP or keyword matching
Step 4: Fetch required skills from selected job
Step 5: Compare resume skills with job skills
Step 6: matching_percentage = matched_skills / required_skills * 100
Step 7: candidate_score = weighted score based on skills, experience, education, keywords
Step 8: Rank candidates in descending candidate_score order
Output: Matching percentage, candidate score, recommendation
```

## 10. Future AI Features

- Resume parsing using NLP libraries such as spaCy or transformer models.
- ATS score calculation based on skills, keywords, experience, education, and formatting.
- Candidate recommendation engine for best-fit job suggestions.
- AI chatbot for candidate support.
- Automated email notifications for application updates and interview schedules.
- Bias-aware screening reports for fair recruitment.

## 11. SDLC Phases

### Requirement Analysis
Identify users, candidate workflows, HR workflows, reporting needs, resume formats, and screening criteria.

### System Design
Create architecture, database schema, page flow, wireframes, and module boundaries.

### Implementation
Build Flask routes, Bootstrap templates, MySQL tables, authentication, job CRUD, applications, screening, and reports.

### Testing
Perform unit testing, integration testing, UI testing, database testing, and user acceptance testing.

### Deployment
Deploy Flask application with a production WSGI server, configure MySQL, set environment variables, and enable secure file uploads.

### Maintenance
Improve AI matching, optimize reports, add email automation, monitor performance, and update security patches.

## 12. Suggested Test Cases

| Test ID | Module | Test Scenario | Expected Result |
|---|---|---|---|
| TC-01 | Candidate | Register with valid details | Account created |
| TC-02 | Candidate | Upload PDF resume | Resume stored successfully |
| TC-03 | Candidate | Apply for active job | Application created |
| TC-04 | HR/Admin | Create job post | Job appears in job list |
| TC-05 | HR/Admin | Search candidate by name | Matching candidate displayed |
| TC-06 | Screening | Match skills with job | Matching percentage generated |
| TC-07 | HR/Admin | Shortlist candidate | Status changes to Shortlisted |
| TC-08 | HR/Admin | Schedule interview | Interview appears for candidate |
| TC-09 | Reports | Open analytics page | Charts and summary displayed |

## 13. Security Requirements

- Store passwords using hashing, not plain text.
- Validate file type for PDF/DOCX uploads.
- Limit upload file size.
- Use role-based access for Candidate and HR/Admin pages.
- Use CSRF protection in production forms.
- Sanitize resume text before storage and display.
- Use parameterized SQL queries.

## 14. Conclusion

This project provides a complete recruitment automation workflow with a professional UI, structured database design, dashboard analytics, and a clear future path for AI-based resume parsing and candidate ranking.
