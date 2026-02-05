# Complete Step-by-Step Installation Guide
## Carbon Footprint Calculator

### System Requirements
- Windows 10/11
- Python 3.8 or higher
- 500 MB free disk space
- Internet connection (for package downloads)
- VS Code (recommended)

---

## COMPLETE SETUP INSTRUCTIONS

### ✅ STEP 1: Verify Python Installation

Open PowerShell as Administrator and type:

```powershell
python --version
```

**Expected Output:**
```
Python 3.x.x
```

If you see "command not found", [download Python 3.11](https://www.python.org/downloads/) and reinstall with "Add Python to PATH" checked.

---

### ✅ STEP 2: Navigate to Project Directory

```powershell
cd C:\Users\HP\OneDrive\Documents\CIAP_Python\CarbonFootprintCalculator
```

---

### ✅ STEP 3: Create Virtual Environment

```powershell
python -m venv venv
```

**What this does:**
- Creates isolated Python environment
- Prevents conflicts with system Python
- Installs local package manager (pip)

**Verification:**
- Check if `venv` folder appears in project directory

---

### ✅ STEP 4: Activate Virtual Environment

**PowerShell (Recommended):**
```powershell
.\venv\Scripts\Activate.ps1
```

**If you get execution policy error:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Then run activation command again
.\venv\Scripts\Activate.ps1
```

**Verification:**
- You should see `(venv)` prefix in terminal
- Example: `(venv) PS C:\Users\HP\OneDrive\Documents\CIAP_Python\CarbonFootprintCalculator>`

---

### ✅ STEP 5: Install Python Packages

```powershell
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed Django-4.2.0 Pillow-10.0.0 numpy-1.24.3 pandas-2.0.3 matplotlib-3.7.2
```

**What gets installed:**
1. **Django 4.2.0** - Web framework
2. **Pillow 10.0.0** - Image processing
3. **NumPy 1.24.3** - Numerical computing
4. **Pandas 2.0.3** - Data manipulation
5. **Matplotlib 3.7.2** - Visualizations

---

### ✅ STEP 6: Apply Database Migrations

```powershell
python manage.py migrate
```

**Expected Output:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, calculator
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
```

**What this does:**
- Creates `db.sqlite3` database file
- Creates all necessary database tables
- Sets up user authentication system

---

### ✅ STEP 7: Create Admin (Superuser) Account

```powershell
python manage.py createsuperuser
```

**Interactive Prompts:**
```
Username: admin
Email address: admin@example.com
Password: 
Password (again):
```

**Tips:**
- Choose a strong password (letters + numbers + symbols)
- Remember these credentials for admin panel access
- Email doesn't need to be real for development

---

### ✅ STEP 8: Collect Static Files

```powershell
python manage.py collectstatic --noinput
```

**Expected Output:**
```
123 static files copied to 'C:\...\staticfiles'
```

---

### ✅ STEP 9: Start Development Server

```powershell
python manage.py runserver
```

**Expected Output:**
```
Watching for file changes with StatReloader
Quit the server with CTRL-BREAK.
Starting development server at http://127.0.0.1:8000/
Django version 4.2.0, using settings 'carbonfootprint.settings'
```

**Server Running Successfully!** ✅

---

## ACCESSING THE APPLICATION

### 📱 Main Website
```
http://localhost:8000/
```
- Homepage with project description
- Feature overview
- Community statistics
- Call-to-action buttons

### 👤 User Areas
```
Registration: http://localhost:8000/signup/
Login:        http://localhost:8000/login/
Dashboard:    http://localhost:8000/dashboard/
```

### 🧮 Main Features
```
Calculate:    http://localhost:8000/calculate/
Results:      http://localhost:8000/result/<id>/
Visualize:    http://localhost:8000/visualize/<id>/
Comparison:   http://localhost:8000/comparison/
About SDG:    http://localhost:8000/about-sdg/
```

### 🔐 Admin Panel
```
URL:      http://localhost:8000/admin/
Username: admin (created in Step 7)
Password: (password you set)
```

---

## FIRST TIME USER WALKTHROUGH

### 1. Sign Up New Account

1. Go to `http://localhost:8000/`
2. Click "Sign Up" button (top right)
3. Fill in form:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `TestPassword123`
   - Confirm password: `TestPassword123`
4. Click "Create Account"
5. Click "Login" link
6. Enter credentials

### 2. Calculate Carbon Footprint

1. Click "New Calculation" or "Calculate" button
2. Fill in the form:
   - **Region:** Select "Urban"
   - **Transport (km/week):** Enter `50`
   - **Transport Type:** Select "Car"
   - **Electricity (kWh/month):** Enter `200`
   - **House Type:** Select "Apartment"
   - **Food Habit:** Select "Mixed"
   - **Water Usage:** Select "Medium"
   - **Waste (kg/week):** Enter `5`
3. Click "Calculate My Footprint"

### 3. View Results

- See total emission (kg CO2/year)
- See breakdown by category
- Read personalized suggestions
- Click "View Visualizations" to see charts

### 4. Access Admin Panel

1. Go to `http://localhost:8000/admin/`
2. Login with admin credentials (Step 7)
3. See all user calculations
4. Filter and search records
5. Edit or delete entries

---

## COMMANDS REFERENCE

| Command | Purpose |
|---------|---------|
| `python manage.py runserver` | Start development server |
| `python manage.py migrate` | Apply database migrations |
| `python manage.py createsuperuser` | Create admin account |
| `python manage.py makemigrations` | Create migration files (after model changes) |
| `python manage.py shell` | Interactive Python shell with Django loaded |
| `python manage.py collectstatic` | Copy static files to collection directory |
| `deactivate` | Exit virtual environment |

---

## TROUBLESHOOTING

### ❌ Problem: "Python is not recognized"

**Solution:**
1. Uninstall Python
2. Download from https://www.python.org/downloads/
3. Install and CHECK "Add Python to PATH"
4. Restart PowerShell

---

### ❌ Problem: "No module named 'django'"

**Solution:**
```powershell
# Ensure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Reinstall Django
pip install Django==4.2.0
```

---

### ❌ Problem: "Permission Denied" on activate.ps1

**Solution:**
```powershell
# Run as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Confirm with 'Y'
# Then activate
.\venv\Scripts\Activate.ps1
```

---

### ❌ Problem: "Port 8000 is already in use"

**Solution:**
```powershell
# Use different port
python manage.py runserver 8001

# Or kill process using port 8000
netstat -ano | findstr :8000
# Then:
taskkill /PID <PID> /F
```

---

### ❌ Problem: Database locked / Migration errors

**Solution:**
```powershell
# Delete old database
Remove-Item db.sqlite3

# Reapply migrations
python manage.py migrate

# Recreate superuser
python manage.py createsuperuser
```

---

### ❌ Problem: Charts not displaying

**Solution:**
1. Check `media/charts/` folder exists
2. Verify matplotlib installed:
   ```powershell
   pip install --upgrade matplotlib
   ```
3. Check error logs in browser console (F12)

---

## FILE LOCATIONS

```
Project Root:
C:\Users\HP\OneDrive\Documents\CIAP_Python\CarbonFootprintCalculator\

Key Files:
- db.sqlite3              ← Database file
- manage.py              ← Django management tool
- requirements.txt       ← Packages to install
- setup.bat              ← Quick setup script
- README.md              ← Project documentation

Key Folders:
- venv\                  ← Virtual environment
- calculator\            ← Main app code
- media\                 ← User uploads & charts
- staticfiles\           ← Collected static files
```

---

## RUNNING SETUP SCRIPT (OPTIONAL)

Instead of manual steps, you can use the automated setup:

```powershell
.\setup.bat
```

This script automatically:
1. Checks Python installation
2. Creates virtual environment
3. Activates virtual environment
4. Installs dependencies
5. Runs migrations
6. Collects static files

**Then manually:**
```powershell
python manage.py createsuperuser
python manage.py runserver
```

---

## DEVELOPMENT TIPS

### Auto-reload on Code Changes
- Server automatically reloads when you save files
- Useful for development

### Database Browser
- Use Django admin to browse database
- Visit http://localhost:8000/admin/

### Debug Mode
- DEBUG = True in settings.py (already set)
- Shows detailed error pages
- NEVER set DEBUG = True in production

### Creating Test Data
```powershell
python manage.py shell

# In Python shell:
from django.contrib.auth.models import User
from calculator.models import CarbonFootprint

user = User.objects.get(username='testuser')
# Create test calculation
```

---

## NEXT STEPS

1. **Explore the UI** - Navigate through all pages
2. **Create test data** - Use the admin panel to create test calculations
3. **Customize** - Modify colors, text, or add features
4. **Deploy** - When ready, set up on actual web server

---

## GETTING HELP

1. Check README.md in project root
2. Review Django docs: https://docs.djangoproject.com/
3. Check error messages in browser (F12 DevTools)
4. Look in server console for error details

---

## SUCCESS INDICATORS

✅ Virtual environment activated (see `(venv)` in terminal)
✅ `db.sqlite3` file created
✅ Server running at http://localhost:8000/
✅ Can access admin at http://localhost:8000/admin/
✅ Can create user accounts
✅ Can calculate carbon footprint
✅ Can see visualizations

---

**Setup Complete!** You're ready to use the Carbon Footprint Calculator. 🎉
