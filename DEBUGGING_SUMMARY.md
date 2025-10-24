# Debugging Summary - Signup Flow Enhanced

## What Was Changed

### app/main.py - Enhanced `signup_post` route

Added comprehensive debugging and error handling:

1. **Debug Logs for Auth Response**
   - Prints user ID, email, and full auth response
   - Shows if user creation succeeded or failed

2. **Debug Logs for Insert Response**
   - Prints the insert response data
   - Shows response type and count
   - Detects if RLS is blocking the insert

3. **Full Exception Handling**
   - Catches all exceptions
   - Prints full traceback with error type
   - Provides user-friendly error messages

4. **RLS Detection**
   - Detects Row Level Security issues
   - Prints troubleshooting steps in terminal
   - Returns helpful error message to user

5. **Better Error Messages**
   - Returns error messages instead of silent failures
   - Specific messages for common issues
   - Clear guidance on what to check

## How to Use

### 1. Restart Your App
```bash
python run.py
```

### 2. Try Signup
Visit: `http://127.0.0.1:8000/signup`

### 3. Watch Terminal Output
You'll see detailed logs like:
```
============================================================
SIGNUP ATTEMPT
============================================================
Email: test@example.com
Name: John Doe

[STEP 1] Creating user in Supabase Auth...

[AUTH RESPONSE]
  - User: <User object>
  - User ID: abc123...
  - User Email: test@example.com

[STEP 2] User created successfully with ID: abc123...

[STEP 3] Inserting profile data into 'profiles' table...
[PROFILE DATA] {'user_id': 'abc123...', 'first_name': 'John', ...}

[INSERT RESPONSE]
  - Type: <class>
  - Data: [...]
```

### 4. Check Supabase Dashboard

**Authentication Tab:**
- Go to: Authentication > Users
- Look for: New user created

**Table Editor Tab:**
- Go to: Table Editor > profiles
- Look for: New row with user data

## What the Debug Output Will Tell You

### If Auth Works But Profile Fails
```
[SUCCESS] User created successfully with ID: abc123...
[WARNING] Insert response has no data - check RLS policies!
```
**→ This means RLS is blocking your insert. Follow RLS fix in troubleshooting guide.**

### If Everything Works
```
[SUCCESS] User and profile created successfully!
```
**→ Check Supabase Dashboard to confirm data is there.**

### If There's an Error
```
[EXCEPTION CAUGHT]
  Error Type: PostgrestException
  Error Message: ...
[FULL TRACEBACK]
```
**→ Check the error message and follow troubleshooting guide.**

## Next Steps

1. Run the app: `python run.py`
2. Try to sign up with test data
3. Check terminal output
4. Check Supabase Dashboard (Auth + Table Editor)
5. If data not showing → Follow RLS fix steps
6. Share terminal output if still having issues

## Files Created

- `SUPABASE_TROUBLESHOOTING.md` - Detailed troubleshooting guide
- This file - Quick reference summary

## Quick Fix if RLS is the Issue

**Disable RLS (testing only):**
1. Supabase Dashboard > Table Editor > profiles
2. Click "RLS" tab
3. Click "Disable RLS"
4. Try signup again

**Add RLS Policy (production):**
1. Supabase Dashboard > Authentication > Policies
2. Select "profiles" table
3. Create INSERT policy allowing: `auth.uid() = user_id`

