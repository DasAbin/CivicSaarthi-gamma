# 📋 Manual Setup Checklist for CivicSaarthi

Follow these steps to complete the setup and deploy your project.

---

## ✅ STEP 1: Create Environment Files

### 1.1 Create `.env.example` (in `civic-saarthi/` folder)

Create file: `civic-saarthi/.env.example`

```bash
# ==== BACKEND ====
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=ap-south-1

GROQ_API_KEY=

# Optional:
# WHISPER_API_KEY=
```

### 1.2 Create `.env` (in `civic-saarthi/` folder)

Create file: `civic-saarthi/.env` (DO NOT commit this to git!)

```bash
# ==== BACKEND ====
AWS_ACCESS_KEY_ID=your_actual_aws_key_here
AWS_SECRET_ACCESS_KEY=your_actual_aws_secret_here
AWS_REGION=ap-south-1

GROQ_API_KEY=your_actual_groq_key_here
```

**Where to get keys:**
- **Groq API**: https://console.groq.com/keys
- **AWS Keys**: AWS Console → IAM → Create Access Key (needs Transcribe + Polly permissions)

---

## ✅ STEP 2: Install Backend Dependencies

```bash
cd civic-saarthi/backend
pip install -r requirements.txt
```

**Note**: This will take 5-10 minutes (downloads ML models).

---

## ✅ STEP 3: Install Frontend Dependencies

```bash
cd ui
npm install
```

---

## ✅ STEP 4: Test Locally

### 4.1 Start Backend

```bash
cd civic-saarthi/backend
python run.py
```

**Expected output:**
```
🚀 CivicSaarthi API starting up...
📁 Data directories initialized
✅ API ready to accept requests
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Test**: Open http://localhost:8000 - should see `{"message": "CivicSaarthi API is running"}`

### 4.2 Start Frontend (in new terminal)

```bash
cd ui
npm run dev
```

**Expected output:**
```
  VITE v7.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Test**: Open http://localhost:5173 - should see CivicSaarthi UI

---

## ✅ STEP 5: Test All Features

### 5.1 Text Query
- Type: "Explain Ayushman Bharat"
- Should get answer + sources

### 5.2 PDF Upload
- Upload any PDF from sidebar
- Should see "PDF processed" toast
- Then ask: "What's in this PDF?"

### 5.3 Image Upload
- Upload an image with text
- Should process and make searchable

### 5.4 Voice Query
- Click "Start Recording"
- Speak in Hindi/English
- Should transcribe and answer

### 5.5 Mode Switching
- Try "Explain Simply" mode
- Try "Eligibility Checker" mode

---

## ✅ STEP 6: Fix Dockerfile Path (if needed)

The Dockerfile is at root. Verify it copies correctly:

```dockerfile
COPY civic-saarthi/backend ./backend
COPY civic-saarthi/backend/requirements.txt ./requirements.txt
```

If deploying, ensure paths match your structure.

---

## ✅ STEP 7: Deploy Backend

### Option A: Render.com (Recommended)

1. Go to https://render.com
2. New → Web Service
3. Connect GitHub repo
4. Settings:
   - **Build Command**: `pip install -r civic-saarthi/backend/requirements.txt`
   - **Start Command**: `cd civic-saarthi/backend && python run.py`
   - **Environment Variables**: Add all from `.env`
5. Deploy

### Option B: Railway.app

1. Go to https://railway.app
2. New Project → Deploy from GitHub
3. Add Dockerfile
4. Add environment variables
5. Deploy

### Option C: Local Testing Only

Skip deployment if only demoing locally.

---

## ✅ STEP 8: Deploy Frontend

### Option A: Vercel (Recommended)

1. Go to https://vercel.com
2. Import Git Repository
3. Root Directory: `ui`
4. Build Command: `npm run build`
5. Output Directory: `dist`
6. Add Environment Variable:
   - `VITE_API_URL=https://your-backend-url.render.com`
7. Deploy

### Option B: Netlify

1. Go to https://netlify.com
2. New site from Git
3. Build command: `cd ui && npm run build`
4. Publish directory: `ui/dist`
5. Deploy

### Option C: Local Testing Only

Update API URL in `ui/src/pages/ChatPage.jsx`:
```javascript
const res = await axios.post("http://localhost:8000/api/chat/text", {
```

---

## ✅ STEP 9: Update Submission Files

### 9.1 Update `submission/deployment link.txt`

Add your deployed backend URL:
```
Backend: https://your-app.onrender.com
Frontend: https://your-app.vercel.app
```

### 9.2 Update `README.md` Team Name

Find this line:
```markdown
### Team: **Your Name (Roxx / Abindas)**
```

Replace with your actual team name.

---

## ✅ STEP 10: Create Demo Video

### Script (from `submission/demo script.md`):

1. **Intro (10 seconds)**
   - "Namaste everyone, I'm [Your Name], and this is CivicSaarthi..."

2. **Text Query Demo**
   - Type: "Explain Ayushman Bharat in simple terms"
   - Show response + citations

3. **Voice Query Demo**
   - Speak in Hindi: "क्या मैं प्रधानमंत्री उज्ज्वला योजना के लिए eligible हूँ?"
   - Show ASR → LLM → TTS

4. **PDF Upload Demo**
   - Upload government PDF
   - Ask: "Give me key benefits from this PDF"

5. **Image Upload Demo**
   - Upload form image
   - Ask: "How do I fill this form?"

6. **Eligibility Checker Demo**
   - Ask: "Tell me if I qualify for PM-KISAN"

7. **Closing**
   - "This tool removes complexity for crores of Indian citizens. Thank you."

**Record**: Use OBS Studio or Loom. Keep it under 3 minutes.

---

## ✅ STEP 11: Final Checklist Before Submission

- [ ] Backend runs locally without errors
- [ ] Frontend connects to backend
- [ ] All API endpoints work (text, voice, PDF, image)
- [ ] Dark mode toggle works
- [ ] Toast notifications appear
- [ ] PDF uploads and processes
- [ ] Image OCR works
- [ ] Voice recording works (if AWS keys set)
- [ ] Deployment links updated
- [ ] README.md has correct team name
- [ ] Demo video recorded
- [ ] GitHub repo is public
- [ ] `.env` file is NOT committed (check `.gitignore`)

---

## 🚨 Common Issues & Fixes

### Issue: "ModuleNotFoundError: No module named 'backend'"
**Fix**: Run from project root:
```bash
cd C:\Users\ASUS\aiforbharat_final
python civic-saarthi/backend/run.py
```

### Issue: "CORS error" in browser
**Fix**: Backend CORS is set to `allow_origins=["*"]` - should work. Check backend is running.

### Issue: "AWS Transcribe fails"
**Fix**: 
- Check AWS credentials in `.env`
- Ensure IAM user has `Transcribe` and `Polly` permissions
- Falls back to Whisper automatically if AWS fails

### Issue: "EasyOCR takes too long"
**Fix**: First run downloads models (~500MB). Subsequent runs are fast.

### Issue: "Frontend can't connect to backend"
**Fix**: 
- Check backend URL in `ChatPage.jsx`
- Ensure backend is running on port 8000
- Check CORS settings

---

## 📞 Need Help?

Check:
- Backend logs in terminal
- Browser console (F12)
- Network tab for API calls

---

## 🎉 You're Ready!

Once all steps are done:
1. ✅ Backend deployed
2. ✅ Frontend deployed  
3. ✅ Demo video recorded
4. ✅ README updated
5. ✅ Submission folder complete

**Submit your project!** 🚀
