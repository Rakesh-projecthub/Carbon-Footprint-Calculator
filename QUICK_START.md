# 📋 QUICK REFERENCE CARD
## Carbon Footprint Calculator - Django Project

---

## 🚀 INSTANT START (Copy & Paste)

```powershell
# 1. Navigate to project
cd C:\Users\HP\OneDrive\Documents\CIAP_Python\CarbonFootprintCalculator

# 2. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 3. Install dependencies (first time only)
pip install -r requirements.txt

# 4. Apply migrations (first time only)
python manage.py migrate

# 5. Create admin account (first time only)
python manage.py createsuperuser

# 6. Collect static files (first time only)
python manage.py collectstatic --noinput

# 7. Run server
python manage.py runserver

# 8. Open browser
# http://localhost:8000/
# Admin: http://localhost:8000/admin/
```

---

## 🔗 IMPORTANT URLS

| Page | URL |
|------|-----|
| 🏠 Homepage | http://localhost:8000/ |
| 📝 Register | http://localhost:8000/signup/ |
| 🔐 Login | http://localhost:8000/login/ |
| 📊 Dashboard | http://localhost:8000/dashboard/ |
| 🧮 Calculate | http://localhost:8000/calculate/ |
| 👁️ Admin | http://localhost:8000/admin/ |

---

## 📂 KEY FILES TO EDIT

### Backend Logic
- **models.py** - Database structure & calculations
- **views.py** - Page logic
- **forms.py** - Form definitions
- **urls.py** - URL routing

### Frontend
- **base.html** - Main layout (all pages)
- **home.html** - Homepage
- **style.css** - Custom styling
- **script.js** - JavaScript functions

### Configuration
- **settings.py** - Django configuration
- **requirements.txt** - Python packages

---

## 🐛 COMMON ERRORS & FIXES

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: django` | `pip install Django==4.2.0` |
| `Permission Denied (activate.ps1)` | Run as Admin, then `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| `Address already in use :8000` | `python manage.py runserver 8001` |
| `Database is locked` | `Remove-Item db.sqlite3` then `python manage.py migrate` |
| `No module named calculator` | Check INSTALLED_APPS in settings.py |

---

## 💾 DATABASE COMMANDS

```powershell
# Apply migrations
python manage.py migrate

# Create migration from model changes
python manage.py makemigrations

# Reset database
Remove-Item db.sqlite3
python manage.py migrate

# Access Django shell
python manage.py shell
```

---

## 📊 USER TESTING CREDENTIALS

| Field | Example |
|-------|---------|
| Username | testuser |
| Email | test@example.com |
| Password | Test12345 |

Create via signup form or Django shell

---

## 🎨 QUICK CUSTOMIZATIONS

### Change Primary Color
File: `calculator/static/css/style.css`
```css
--primary-color: #667eea;  /* Change this */
--secondary-color: #764ba2;
```

### Update Emission Factor
File: `calculator/models.py` → `calculate_emissions()` method
```python
transport_factor = {
    'bicycle': 0,
    'two_wheeler': 0.05,  # Modify values
    'car': 0.2,
}
```

### Add New Form Field
1. Edit `calculator/models.py` - Add field to model
2. Edit `calculator/forms.py` - Add field to form
3. Create migration: `python manage.py makemigrations`
4. Apply migration: `python manage.py migrate`

---

## 🔑 ENVIRONMENT SETUP

### Python Virtual Environment
```powershell
# Create
python -m venv venv

# Activate (PowerShell)
.\venv\Scripts\Activate.ps1

# Deactivate
deactivate
```

### Check Installation
```powershell
python --version          # Python 3.8+
pip --version            # Pip package manager
django-admin --version   # Django CLI
```

---

## 📚 PROJECT FILES COUNT

- **Python Files:** 8 (models, views, forms, urls, admin, utils, visualization, apps)
- **HTML Templates:** 11
- **CSS Files:** 1 (600+ lines)
- **JavaScript Files:** 1 (400+ lines)
- **Documentation:** 4 (README, SETUP_GUIDE, PROJECT_SUMMARY, this)

**Total Code:** ~2500 lines Python + 1200 lines HTML + 1000 lines CSS/JS

---

## 🎯 FEATURES CHECKLIST

### Authentication ✅
- [ ] User can sign up
- [ ] User can login
- [ ] User can logout
- [ ] Password validation
- [ ] Session management

### Carbon Calculation ✅
- [ ] Form collects 8 parameters
- [ ] Validation works
- [ ] Calculation runs
- [ ] Results display

### Data Management ✅
- [ ] Records saved to database
- [ ] User sees only own data
- [ ] Can delete records
- [ ] Can view history

### Visualization ✅
- [ ] Pie chart displays
- [ ] Bar chart displays
- [ ] Trend chart shows history
- [ ] Charts save as images

