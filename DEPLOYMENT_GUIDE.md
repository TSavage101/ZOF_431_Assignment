# 🚀 Deployment Guide - ZOF Solver

## Complete Step-by-Step Deployment Instructions

---

## Prerequisites

- ✅ All project files complete
- ✅ GitHub account
- ✅ Hosting platform account (Render.com or PythonAnywhere)

---

## Method 1: Deploy to Render.com (Recommended - Free Tier)

### Step 1: Prepare GitHub Repository

1. **Create GitHub Repository:**
   ```bash
   # Navigate to your project folder
   cd CSC431-Assignment
   
   # Initialize git
   git init
   
   # Add all files
   git add .
   
   # Commit
   git commit -m "Initial commit - ZOF Solver Project"
   ```

2. **Create repository on GitHub.com:**
   - Go to https://github.com
   - Click "New repository"
   - Name it: `ZOF_Project` or any name you prefer
   - Make it Public
   - Don't initialize with README (we already have one)
   - Click "Create repository"

3. **Push to GitHub:**
   ```bash
   # Add remote (replace with your URL)
   git remote add origin https://github.com/YOUR_USERNAME/ZOF_Project.git
   
   # Push code
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy to Render

1. **Sign Up/Login:**
   - Go to https://render.com
   - Sign up (can use GitHub account)
   - Verify your email

2. **Create New Web Service:**
   - Click "New +" button (top right)
   - Select "Web Service"

3. **Connect Repository:**
   - Click "Connect account" if needed
   - Select your `ZOF_Project` repository
   - Click "Connect"

4. **Configure Service:**
   ```
   Name: zof-solver (or any name)
   Region: Choose closest to you
   Branch: main
   Root Directory: (leave blank)
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app
   ```

5. **Select Plan:**
   - Choose "Free" tier
   - Click "Create Web Service"

6. **Wait for Deployment:**
   - Render will install dependencies
   - Build the application
   - Start the server
   - This takes 5-10 minutes

7. **Get Your URL:**
   - Once deployed, you'll see: "Your service is live 🎉"
   - Copy the URL: `https://zof-solver-xxxx.onrender.com`

8. **Test Your Deployment:**
   - Open the URL in your browser
   - Test all 6 methods
   - Verify everything works

### Step 3: Update Deployment File

Edit `ZOF_hosted_webGUI_link.txt`:

```
===============================================
ZERO OF FUNCTIONS (ZOF) SOLVER
Web GUI Deployment Information
===============================================

Name: [Your Full Name]
Matric Number: [Your Matric Number]

Live URL: https://zof-solver-xxxx.onrender.com
GitHub Repository: https://github.com/YOUR_USERNAME/ZOF_Project

===============================================
```

Save and commit:
```bash
git add ZOF_hosted_webGUI_link.txt
git commit -m "Update deployment URL"
git push
```

---

## Method 2: Deploy to PythonAnywhere

### Step 1: Sign Up

1. Go to https://www.pythonanywhere.com
2. Click "Start running Python online in less than a minute"
3. Choose "Beginner" (Free) account
4. Complete registration

### Step 2: Upload Files

**Option A: Upload Manually**
1. Click "Files" tab
2. Navigate to `/home/yourusername/`
3. Create folder: `ZOF_Project`
4. Upload all files:
   - ZOF_CLI.py
   - app.py
   - requirements.txt
   - templates/index.html
   - etc.

**Option B: Clone from GitHub**
1. Click "Consoles" tab
2. Start a new "Bash" console
3. Clone repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/ZOF_Project.git
   cd ZOF_Project
   ```

### Step 3: Install Dependencies

In the Bash console:
```bash
pip3 install --user -r requirements.txt
```

### Step 4: Create Web App

1. Click "Web" tab
2. Click "Add a new web app"
3. Click "Next" (choose domain)
4. Select "Manual configuration"
5. Choose "Python 3.10"
6. Click "Next"

### Step 5: Configure WSGI

1. In "Web" tab, find "Code" section
2. Click on WSGI configuration file link
3. Delete all content and replace with:

```python
import sys
import os

# Add your project directory
project_home = '/home/yourusername/ZOF_Project'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import flask app
from app import app as application
```

4. Save file (Ctrl+S)

### Step 6: Set Virtual Environment (if needed)

1. In "Web" tab, find "Virtualenv" section
2. If you created a venv, enter path:
   ```
   /home/yourusername/ZOF_Project/venv
   ```

### Step 7: Reload Web App

1. Scroll to top of "Web" tab
2. Click big green "Reload" button
3. Wait a moment

### Step 8: Test Deployment

1. Your URL: `https://yourusername.pythonanywhere.com`
2. Open in browser
3. Test all methods
4. Verify functionality

