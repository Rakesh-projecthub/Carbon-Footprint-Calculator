# Carbon Footprint Calculator

## Project Overview

A comprehensive Django web application for calculating and tracking personal carbon footprints, aligned with **SDG-13: Climate Action**. This project is designed for academic submission and real-world deployment.

### Key Features
- ✅ User authentication (signup/login/logout)
- ✅ Carbon footprint calculation with 5 emission sources
- ✅ Personalized reduction suggestions
- ✅ Interactive visualizations (pie charts, bar charts, trend charts)
- ✅ User dashboard with history
- ✅ Community comparison statistics
- ✅ Django admin panel
- ✅ Responsive web interface
- ✅ Database persistence with SQLite

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Python 3.8+ |
| Framework | Django 4.2 |
| Database | SQLite3 |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |
| Visualization | Matplotlib |
| Data Processing | NumPy, Pandas |
| Authentication | Django built-in |

---

## Project Structure

```
CarbonFootprintCalculator/
│
├── carbonfootprint/                 # Django project settings
│   ├── __init__.py
│   ├── settings.py                  # Project configuration
│   ├── urls.py                      # Main URL routing
│   └── wsgi.py                      # WSGI application
│
├── calculator/                      # Main Django app
│   ├── migrations/                  # Database migrations
│   ├── static/                      # Static files
│   │   ├── css/
│   │   │   └── style.css           # Custom CSS
│   │   ├── js/
│   │   │   └── script.js           # Custom JavaScript
│   │   └── images/                 # Static images
│   ├── templates/                   # HTML templates
│   │   └── calculator/
│   │       ├── base.html           # Base template
│   │       ├── home.html           # Homepage
│   │       ├── login.html          # Login page
│   │       ├── signup.html         # Registration page
│   │       ├── dashboard.html      # User dashboard
│   │       ├── form.html           # Carbon calculation form
│   │       ├── result.html         # Results page
│   │       ├── visualize.html      # Visualization page
│   │       ├── comparison.html     # Comparison page
│   │       ├── about_sdg.html      # SDG-13 information
│   │       └── confirm_delete.html # Delete confirmation
│   ├── models.py                    # Database models
│   ├── forms.py                     # Django forms
│   ├── views.py                     # View logic
│   ├── urls.py                      # App URL routing
│   ├── admin.py                     # Admin configuration
│   ├── apps.py                      # App configuration
│   ├── utils.py                     # Utility functions
│   └── visualization.py             # Matplotlib utilities
│
├── media/                           # Generated files (charts)
│   └── charts/
│
├── manage.py                        # Django management script
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

---

## Installation & Setup Guide

### Step 1: Check Python Installation

```powershell
python --version
```

**Required:** Python 3.8 or higher

---

### Step 2: Create Project Directory

```powershell
cd C:\Users\HP\OneDrive\Documents\CIAP_Python
cd CarbonFootprintCalculator
```

---

### Step 3: Create Virtual Environment

```powershell
python -m venv venv
```

---

### Step 4: Activate Virtual Environment

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# If you get execution policy error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Expected output:** You should see `(venv)` prefix in your terminal

---

### Step 5: Install Dependencies

```powershell
pip install -r requirements.txt
```

**What gets installed:**
- Django 4.2.0 - Web framework
- Pillow 10.0.0 - Image processing
- NumPy 1.24.3 - Numerical computing
- Pandas 2.0.3 - Data analysis
- Matplotlib 3.7.2 - Visualization

---

### Step 6: Apply Database Migrations

```powershell
python manage.py migrate
```

**What this does:**
- Creates SQLite database (db.sqlite3)
- Sets up user authentication tables
- Creates carbon footprint tables

---

### Step 7: Create Superuser (Admin Account)

```powershell
python manage.py createsuperuser
```

**Prompts:**
```
Username: admin
Email: admin@example.com
Password: (enter secure password)
Password (again): (confirm)
```

---

### Step 8: Collect Static Files

```powershell
python manage.py collectstatic --noinput
```

---

### Step 9: Run Development Server

```powershell
python manage.py runserver
```

**Expected output:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

---

## Accessing the Application

### Main Application
- **Homepage:** http://localhost:8000/
- **Dashboard:** http://localhost:8000/dashboard/ (requires login)
- **Calculate:** http://localhost:8000/calculate/
- **Comparison:** http://localhost:8000/comparison/
- **SDG-13 Info:** http://localhost:8000/about-sdg/

### Admin Panel
- **Admin URL:** http://localhost:8000/admin/
- **Login with superuser credentials**

---

## Features Explanation

### 1. Authentication System

**Files:** `forms.py`, `views.py` (signup, login_view, logout_view)

- User registration with email validation
- Secure password handling
- Session management
- Login-required decorators for protected pages

**Data Flow:**
```
Registration Form → Validation → User Model → Database
Login → Authentication → Session → Dashboard
```

---

### 2. Carbon Calculation

**Files:** `models.py` (calculate_emissions method), `utils.py`

**Emission Factors (Indian Standards):**
- Transport: 0.05-0.2 kg CO2/km based on vehicle type
- Electricity: 0.75 kg CO2/kWh (multiplied by 52 weeks)
- Food: 2.5-5.5 kg CO2/day based on diet type
- Water: 0.4 kg CO2 per unit usage
- Waste: 0.5 kg CO2/kg waste

**Calculation Formula:**
```
Total Emission = (Transport + Electricity + Food + Water + Waste) × Region Multiplier

