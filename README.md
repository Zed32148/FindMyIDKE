# FindMyIDKE

A platform for reporting, finding, and reconnecting lost identification documents in Kenya. 🇰🇪

FindMyIDKE is a document recovery platform for reporting lost or found IDs and other personal documents.

## Features

- User registration and login
- Lost document reporting
- Found document reporting
- Search and filter for possible matches
- Image uploads for document reports
- Admin dashboard for viewing case totals and match scores
- Improved matching logic based on document type, location, and shared keywords

## Project structure

- backend/ - Django backend project and apps
- frontend/ - HTML templates and static UI pages

## Setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# or .venv\Scripts\activate  # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo_data
python manage.py runserver
```

Then visit http://127.0.0.1:8000/

## Deployment options

This project includes basic deployment files for hosting on services like Render or Heroku:

- Procfile
- runtime.txt
- backend/gunicorn.conf.py

For production deployment, set environment variables for Django secret key and allowed hosts as needed.