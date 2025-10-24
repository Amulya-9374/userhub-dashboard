# Signup Flow Implementation Guide

## Overview
Complete signup flow has been implemented using FastAPI + Supabase integration. Users can now register with their details, which are stored in both Supabase Auth and the `profiles` table.

## What Was Added

### 1. Routes in `app/main.py`

#### GET `/signup`
- Renders the signup page template
- Redirects to dashboard if user is already logged in

#### POST `/signup`
- Handles form submission with fields:
  - `first_name`, `last_name`, `email`, `mobile`, `marital_status`, `password`
- Creates Supabase Auth user with `supabase.auth.sign_up()`
- Inserts profile data into `profiles` table
- Redirects to `/login` on success (status code 303)
- Shows error messages on failure

### 2. Template: `app/templates/signup.html`
- Bootstrap-styled registration form
- All required fields with proper validation
- Error message display section
- "Already have an account? Login here" link
- Password minimum length requirement (6 characters)

### 3. Navigation Updates
- **Landing page** (`landing.html`): Added "Sign Up" button
- **Login page** (`login.html`): Added "Don't have an account? Sign up here" link

### 4. Dependencies
- Added `supabase==2.3.0` to `requirements.txt`

## Project Structure

```
/
├── app/
│   ├── main.py                    # Added signup routes
│   ├── templates/
│   │   ├── base.html
│   │   ├── landing.html           # Updated with Sign Up button
│   │   ├── login.html             # Updated with signup link
│   │   ├── signup.html            # ✨ NEW FILE
│   │   └── dashboard.html
│   └── static/
│       └── style.css
├── requirements.txt               # Updated with supabase==2.3.0
├── run.py
└── README.md
```

## How It Works

### Signup Flow
1. User visits `/signup` page
2. Fills out the registration form
3. Submits form (POST to `/signup`)
4. Backend creates user in Supabase Auth
5. Backend inserts profile data into `profiles` table
6. On success: Redirects to `/login`
7. On error: Shows error message on signup page

### Database Flow
```
User Registration:
1. Supabase Auth User Created
   ↓
2. Profile Record Inserted into 'profiles' table
   Fields: user_id, first_name, last_name, email, mobile, marital_status
```

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python run.py
```

### 3. Access Signup Page
Open your browser and visit:
```
http://127.0.0.1:8000/signup
```

## Testing the Signup Flow

1. Visit the landing page: `http://127.0.0.1:8000`
2. Click "Sign Up" button
3. Fill out the form:
   - First Name: John
   - Last Name: Doe
   - Email: john.doe@example.com
   - Mobile: +1234567890
   - Marital Status: Single
   - Password: mypassword123
4. Click "Sign Up"
5. You should be redirected to the login page
6. Check your Supabase dashboard to verify:
   - User appears in Authentication > Users
   - Profile appears in Table Editor > profiles

## Error Handling

The signup flow handles common errors:
- Email already registered → "This email is already registered. Please login instead."
- Password too short → "Password must be at least 6 characters long."
- Invalid email → "Please enter a valid email address."
- Other errors → Displays the actual error message

## Code Features

### Well-Commented Code
Every major step includes explanatory comments:
- Step 1: Create user in Supabase Auth
- Step 2: Get user_id from auth response
- Step 3: Insert profile data into profiles table
- Step 4: Redirect to login on success

### Exception Handling
- Try-except block catches all errors
- User-friendly error messages
- Graceful failure handling

### Security
- Password validation (minimum 6 characters)
- Email validation
- Session management (users already logged in are redirected)

## Next Steps (Optional Enhancements)

1. **Email Verification**: Enable email confirmation in Supabase settings
2. **Password Strength**: Add client-side validation for stronger passwords
3. **Phone Validation**: Add regex validation for mobile numbers
4. **Profile Picture**: Add file upload for profile pictures
5. **Social Login**: Integrate Google/GitHub OAuth providers

## Troubleshooting

### Issue: "supabase import error"
**Solution**: Install dependencies: `pip install -r requirements.txt`

### Issue: "Directory 'static' does not exist"
**Solution**: Already fixed in main.py (line 41 uses `app/static`)

### Issue: User created but profile not inserted
**Solution**: Check Supabase RLS (Row Level Security) policies on `profiles` table

### Issue: "url_for is undefined"
**Solution**: Already fixed - using direct path `/static/style.css`

## Notes

- The signup form uses HTML5 validation (`required`, `type="email"`, `minlength`)
- Marital status options: Single, Married, Divorced, Widowed
- Password field has a minimum length of 6 characters
- Mobile field accepts any tel format
- All form fields are required for submission