Region Multiplier:
- Urban: 1.1
- Semi-Urban: 1.0
- Rural: 0.85
```

---

### 3. Visualization

**File:** `visualization.py`

**Generated Charts:**
1. **Pie Chart** - Category-wise emission breakdown
2. **Bar Chart** - Emission comparison by category
3. **Trend Chart** - Historical emission trends

**Technology:** Matplotlib with non-interactive backend (Agg)

---

### 4. Database Models

**File:** `models.py`

#### CarbonFootprint Model
```python
- user (ForeignKey → User)
- region (Urban/Rural/Semi-Urban)
- transport_km (Float)
- transport_type (Vehicle type)
- electricity_units (Monthly consumption)
- house_type (Apartment/House/etc)
- food_habit (Diet type)
- water_usage (Low/Medium/High)
- waste_generation (kg/week)
- Calculated Fields:
  - transport_emission
  - electricity_emission
  - food_emission
  - water_emission
  - waste_emission
  - total_emission
  - emission_level
```

#### EmissionEstimate Model
```python
- region (Unique)
- avg_transport_km
- avg_electricity_units
- avg_waste_kg
```

---

### 5. Admin Panel

**File:** `admin.py`

**Features:**
- View all user calculations
- Filter by emission level, region, date
- Search by username or email
- Collapsible fieldsets for organization
- Read-only calculated fields

**Access:** http://localhost:8000/admin/

---

## Data Flow Diagram

```
User Signup
    ↓
Authentication
    ↓
Dashboard (View History)
    ↓
Carbon Form (Input Data)
    ↓
Validation
    ↓
Calculation (calculate_emissions)
    ↓
Database (CarbonFootprint Model)
    ↓
Results Page (View Breakdown)
    ↓
Visualization (Matplotlib Charts)
    ↓
Suggestions (get_reduction_suggestions)
    ↓
