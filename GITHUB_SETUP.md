# 🚀 GitHub Setup Checklist

Follow these steps to push your project to GitHub.

---

## ✅ Step 1: Verify .gitignore

The root `.gitignore` is already created and includes:
- ✅ `.env` files (NEVER commit these!)
- ✅ `node_modules/`
- ✅ `venv/`
- ✅ Data uploads/cache
- ✅ IDE files

**IMPORTANT**: Check that your `.env` file is NOT tracked:
```bash
git status
```

If `.env` shows up, it's being tracked. Remove it:
```bash
git rm --cached .env
git rm --cached civic-saarthi/backend/.env
```

---

## ✅ Step 2: Create .env.example Files

Create these files (they're safe to commit):

### `civic-saarthi/backend/.env.example`
```bash
# ==== BACKEND ====
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=ap-south-1

GROQ_API_KEY=

# Optional:
# WHISPER_API_KEY=
```

---

## ✅ Step 3: Initialize Git Repository

```bash
# Navigate to project root
cd C:\Users\ASUS\aiforbharat_final

# Initialize git (if not already done)
git init

# Add all files
git add .

# Check what will be committed (VERIFY NO .env FILES!)
git status

# First commit
git commit -m "Initial commit: CivicSaarthi AI Assistant"
```

---

## ✅ Step 4: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `civic-saarthi` (or your preferred name)
3. Description: "AI-powered civic information assistant for Indian citizens"
4. Set to **Public** (for hackathon submission)
5. **DO NOT** initialize with README (you already have one)
6. Click "Create repository"

---

## ✅ Step 5: Connect and Push

```bash
# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/civic-saarthi.git

# Rename main branch (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

---

## ✅ Step 6: Verify on GitHub

Check your repository:
- ✅ No `.env` files visible
- ✅ All code files present
- ✅ README.md displays correctly
- ✅ Folder structure looks good

---

## 🔒 Security Checklist

Before pushing, verify:

- [ ] `.env` file is NOT in repository
- [ ] `.env.example` exists (without real keys)
- [ ] No API keys in code files
- [ ] No passwords in code
- [ ] `node_modules/` is ignored
- [ ] `venv/` is ignored
- [ ] Data uploads are ignored

---

## 📝 Optional: Add GitHub Actions

Create `.github/workflows/test.yml`:

```yaml
name: Test

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          cd civic-saarthi/backend
          pip install -r requirements.txt
      - name: Test imports
        run: |
          cd civic-saarthi/backend
          python -c "import backend.main; print('✅ Imports OK')"
```

---

## 🎯 Quick Commands Summary

```bash
# Check what will be committed
git status

# Add all files
git add .

# Commit
git commit -m "Your commit message"

# Push
git push origin main
```

---

## ⚠️ If You Already Have a Repo

If you already initialized git and want to reset:

```bash
# Remove existing git (careful!)
rm -rf .git

# Start fresh
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/repo.git
git push -u origin main
```

---

## ✅ Done!

Your project is now on GitHub and ready for:
- ✅ Hackathon submission
- ✅ Collaboration
- ✅ Deployment
- ✅ Showcasing

**Remember**: Never commit `.env` files with real API keys!