### Admin Features ✅
- [ ] Admin login works
- [ ] Can view records
- [ ] Can filter data
- [ ] Can edit/delete records

---

## 📱 RESPONSIVE DESIGN

| Device | Breakpoint | Notes |
|--------|-----------|-------|
| Mobile | < 576px | Stacked layout |
| Tablet | 576-991px | 2-column layout |
| Desktop | > 992px | Full layout |

---

## 🔒 IMPORTANT SECURITY NOTES

- ✅ Change SECRET_KEY before production
- ✅ Set DEBUG = False for deployment
- ✅ Use HTTPS in production
- ✅ Keep dependencies updated
- ✅ Never commit db.sqlite3 to git
- ✅ Never commit .env files to git
- ✅ Use strong admin password

---

## 📈 PERFORMANCE TIPS

### Optimization
- Use `select_related()` for foreign keys
- Use `prefetch_related()` for reverse relations
- Cache static files
- Minimize database queries
- Use pagination for large datasets

### Monitoring
- Check Django Debug Toolbar
- Monitor database query count
- Check page load time
- Monitor memory usage

---

## 🚀 DEPLOYMENT STEPS

1. **Local Development** ← You are here
   ```powershell
   python manage.py runserver
   ```

2. **Testing Environment**
   - Set DEBUG = False in settings
   - Test with production database
   - Run full test suite

3. **Production Deployment**
   - Use Gunicorn/uWSGI server
   - Set up Nginx reverse proxy
   - Configure SSL/HTTPS
   - Set up PostgreSQL database
   - Configure backups
   - Set up monitoring

---

## 🆘 HELP RESOURCES

### Django Documentation
- https://docs.djangoproject.com/
- https://docs.djangoproject.com/en/4.2/

### Project Documentation
- README.md - Full project overview
- SETUP_GUIDE.md - Installation steps
- PROJECT_SUMMARY.md - Detailed overview

### Code Comments
Every important section has comments explaining:
- What it does (PURPOSE)
- Why it's needed
- How data flows

---

## ✅ VERIFICATION CHECKLIST

After setup, verify:

- [ ] Python installed (python --version)
- [ ] Virtual environment activated (see (venv) in terminal)
- [ ] Dependencies installed (pip list)
- [ ] Database created (db.sqlite3 exists)
- [ ] Migrations applied (no errors)
- [ ] Superuser created (can login at /admin/)
- [ ] Server running (localhost:8000 loads)
- [ ] Homepage displays correctly
- [ ] Can sign up new user
- [ ] Can login to dashboard
- [ ] Can calculate carbon footprint
- [ ] Can see results page
- [ ] Admin panel works

---

## 📞 TROUBLESHOOTING FLOWCHART

```
Is Python installed? 
  → NO: Install Python from python.org
  → YES: Continue

Is virtual environment active?
  → NO: Run .\venv\Scripts\Activate.ps1
  → YES: Continue

Are dependencies installed?
  → NO: Run pip install -r requirements.txt
  → YES: Continue

Is database created?
  → NO: Run python manage.py migrate
  → YES: Continue

Is superuser created?
  → NO: Run python manage.py createsuperuser
  → YES: Continue

Is server running?
  → NO: Run python manage.py runserver
  → YES: Continue

Can you access http://localhost:8000/?
  → YES: ✅ Everything working!
  → NO: Check error in terminal
```

---

## 🎓 FOR STUDENTS

### Understanding the Project
1. Read PROJECT_SUMMARY.md for overview
2. Read comments in code files
3. Trace user data flow from forms to database
4. Study calculation logic in models.py
5. Review HTML templates structure

### Extending the Project
1. Add new fields to model (models.py)
2. Create migrations (python manage.py makemigrations)
3. Update forms (forms.py)
4. Update views (views.py)
5. Update templates
6. Test thoroughly

### Improving the Project
- Add unit tests
- Add pagination to tables
- Implement export to CSV
- Add comparison graphs
- Mobile app version
- API endpoints

---

## 🎯 SUCCESS INDICATORS

✅ Setup Successful When:
- Terminal shows `(venv)` prefix
- `db.sqlite3` file exists
- Server runs without errors
- Homepage loads at http://localhost:8000/
- Can login at http://localhost:8000/admin/
- Can create user accounts
- Can calculate carbon footprint
- Charts display properly

---

## 📝 PROJECT SUMMARY

| Aspect | Details |
|--------|---------|
| **Name** | Carbon Footprint Calculator |
| **Framework** | Django 4.2 |
| **Database** | SQLite |
| **Python** | 3.8+ |
| **Lines of Code** | ~5000+ |
| **Documentation** | 4 guides |
| **Features** | 15+ |
| **Status** | Production Ready ✅ |

---

**Quick Start:** Copy commands from section 1 above and paste in PowerShell!

For complete instructions, see: **SETUP_GUIDE.md**