Comparison (View Statistics)
```

---

## API/URL Endpoints

| URL | Name | Method | Required Auth |
|-----|------|--------|---------------|
| / | home | GET | No |
| /signup/ | signup | GET, POST | No |
| /login/ | login | GET, POST | No |
| /logout/ | logout_view | GET | Yes |
| /dashboard/ | dashboard | GET | Yes |
| /calculate/ | carbon_form | GET, POST | Yes |
| /result/<id>/ | result | GET | Yes |
| /visualize/<id>/ | visualize | GET | Yes |
| /comparison/ | comparison | GET | Yes |
| /delete/<id>/ | delete_record | GET, POST | Yes |
| /about-sdg/ | about_sdg | GET | No |
| /admin/ | admin | GET, POST | Admin |

---

## File-by-File Explanation

### Core Application Files

#### 1. settings.py
- Django configuration
- App registration
- Database settings
- Static/media file configuration
- Security settings

#### 2. models.py
- Database schema definition
- Emission calculation logic
- Model relationships and constraints

#### 3. views.py
- View functions for all pages
- Request/response handling
- Authentication logic
- Data context preparation

#### 4. forms.py
- User input forms
- Data validation
- Form field customization

#### 5. urls.py
- URL pattern mapping
- View association

#### 6. admin.py
- Admin interface configuration
- Model registration
- Display customization

#### 7. visualization.py
- Matplotlib chart generation
- Image export functionality
- Chart styling

#### 8. utils.py
- Helper functions
- Reduction suggestions
- Statistics calculation

---

## Usage Instructions

### For New Users

1. **Register Account**
   - Click "Sign Up" on homepage
   - Enter username, email, and password
   - Click "Create Account"

2. **Calculate Carbon Footprint**
   - Go to Dashboard → "New Calculation"
   - Fill in all required fields
   - Click "Calculate My Footprint"

3. **View Results**
   - See breakdown by category
   - Read personalized suggestions
   - View reduction potential

4. **Visualize Data**
   - Click "View Visualizations"
   - See pie and bar charts
   - Track progress over time

5. **Compare with Community**
   - Go to Dashboard
   - Click "Compare"
   - See community statistics

### For Administrators

1. **Access Admin Panel**
   - Navigate to http://localhost:8000/admin/
   - Login with superuser credentials

2. **View Calculations**
   - See all user calculations
   - Filter by emission level, region, date
   - Search by user

3. **Manage Data**
   - Edit emission estimates
   - Delete invalid records
   - Export data for analysis

---

## Customization Guide

### Change Theme Colors

Edit `calculator/static/css/style.css`:
```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --success-color: #28A745;
}
```

### Update Emission Factors

Edit `calculator/models.py` → `calculate_emissions()` method:
```python
transport_factor = {
    'bicycle': 0,
    'two_wheeler': 0.05,
    'car': 0.2,
    # Modify values as needed
}
```

### Add New Form Fields

1. Edit `calculator/models.py` - Add field to CarbonFootprint model
2. Edit `calculator/forms.py` - Add field to CarbonFootprintForm
3. Run migrations:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

---

## Troubleshooting

### Issue: ModuleNotFoundError: No module named 'django'

**Solution:**
```powershell
pip install Django==4.2.0
```

### Issue: Permission Denied on activate.ps1

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Database locked error

**Solution:**
```powershell
# Delete old database
del db.sqlite3

# Reapply migrations
python manage.py migrate
```

### Issue: Charts not displaying

**Solution:**
1. Check media directory exists: `media/charts/`
2. Verify matplotlib installation:
   ```powershell
   pip install --upgrade matplotlib
   ```
3. Check MEDIA_ROOT in settings.py

---

## Deployment Instructions

### For Windows Server/Production

1. Install Python 3.8+
2. Create virtual environment
3. Install dependencies
4. Change `DEBUG = False` in settings.py
5. Set secure SECRET_KEY
6. Use production web server (Gunicorn + IIS, or Waitress)

### For Linux/Ubuntu

```bash
sudo apt-get install python3 python3-venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
gunicorn carbonfootprint.wsgi
```

---

## Academic Submission Notes

**Suitable for:**
- Final year B.Tech/BCA projects
- Diploma project submissions
- Academic demonstration projects

**Evaluation Criteria Met:**
- ✅ Complete functional application
- ✅ Proper database design
- ✅ User authentication
- ✅ Data visualization
- ✅ Error handling
- ✅ Code documentation
- ✅ Responsive UI
- ✅ Real-world applicability
- ✅ Alignment with SDG-13

---

## References

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [Matplotlib Documentation](https://matplotlib.org/)
- [UN SDG-13 Climate Action](https://sdgs.un.org/goals/goal13)
- [Greenhouse Gas Emission Factors](https://ghgprotocol.org/)

---

## License

This project is provided for educational purposes.

---

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review Django documentation
3. Contact your instructor

---

**Project Created:** 2024
**Version:** 1.0.0
**Status:** Production Ready ✅
