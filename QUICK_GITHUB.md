# 🚀 Quick GitHub Setup (5 Minutes)

## Step 1: Create .env.example (IMPORTANT!)

Create this file manually: `civic-saarthi/backend/.env.example`

```bash
# ==== BACKEND ====
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=ap-south-1

GROQ_API_KEY=
```

**Why?** This shows what environment variables are needed without exposing your real keys.

---

## Step 2: Initialize Git

```powershell
# Navigate to project root
cd C:\Users\ASUS\aiforbharat_final

# Initialize git
git init

# Add all files
git add .

# Check what will be committed (VERIFY NO .env FILES!)
git status
```

**⚠️ CRITICAL**: If you see `.env` in the list, remove it:
```bash
git rm --cached .env
git rm --cached civic-saarthi/backend/.env
```

---

## Step 3: First Commit

```bash
git commit -m "Initial commit: CivicSaarthi AI Assistant - Hackathon Project"
```

---

## Step 4: Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `civic-saarthi` (or your choice)
3. Description: "AI-powered civic information assistant for Indian citizens"
4. Set to **Public**
5. **DO NOT** check "Initialize with README"
6. Click **"Create repository"**

---

## Step 5: Connect and Push

```bash
# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/civic-saarthi.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

---

## ✅ Verify on GitHub

Check:
- ✅ No `.env` files visible
- ✅ README.md displays
- ✅ All code files present
- ✅ Folder structure correct

---

## 🔒 Security Checklist

Before pushing, make sure:
- [ ] `.env` is NOT tracked (check `git status`)
- [ ] `.env.example` exists (safe to commit)
- [ ] No API keys in code files
- [ ] `node_modules/` is ignored
- [ ] `venv/` is ignored

---

## 🎯 That's It!

Your project is now on GitHub and ready for:
- ✅ Hackathon submission
- ✅ Judges to review
- ✅ Deployment
- ✅ Collaboration

**Need help?** Check `GITHUB_SETUP.md` for detailed instructions.
