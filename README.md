# Salesforce Lead Tracker

A Flask application that connects to Salesforce using OAuth 2.0 Client Credentials Flow.

## Features

- View Salesforce Leads
- Add new Leads
- Flask web interface
- OAuth 2.0 Client Credentials authentication

## Tech Stack

- Python
- Flask
- Salesforce REST API
- simple-salesforce
- HTML

## Installation

```bash
git clone <repo-url>
cd sf-lead-tracker

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```env
SF_CLIENT_ID=YOUR_CLIENT_ID
SF_CLIENT_SECRET=YOUR_CLIENT_SECRET
SF_DOMAIN=https://your-domain.develop.my.salesforce.com
```

Run:

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```