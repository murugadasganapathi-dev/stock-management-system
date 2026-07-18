# Production Configuration for Stock Management System

## **🚀 Step-by-Step Deployment**

### **1. Update flask_app.py for Production**

Replace the last lines:
```python
# BEFORE (Development):
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# AFTER (Production):
if __name__ == '__main__':
    import os
    debug = os.environ.get('FLASK_DEBUG', 'False') == 'True'
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=debug, host='0.0.0.0', port=port)
```

### **2. Generate Secret Key**

```python
import secrets
secret_key = secrets.token_hex(32)
print(f"SECRET_KEY = '{secret_key}'")
```

Save this key and use in production environment.

### **3. Create .gitignore**

```
*.pyc
__pycache__/
.env
*.xlsx
.DS_Store
.vscode/
venv/
```

### **4. Initialize Git**

```bash
cd e:\muthu\viji\stockmanagementsystem
git init
git add .
git commit -m "Initial commit"
git branch -M main
```

### **5. Push to GitHub**

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

---

## **☁️ Deploy to Heroku**

### **Step 1: Install Heroku CLI**
https://devcenter.heroku.com/articles/heroku-cli

### **Step 2: Login**
```bash
heroku login
```

### **Step 3: Create App**
```bash
heroku create your-app-name
```

### **Step 4: Set Environment Variables**
```bash
heroku config:set FLASK_DEBUG=False
heroku config:set SECRET_KEY=your-secret-key
```

### **Step 5: Deploy**
```bash
git push heroku main
```

### **Step 6: View App**
```bash
heroku open
```

### **View Logs**
```bash
heroku logs --tail
```

---

## **☁️ Deploy to PythonAnywhere**

### **Step 1: Create Account**
- Visit: https://www.pythonanywhere.com
- Sign up (free account available)

### **Step 2: Upload via Web**
1. Files → Create folder
2. Upload all files
3. Set working directory

### **Step 3: Create Web App**
1. Web → Add new web app
2. Choose Python 3.10
3. Choose Flask
4. Point to `/path/to/flask_app.py`

### **Step 4: Configure WSGI**
Edit WSGI configuration to include:
```python
import sys
import os
path = '/home/yourusername/stock_management'
if path not in sys.path:
    sys.path.append(path)

from flask_app import app as application
```

### **Step 5: Reload**
Click "Reload" button

### **Step 6: Access**
`https://yourusername.pythonanywhere.com`

---

## **☁️ Deploy to Render**

### **Step 1: Create Account**
- Visit: https://render.com
- Sign up with GitHub

### **Step 2: Create Web Service**
1. New Web Service
2. Connect GitHub repository
3. Configure:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn flask_app:app`

### **Step 3: Deploy**
- Automatic on GitHub push

---

## **📊 Comparison Table**

| Platform | Price | Ease | Setup Time | Best For |
|----------|-------|------|-----------|----------|
| Heroku | Free/Paid | Easy | 15 min | Startups |
| PythonAnywhere | Free/Paid | Very Easy | 10 min | Beginners |
| Render | Free/Paid | Easy | 15 min | Modern apps |
| AWS | Free/Paid | Hard | 45 min | Enterprise |

---

## **✅ Final Checklist**

- [ ] Update SECRET_KEY
- [ ] Set debug=False
- [ ] Test locally
- [ ] All files included
- [ ] requirements.txt updated
- [ ] Procfile created
- [ ] .gitignore created
- [ ] Git repository initialized
- [ ] Choose deployment platform
- [ ] Create account on platform
- [ ] Deploy
- [ ] Test live application

---

## **🎯 Recommended: Deploy to Heroku**

**Fastest way to get online:**

```bash
# 1. Install Heroku CLI
# 2. Create account at heroku.com
# 3. Run these commands:

heroku login
heroku create your-app-name
heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')
git push heroku main
heroku open
```

**Done! Your app is live!** 🎉

---

## **💰 Cost Comparison**

| Platform | Free Tier | Limits |
|----------|-----------|--------|
| Heroku | Yes | 550 hrs/month |
| PythonAnywhere | Yes | 100MB disk |
| Render | Yes | 0.5GB RAM |
| AWS | Yes (1 year) | Limited |

---

Your application is production-ready! Choose your platform and deploy! 🚀
