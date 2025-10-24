"""
FastAPI Web Application with Session Management
Main application file with routes for landing, login, and dashboard pages.
"""

from fastapi import FastAPI, Request, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from supabase import create_client, Client
import secrets


#Supabase connection credentials
# (replace with your own values from Supabase)
# ---------------------------------------------
SUPABASE_URL = "https://mehltrrjakgggnyykrux.supabase.co"   # ← your Project URL
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im1laGx0cnJqYWtnZ2dueXlrcnV4Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjEyNDg0MjMsImV4cCI6MjA3NjgyNDQyM30.WttzSxqv11wY_Ulz2mOTNvsOQCrFSAvS1-21nxgXqdE"
# Initialize Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
# Initialize FastAPI application
app = FastAPI(
    title="FastAPI Dashboard App",
    description="A simple web app with authentication and dashboard",
    version="1.0.0"
)

# Add session middleware for managing user sessions
# secret_key: A random secret key to sign session cookies
# max_age: Session expires after 24 hours (in seconds)
app.add_middleware(SessionMiddleware, secret_key=secrets.token_urlsafe(32), max_age=86400)

# Configure Jinja2 templates directory
# Path is relative to where main.py is located (app directory)
templates = Jinja2Templates(directory="app/templates")

# Mount static files directory (CSS, JS, images)
# Path is relative to the project root (where uvicorn is run from)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Dummy credentials for authentication
# In production, use a proper database with hashed passwords
VALID_CREDENTIALS = {
    "admin": "password",
    "user": "password123"
}


@app.get("/", response_class=HTMLResponse)
async def landing_page(request: Request):
    """
    Landing page - displays welcome message and login button.
    If user is already logged in, redirects to dashboard.
    """
    # Check if user is already logged in
    if request.session.get("username"):
        return RedirectResponse(url="/dashboard", status_code=status.HTTP_302_FOUND)
    
    # Render landing page template
    return templates.TemplateResponse(
        "landing.html",
        {"request": request}
    )


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """
    Login page - displays username and password form.
    If user is already logged in, redirects to dashboard.
    """
    # Check if user is already logged in
    if request.session.get("username"):
        return RedirectResponse(url="/dashboard", status_code=status.HTTP_302_FOUND)
    
    # Render login page template
    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )




@app.post("/login")
async def login_post(request: Request, email: str = Form(...), password: str = Form(...)):
    """
    Handle login form submission using Supabase Auth.
    """
    try:
        # Authenticate user via Supabase
        auth_response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        
        # Check if login was successful
        if auth_response.user is None:
            return templates.TemplateResponse(
                "login.html",
                {"request": request, "error": "Invalid email or password"}
            )

        # Store user in session
        request.session["username"] = auth_response.user.email
        print(f"[LOGIN SUCCESS] User logged in: {auth_response.user.email}")

        # Redirect to dashboard
        return RedirectResponse(url="/dashboard", status_code=303)

    except Exception as e:
        print(f"[LOGIN ERROR] {e}")
        return templates.TemplateResponse(
            "login.html",
            {"request": request, "error": "Login failed. Please try again."}
        )



# @app.post("/login")
# async def login_post(request: Request, username: str = Form(...), password: str = Form(...)):
#     """
#     Handle login form submission.
#     Validates credentials and creates session if valid.
#     """
#     # Validate credentials against dummy credentials
#     if username in VALID_CREDENTIALS and VALID_CREDENTIALS[username] == password:
#         # Store username in session
#         request.session["username"] = username
#         # Redirect to dashboard after successful login
#         return RedirectResponse(url="/dashboard", status_code=status.HTTP_302_FOUND)
#     else:
#         # Return to login page with error message
#         return templates.TemplateResponse(
#             "login.html",
#             {
#                 "request": request,
#                 "error": "Invalid username or password"
#             }
#         )


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    """
    Dashboard page - displays user-specific content.
    Requires authentication - redirects to landing page if not logged in.
    """
    # Check if user is logged in
    username = request.session.get("username")
    if not username:
        return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)
    
    # Render dashboard template with username
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "username": username
        }
    )


@app.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    """
    Signup page - displays registration form.
    If user is already logged in, redirects to dashboard.
    """
    # Check if user is already logged in
    if request.session.get("username"):
        return RedirectResponse(url="/dashboard", status_code=status.HTTP_302_FOUND)
    
    # Render signup page template
    return templates.TemplateResponse(
        "signup.html",
        {"request": request}
    )



