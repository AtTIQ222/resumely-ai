# Resumely AI

## Resume Analyzer & ATS Checker Pro

Resumely AI is a professional, self-contained Flask web application that analyzes resumes and provides a deterministic Applicant Tracking System (ATS) score before a candidate applies for a job.

The application is designed to feel like modern HR software: it includes a premium dashboard, resume upload workflow, score breakdown, keyword recommendations, history, downloadable reports, authentication, and light/dark mode support.

> **Important:** This project performs local rule-based analysis. It does not call an external AI service and does not require an API key.

## Features

### Public experience

- Modern landing page with hero section and call to action
- Login, signup, and forgot-password screens
- Responsive layout for desktop, tablet, and mobile

### Authentication

- User signup and login
- Session-based authentication
- Demo account for local testing
- Passwords hashed with Werkzeug
- Logout flow

### Resume analysis

- Upload PDF, DOCX, or TXT files
- Maximum upload size: 8 MB
- Drag-and-drop upload interface
- Role-specific keyword matching
- Contact information detection
- Experience, skills, and education section detection
- Word count and formatting checks
- Missing keyword identification
- Actionable improvement suggestions
- Deterministic ATS score from 0 to 100

### Dashboard and reports

- Average ATS score and resume count
- Recent analyses and Chart.js score visualization
- Quick improvement tips
- Full score breakdown and recommendations
- Analysis history by user
- Downloadable PDF reports with text fallback
- Light/dark theme toggle

## Technology stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **ORM:** Flask-SQLAlchemy
- **Templates:** Jinja2, HTML
- **Frontend:** CSS, vanilla JavaScript
- **Charts:** Chart.js
- **Parsing:** pypdf and python-docx
- **PDF reports:** ReportLab
- **Authentication:** Flask sessions and Werkzeug password hashing

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or newer
- pip
- A modern browser

Python 3.14 is supported by the configured workspace environment.

## Project structure

```text
New folder/
├── app.py                     # Flask entry point and application setup
├── config.py                  # Application configuration
├── models.py                  # User and Analysis database models
├── requirements.txt           # Python dependencies
├── routes/                    # Flask blueprints
├── services/                  # Parser, ATS, keyword, and report logic
├── static/css/style.css       # UI styles and theme variables
├── static/js/app.js           # Theme, upload, and UI interactions
├── templates/                 # Jinja HTML templates
├── uploads/                   # Uploaded resumes, created at runtime
├── reports/                   # Reserved for generated reports
├── resumely.db                # SQLite database, created at runtime
└── .github/copilot-instructions.md
```

## Installation on Windows

Open PowerShell in the project directory and run:

```powershell
\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If `.venv` does not exist, create it first:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

You can also run the environment directly without activation:

```powershell
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
```

## Run the application

Start the development server from the project root:

```powershell
& ".\.venv\Scripts\python.exe" -m flask --app app run --debug
```

Open `http://127.0.0.1:5000` in your browser. Stop the server with `Ctrl+C`.

### Demo login

| Field | Value |
|---|---|
| Email | `demo@resumely.ai` |
| Password | `demo123` |

## How to use

1. Open the landing page.
2. Sign in with the demo account or create a new account.
3. Select **New analysis** from the sidebar.
4. Upload a PDF, DOCX, or TXT resume.
5. Select the target role, such as Software Engineer, Product Manager, or Marketing.
6. Submit the resume for analysis.
7. Review the ATS score, missing keywords, and recommendations.
8. Download the report or compare the result later from **History**.

## ATS scoring logic

The local analyzer calculates three components:

- **Keyword score:** percentage of role-relevant keywords found
- **Section score:** contact, experience, skills, and education detection
- **Formatting score:** basic text length and ATS-friendly formatting indicators

The weighted score is:

$$
	ext{ATS Score} = 0.45(\text{Keyword Score}) + 0.30(\text{Section Score}) + 0.25(\text{Formatting Score})
$$

Role keyword groups are defined in [services/keywords.py](services/keywords.py).

## Supported routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Landing page |
| GET/POST | `/login` | User login |
| GET/POST | `/signup` | User registration |
| GET/POST | `/forgot-password` | Password reset information screen |
| GET | `/logout` | End the current session |
| GET | `/dashboard` | Main dashboard |
| GET | `/history` | Analysis history |
| GET/POST | `/upload` | Resume upload and analysis |
| POST | `/api/analyze` | JSON analysis endpoint |
| GET | `/report/<analysis_id>` | View a saved report |
| GET | `/report/<analysis_id>/download` | Download a report |
| GET | `/profile` | User profile |
| GET | `/settings` | User settings |

## JSON analysis endpoint

Authenticated clients can send multipart form data to `/api/analyze`:

- `resume`: uploaded resume file
- `role`: target role, optional; defaults to `General application`

The response includes the score, score categories, sections, found keywords, missing keywords, word count, and recommendations.

## Configuration

Configuration is defined in [config.py](config.py): `SECRET_KEY`, the SQLite database URI, the upload folder, and the 8 MB request limit.

For production, set a strong secret key through an environment variable:

```powershell
$env:SECRET_KEY = "replace-with-a-long-random-production-secret"
```

## Database

The SQLite database is created automatically when the application starts. It stores:

- `User`: account details and password hash
- `Analysis`: filename, role, ATS score, result data, and timestamp

For production, use migrations and a managed database such as PostgreSQL.

## Security notes

Already included:

- Werkzeug password hashing
- Session-based access checks
- Per-user analysis filtering
- Secure upload filenames
- Maximum request size

Before production deployment, add CSRF protection, strong secret management, email-backed password reset tokens, malware scanning, MIME validation, authentication rate limiting, HTTPS, secure cookies, backups, and a production WSGI server.

## Troubleshooting

### Missing module error

Install dependencies using the workspace interpreter:

```powershell
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
```

### Empty PDF or DOCX extraction

The file may be image-only or password-protected. Scanned PDFs require OCR, which is not included in this self-contained version.

### Port 5000 is busy

```powershell
& ".\.venv\Scripts\python.exe" -m flask --app app run --debug --port 5001
```

### Reset local data

Stop Flask, delete `resumely.db`, and start the app again. The demo user will be recreated automatically.

## Validation

The project has been validated with Python compilation, Flask import, route registration, landing-page smoke testing, and demo-login smoke testing.

## License

This is a development/demo application. Add a project-specific open-source license before publishing it externally.