### Step 9: Update Deployment File

```
Live URL: https://yourusername.pythonanywhere.com
GitHub Repository: https://github.com/YOUR_USERNAME/ZOF_Project
```

---

## Method 3: Alternative - Streamlit Cloud

If you want to convert to Streamlit (simpler deployment):

### Step 1: Create Streamlit Version

Create `streamlit_app.py` (I can help with this if needed)

### Step 2: Deploy

1. Go to https://streamlit.io/cloud
2. Sign in with GitHub
3. Click "New app"
4. Select repository
5. Main file: `streamlit_app.py`
6. Deploy!

---

## 🧪 Testing Your Deployment

### Test Checklist:

1. ✅ **Homepage loads**
   - No errors
   - UI displays correctly
   - All elements visible

2. ✅ **Bisection Method**
   ```
   Function: x**3 - x - 2
   a: 1, b: 2
   Expected: ~1.521
   ```

3. ✅ **Regula Falsi Method**
   ```
   Function: x**3 - x - 2
   a: 1, b: 2
   Expected: ~1.521
   ```

4. ✅ **Secant Method**
   ```
   Function: x**2 - 4
   x0: 1, x1: 3
   Expected: 2.0
   ```

5. ✅ **Newton-Raphson Method**
   ```
   Function: cos(x) - x
   x0: 1
   Expected: ~0.739
   ```

6. ✅ **Fixed Point Method**
   ```
   Function: sqrt(2)
   x0: 1
   Expected: ~1.414
   ```

7. ✅ **Modified Secant Method**
   ```
   Function: x**3 - x - 2
   x0: 1.5, delta: 0.01
   Expected: ~1.521
   ```

---

## 🐛 Troubleshooting

### Render.com Issues:

**Build Failed:**
- Check `requirements.txt` is present
- Verify Python version compatibility
- Check logs for specific errors

**App Not Starting:**
- Verify start command: `gunicorn app:app`
- Check that `app.py` has `app = Flask(__name__)`
- Review application logs

**502 Bad Gateway:**
- App is still starting (wait 1-2 minutes)
- Check logs for errors
- Verify gunicorn is installed

### PythonAnywhere Issues:

**Import Errors:**
- Reinstall requirements: `pip3 install --user -r requirements.txt`
- Check Python version in Web tab
- Verify file paths in WSGI config

**WSGI Configuration Error:**
- Double-check username in paths
- Ensure `from app import app as application`
- Save file after editing

**Static Files Not Loading:**
- PythonAnywhere might need static file configuration
- Add in Web tab → Static files section
- URL: `/static/`, Directory: `/home/user/ZOF_Project/static/`

---

## 📝 Important Notes

### Free Tier Limitations:

**Render.com:**
- Sleeps after 15 min of inactivity
- Cold start takes 30-60 seconds
- Perfect for assignments/demos

**PythonAnywhere:**
- Always running (no sleep)
- Limited CPU seconds
- Perfect for persistent demos

### Best Practices:

1. **Test Locally First:**
   ```bash
   python app.py
   # Test at localhost:5000
   ```

2. **Keep Dependencies Updated:**
   - Use specific versions in requirements.txt
   - Test with same versions locally

3. **Monitor Logs:**
   - Check deployment platform logs
   - Look for errors or warnings

4. **Security:**
   - Never commit sensitive data
   - Use environment variables for secrets
   - Keep `.gitignore` updated

---

## ✅ Post-Deployment Checklist

1. ⬜ Application deployed successfully
2. ⬜ Live URL accessible
3. ⬜ All 6 methods tested and working
4. ⬜ UI displays correctly
5. ⬜ No console errors
6. ⬜ GitHub repository public
7. ⬜ `ZOF_hosted_webGUI_link.txt` updated with:
   - Name
   - Matric number
   - Live URL
   - GitHub URL
8. ⬜ README.md pushed to GitHub
9. ⬜ All files in repository
10. ⬜ Ready for submission

---

## 🎉 Success!

Once deployed and tested:

1. **Update** `ZOF_hosted_webGUI_link.txt`
2. **Commit** changes to GitHub
3. **Download** project folder
4. **Submit** to Scorac.com

---

## 📞 Need Help?

**Common Resources:**
- Render Docs: https://render.com/docs
- PythonAnywhere Help: https://help.pythonanywhere.com
- Flask Docs: https://flask.palletsprojects.com
- Gunicorn Docs: https://docs.gunicorn.org

**Quick Debug Commands:**

```bash
# Test locally
python app.py

# Test with gunicorn
gunicorn app:app

# Check Python version
python --version

# List installed packages
pip list
```

---

**Good luck with your deployment! 🚀**