@app.post("/signup")
async def signup_post(
    request: Request,
    first_name: str = Form(...),
    last_name: str = Form(...),
    email: str = Form(...),
    mobile: str = Form(...),
    marital_status: str = Form(...),
    password: str = Form(...)
):
    """
    Handle signup form submission.
    Creates Supabase Auth user and inserts profile data into profiles table.
    """
    print("\n" + "="*60)
    print("SIGNUP ATTEMPT")
    print("="*60)
    print(f"Email: {email}")
    print(f"Name: {first_name} {last_name}")
    
    try:
        # Step 1: Create user in Supabase Auth
        print("\n[STEP 1] Creating user in Supabase Auth...")
        auth_response = supabase.auth.sign_up({
            "email": email,
            "password": password
        })
        
        # Debug: Print full auth response
        print("\n[AUTH RESPONSE]")
        print(f"  - User: {auth_response.user}")
        print(f"  - Session: {auth_response.session}")
        print(f"  - User ID: {auth_response.user.id if auth_response.user else 'None'}")
        print(f"  - User Email: {auth_response.user.email if auth_response.user else 'None'}")
        
        # Check if signup was successful
        if auth_response.user is None:
            print("\n[ERROR] User creation failed - auth_response.user is None")
            return templates.TemplateResponse(
                "signup.html",
                {
                    "request": request,
                    "error": "Failed to create user account. Please try again."
                }
            )
        
        # Step 2: Get the user_id from the auth response
        user_id = auth_response.user.id
        print(f"\n[STEP 2] User created successfully with ID: {user_id}")
        
        # Step 3: Insert additional profile data into profiles table
        print("\n[STEP 3] Inserting profile data into 'profiles' table...")
        profile_data = {
            "user_id": user_id,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "mobile": mobile,
            "marital_status": marital_status
        }
        print(f"[PROFILE DATA] {profile_data}")
        
        # Insert into Supabase profiles table
        insert_response = supabase.table("profiles").insert(profile_data).execute()
        
        # Debug: Print full insert response
        print("\n[INSERT RESPONSE]")
        print(f"  - Type: {type(insert_response)}")
        print(f"  - Data: {insert_response.data}")
        print(f"  - Count: {insert_response.count if hasattr(insert_response, 'count') else 'N/A'}")
        
        # Check if insert was successful
        if not insert_response.data:
            print("\n[WARNING] Insert response has no data - check RLS policies!")
            print("\n[RLS TROUBLESHOOTING]")
            print("  If data is not appearing in Supabase, it's likely a Row Level Security (RLS) issue.")
            print("  To fix:")
            print("  1. Go to Supabase Dashboard > Table Editor > profiles")
            print("  2. Click on 'Enable RLS' button (or disable RLS temporarily)")
            print("  3. Or create a policy that allows INSERT for authenticated users")
            print("  4. Try the signup again")
            
            return templates.TemplateResponse(
                "signup.html",
                {
                    "request": request,
                    "error": "Account created but profile data could not be saved. Check RLS policies in Supabase."
                }
            )
        
        print("\n[SUCCESS] User and profile created successfully!")
        print("="*60 + "\n")
        
        # Step 4: Success! Redirect to login page
        return RedirectResponse(url="/login", status_code=303)
        
    except Exception as e:
        # Handle any errors that occur during signup
        print("\n[EXCEPTION CAUGHT]")
        print(f"  Error Type: {type(e).__name__}")
        print(f"  Error Message: {str(e)}")
        
        # Print full traceback for debugging
        import traceback
        print("\n[FULL TRACEBACK]")
        traceback.print_exc()
        
        error_message = str(e)
        
        # Check for common Supabase errors
        if "already registered" in error_message.lower() or "user already exists" in error_message.lower():
            error_message = "This email is already registered. Please login instead."
        elif "password" in error_message.lower():
            error_message = "Password must be at least 6 characters long."
        elif "email" in error_message.lower():
            error_message = "Please enter a valid email address."
        elif "RLS" in error_message or "row-level security" in error_message.lower():
            error_message = "Database permission error. Please check RLS policies in Supabase."
            print("\n[RLS ERROR DETECTED]")
            print("  Your table has Row Level Security enabled without proper policies.")
            print("  To fix: Disable RLS or add INSERT policy in Supabase Dashboard")
        elif "permission" in error_message.lower() or "policy" in error_message.lower():
            error_message = "Database permission error. Please check your Supabase settings."
        
        print(f"\n[RETURNING ERROR TO USER] {error_message}")
        print("="*60 + "\n")
        
        # Return signup page with error message
        return templates.TemplateResponse(
            "signup.html",
            {
                "request": request,
                "error": error_message
            }
        )


@app.get("/logout")
async def logout(request: Request):
    """
    Logout endpoint - clears session and redirects to landing page.
    """
    # Clear session data
    request.session.clear()
    # Redirect to landing page
    return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)


if __name__ == "__main__":
    import uvicorn
    # Run the application with auto-reload for development
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)

