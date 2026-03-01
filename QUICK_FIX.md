# 🔧 Quick Fix Guide - What's Not Working?

## Step 1: Check What Error You're Seeing

**Tell me:**
1. Is the frontend loading? (http://localhost:5173)
2. Is the backend running? (http://localhost:8000)
3. What error message do you see? (Browser console? Terminal?)

---

## Common Issues & Quick Fixes:

### Issue 1: Frontend can't connect to backend
**Error**: "Failed to connect to server" toast

**Fix**:
1. Make sure backend is running: `cd civic-saarthi/backend && python run.py`
2. Check backend is on port 8000
3. Open http://localhost:8000 - should see `{"message": "CivicSaarthi API is running"}`

### Issue 2: Groq API Key Error
**Error**: "LLM Error: ..." in response

**Fix**:
1. Check `.env` file is in `civic-saarthi/backend/` folder (NOT root)
2. File should be named exactly `.env` (not `.env.txt`)
3. Content should be:
```
GROQ_API_KEY=gsk_your_key_here
```

### Issue 3: Frontend not loading
**Error**: Blank page or build errors

**Fix**:
```bash
cd ui
npm install
npm run dev
```

### Issue 4: CORS Error
**Error**: "CORS policy" in browser console

**Fix**: Backend CORS is already set to allow all origins. Make sure backend is running.

---

## Quick Test Commands:

### Test Backend:
```bash
# Test root endpoint
curl http://localhost:8000

# Test health
curl http://localhost:8000/api/health/ping

# Test chat (should work even without documents)
curl -X POST http://localhost:8000/api/chat/text \
  -H "Content-Type: application/json" \
  -d '{"query": "hello", "mode": "default"}'
```

### Test Frontend:
1. Open browser console (F12)
2. Go to Network tab
3. Try sending a message
4. Check what request fails

---

## Most Likely Issue:

**The `.env` file location!**

The `.env` file should be in:
```
civic-saarthi/backend/.env
```

NOT in:
```
aiforbharat_final/.env  ❌ WRONG
```

**Move it:**
1. Copy `.env` from root
2. Paste into `civic-saarthi/backend/`
3. Restart backend

---

## Still Not Working?

**Run this diagnostic:**
```bash
cd civic-saarthi/backend
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('GROQ_KEY:', 'FOUND' if os.getenv('GROQ_API_KEY') else 'NOT FOUND')"
```

If it says "NOT FOUND", the `.env` file is in wrong location.
