#!/bin/bash
# Quick Deployment Script for Stock Management System

echo "=========================================="
echo "  Stock Management System - Quick Deploy"
echo "=========================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Install from: https://git-scm.com/"
    exit 1
fi

echo "📦 Step 1: Initialize Git Repository"
git init
git add .
git commit -m "Stock Management System - Initial Commit"
git branch -M main

echo ""
echo "✅ Git repository initialized!"
echo ""

echo "📋 Next Steps:"
echo ""
echo "OPTION A: Deploy to Heroku"
echo "  1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli"
echo "  2. Run: heroku login"
echo "  3. Run: heroku create your-app-name"
echo "  4. Run: git push heroku main"
echo "  5. Your app will be live!"
echo ""

echo "OPTION B: Deploy to PythonAnywhere"
echo "  1. Go to: https://www.pythonanywhere.com"
echo "  2. Create account (free)"
echo "  3. Upload all files"
echo "  4. Create web app"
echo "  5. Your app will be live!"
echo ""

echo "OPTION C: Deploy to Render"
echo "  1. Push to GitHub: git push -u origin main"
echo "  2. Go to: https://render.com"
echo "  3. Connect GitHub repo"
echo "  4. Create web service"
echo "  5. Your app will be live!"
echo ""

echo "=========================================="
echo "  Repository Ready! Choose deployment option above."
echo "=========================================="
