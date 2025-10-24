# Quick Start Guide

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python run.py
```

Or alternatively:
```bash
uvicorn app.main:app --reload
```

3. Open your browser:
```
http://localhost:8000
```

## Test Credentials

- Username: `admin` / Password: `password`
- Username: `user` / Password: `password123`

## File Structure

```
/
    ├── run.py                  # Run script
    ├── requirements.txt        # Dependencies
    └── app/
        ├── main.py             # FastAPI app
        ├── templates/          # HTML templates
        └── static/             # CSS files
```

## Features

✅ Landing page with welcome message
✅ Login authentication with dummy credentials
✅ Session-based authentication
✅ Protected dashboard
✅ Logout functionality
✅ Responsive Bootstrap design
✅ Custom CSS with hover effects

## Next Steps

See README.md for details on extending to role-based access control.

