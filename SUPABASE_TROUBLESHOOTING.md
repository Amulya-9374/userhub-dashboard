# Supabase Troubleshooting Guide

## After Running the Signup Flow

After you run `python run.py` and try to sign up, check your **terminal output** for debug information.

### What to Look For in Terminal

The signup flow now prints detailed debug information:

```
============================================================
SIGNUP ATTEMPT
============================================================
Email: user@example.com
Name: John Doe

[STEP 1] Creating user in Supabase Auth...

[AUTH RESPONSE]
  - User: <User object>
  - User ID: abc123...
  - User Email: user@example.com

[STEP 2] User created successfully with ID: abc123...

[STEP 3] Inserting profile data into 'profiles' table...
[PROFILE DATA] {'user_id': 'abc123...', 'first_name': 'John', ...}

[INSERT RESPONSE]
  - Type: <class>
  - Data: [{'id': 1, 'user_id': 'abc123...', ...}]
  - Count: 1

[SUCCESS] User and profile created successfully!
============================================================
```

## Common Issues and Solutions

### Issue 1: Auth User Created but Profile Data Not Saved

**Terminal Output:**
```
[SUCCESS] User created successfully with ID: abc123...
[WARNING] Insert response has no data - check RLS policies!
```

**Problem:** Row Level Security (RLS) is blocking the INSERT operation.

**Solution:**

#### Option A: Disable RLS (for testing)
1. Go to Supabase Dashboard
2. Navigate to **Table Editor** > **profiles**
3. Click on **"RLS"** tab
4. Click **"Disable RLS"** button
5. Try signup again

#### Option B: Add RLS Policy (recommended for production)
1. Go to Supabase Dashboard
2. Navigate to **Authentication** > **Policies**
3. Select your `profiles` table
4. Click **"New Policy"**
5. Create a policy:
   - **Policy Name:** Allow authenticated inserts
   - **Allowed operation:** INSERT
   - **Policy definition:** 
     ```sql
     (auth.uid() = user_id)
     ```
6. Save and try signup again

### Issue 2: "User already exists" Error

**Terminal Output:**
```
[ERROR] User creation failed - auth_response.user is None
```

**Problem:** Email is already registered in Supabase Auth.

**Solution:**
1. Go to Supabase Dashboard > **Authentication** > **Users**
2. Delete the existing user
3. Try signup again

### Issue 3: Complete Exception Error

**Terminal Output:**
```
[EXCEPTION CAUGHT]
  Error Type: PostgrestException
  Error Message: new row violates row-level security policy
```

**Problem:** RLS policy is preventing the operation.

**Solution:** Same as Issue 1 above.

### Issue 4: Network/Connection Error

**Terminal Output:**
```
[EXCEPTION CAUGHT]
  Error Type: RequestException
  Error Message: Connection timeout
```

**Problem:** Cannot connect to Supabase.

**Solution:**
1. Check your internet connection
2. Verify SUPABASE_URL is correct in `app/main.py`
3. Check Supabase project status
4. Try again

## What to Check in Supabase Dashboard

### 1. Authentication Tab
- Go to **Authentication** > **Users**
- Check if new users appear here after signup
- If yes → Auth is working
- If no → Check terminal error message

### 2. Table Editor Tab
- Go to **Table Editor** > **profiles**
- Click **"Refresh"** button
- Check if new rows appear
- If yes → Everything working!
- If no → Check RLS policies (see Issue 1)

### 3. RLS Policies Tab
- Go to **Authentication** > **Policies**
- Select **profiles** table
- Check if policies exist
- If RLS is enabled but no policies → add policy or disable RLS

## Quick Fix Checklist

If signup isn't working, check these in order:

- [ ] Run `pip install -r requirements.txt` to install supabase package
- [ ] Verify SUPABASE_URL and SUPABASE_KEY are correct in `app/main.py`
- [ ] Check terminal output for detailed error messages
- [ ] Go to Supabase Dashboard > Authentication > Users (check if user created)
- [ ] Go to Supabase Dashboard > Table Editor > profiles (check if data inserted)
- [ ] If data not in profiles table → Disable RLS temporarily
- [ ] Try signup again
- [ ] If still failing → Check terminal for new error messages

## Testing Steps

1. **Start the app:**
   ```bash
   python run.py
   ```

2. **Visit signup page:**
   ```
   http://127.0.0.1:8000/signup
   ```

3. **Fill out the form** with test data

4. **Watch the terminal** for debug output

5. **Check Supabase Dashboard:**
   - Authentication > Users (should show new user)
   - Table Editor > profiles (should show new row)

6. **If profile data not showing:**
   - Follow RLS fix steps above
   - Try signup again
   - Check terminal for updated messages

## Expected Behavior

When everything works correctly:

✅ Terminal shows: `[SUCCESS] User and profile created successfully!`
✅ Supabase Auth shows: New user in Authentication > Users
✅ Supabase Table shows: New row in Table Editor > profiles
✅ Browser redirects: To `/login` page

## Still Having Issues?

Share your terminal output and I can help diagnose the specific error!

