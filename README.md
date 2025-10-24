# FastAPI Dashboard Web Application

A modern web application built with FastAPI, featuring authentication, session management, and a user dashboard with Jinja2 templates.

## Features

- ✅ Landing page with welcome message
- ✅ User authentication with login form
- ✅ Session-based authentication
- ✅ Protected dashboard page
- ✅ Responsive design with Bootstrap
- ✅ Custom CSS with hover effects
- ✅ Session middleware for secure cookie handling
- ✅ Extensible template structure

## Project Structure

```
/
    ├── run.py                  # Simple script to start the app
    ├── requirements.txt        # Python dependencies
    ├── README.md               # Documentation
    └── app/
        ├── main.py             # FastAPI application with routes
        ├── templates/
        │   ├── base.html       # Base template with navbar
        │   ├── landing.html    # Landing page
        │   ├── login.html      # Login page
        │   └── dashboard.html  # Dashboard page
        └── static/
            └── style.css       # Custom CSS styles
```

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install fastapi uvicorn jinja2 python-multipart
```

### 2. Verify Installation

Check that all dependencies are installed:

```bash
pip list
```

## Running the Application

### Option 1: Using run.py (Recommended)

The simplest way to start the application:

```bash
python run.py
```

This will start the server on `http://127.0.0.1:8000` with auto-reload enabled.

### Option 2: Using Uvicorn Command Line

Navigate to the project directory and run:

```bash
uvicorn app.main:app --reload
```

### Option 3: Using Python

```bash
python app/main.py
```

### Option 4: Using Uvicorn with Custom Port

```bash
uvicorn app.main:app --reload --port 8000 --host 0.0.0.0
```

## Accessing the Application

Once the server is running, open your browser and navigate to:

```
http://localhost:8000
```

## Demo Credentials

The application includes dummy credentials for testing:

- **Username:** `admin` | **Password:** `password`
- **Username:** `user` | **Password:** `password123`

## Routes

- `/` - Landing page (public)
- `/login` - Login page (public)
- `/dashboard` - User dashboard (protected, requires authentication)
- `/logout` - Logout endpoint (clears session)

## How It Works

### Session Management

- Uses FastAPI's `SessionMiddleware` from Starlette
- Sessions are stored in memory (cookies)
- Session duration: 24 hours
- Secure random secret key for signing cookies

### Authentication Flow

1. User visits landing page
2. Clicks "Login" button
3. Enters username and password
4. Server validates credentials
5. On success: username stored in session, redirect to dashboard
6. On failure: return to login page with error message
7. Logout clears session and redirects to landing page

### Protected Routes

Routes check for `request.session.get("username")` to verify authentication. If not logged in, users are redirected to the landing page.

## Extending to Role-Based Access Control (RBAC)

To add role-based access control to this application:

### 1. Add Role to Session

In `main.py`, modify the login route to store user roles:

```python
# Store user role in session
request.session["username"] = username
request.session["role"] = get_user_role(username)  # e.g., "admin", "user", "moderator"
```

### 2. Create Role-Based Decorator

Create a decorator to check user roles:

```python
from functools import wraps
from fastapi import Request, HTTPException

def require_role(allowed_roles: list):
    def decorator(func):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            user_role = request.session.get("role")
            if user_role not in allowed_roles:
                raise HTTPException(status_code=403, detail="Insufficient permissions")
            return await func(request, *args, **kwargs)
        return wrapper
    return decorator
```

### 3. Protect Routes with Roles

Apply the decorator to routes:

```python
@app.get("/admin-panel")
@require_role(["admin"])
async def admin_panel(request: Request):
    return templates.TemplateResponse("admin.html", {"request": request})
```

### 4. Store Roles in Database

- Create a `users` table with username, password_hash, and role columns
- Use password hashing (bcrypt or argon2)
- Query role from database during login

### 5. Display Role-Based UI

In templates, conditionally show content based on role:

```jinja2
{% if request.session.get('role') == 'admin' %}
    <a href="/admin-panel">Admin Panel</a>
{% endif %}
```

## Security Considerations for Production

1. **Password Hashing**: Use bcrypt or argon2 to hash passwords
2. **Database**: Replace in-memory storage with PostgreSQL or MongoDB
3. **HTTPS**: Use SSL/TLS certificates in production
4. **CSRF Protection**: Add CSRF tokens to forms
5. **Rate Limiting**: Implement rate limiting for login attempts
6. **Session Security**: Use secure, HTTP-only cookies
7. **Input Validation**: Add more robust input validation
8. **SQL Injection**: Use parameterized queries if using database

## Technologies Used

- **FastAPI**: Modern Python web framework
- **Jinja2**: Template engine for HTML rendering
- **Starlette**: Session middleware
- **Bootstrap 5**: CSS framework for responsive design
- **Uvicorn**: ASGI server for running FastAPI

## License

MIT License - feel free to use this project for learning and development.

## Author

Created as a demonstration of FastAPI web application development.

