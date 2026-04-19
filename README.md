# Email Daily News

A simple Python project that fetches the latest news for a topic from NewsAPI and sends a daily digest email.

## What This Project Does

- Requests recent articles from NewsAPI
- Builds a plain-text email with title, description, and article link
- Sends the email through Gmail SMTP (SSL)

## Project Files

- `main.py`: Fetches news, formats the email body, and calls the mail sender
- `sent_email.py`: Sends the email through Gmail SMTP

## Requirements

- Python 3.9+
- `requests` package
- A NewsAPI key: https://newsapi.org
- A Gmail account with an App Password

## Setup

### 1. Create and activate a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install requests
```

### 3. Configure the scripts

Update values in the files below:

- In `main.py`:
  - `topic` (for example: `"tesla"`)
  - `api_key`
  - `from` date in the NewsAPI URL
- In `sent_email.py`:
  - `username` (sender Gmail)
  - `password` (Gmail App Password, not your normal Gmail password)
  - `receiver`

## Run

```bash
python main.py
```

If successful, the receiver will get an email with subject:

`Daily News`

## Security Notes

This project currently stores API/email credentials directly in source code.

For safer usage:

- Do not commit real keys/passwords to Git
- Regenerate credentials if they were exposed
- Prefer environment variables for secrets in production or public repositories

## Known Limitations

- The `from` date is hardcoded in `main.py`
- No retry/error handling for failed API requests or SMTP failures
- No automatic scheduler included by default

## Suggested Next Improvements

- Move secrets to environment variables
- Add exception handling and logging
- Generate `from` date dynamically (for example, today's date)
- Schedule daily execution (Windows Task Scheduler / cron)
