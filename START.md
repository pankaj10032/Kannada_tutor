# Quick Start Guide

## 🚀 Starting the Application

### Step 1: Start Backend

```bash
# Activate virtual environment (if not already active)
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Start backend
python app.py
```

**Expected Output:**
```
🚀 Starting Kannada Learning Platform
📡 Backend running on: http://localhost:5002
📝 Frontend should connect to port: 5002
```

**Note the port number** (e.g., 5002) - you'll need it for the frontend!

### Step 2: Start Frontend

**In a NEW terminal window:**

```bash
cd frontend

# Set backend port (use the port from Step 1)
export BACKEND_PORT=5002  # Replace 5002 with your actual port

# Start frontend
npm run dev
```

**Expected Output:**
```
- ready started server on 0.0.0.0:3000
- Local:        http://localhost:3000
```

### Step 3: Open Browser

Visit: **http://localhost:3000**

## 🔧 Port Configuration

### If Backend Uses Different Port

The backend automatically finds an available port. If it uses port 5002 (or any other port):

**Option 1: Set Environment Variable**
```bash
cd frontend
export BACKEND_PORT=5002
npm run dev
```

**Option 2: Update next.config.js**
Edit `frontend/next.config.js` and change:
```javascript
const backendPort = process.env.BACKEND_PORT || '5002';  // Change 5002 to your port
```

**Option 3: Use PORT Environment Variable**
```bash
# Backend
PORT=5002 python app.py

# Frontend  
cd frontend
BACKEND_PORT=5002 npm run dev
```

## ✅ Verify It's Working

1. **Backend Health Check:**
   ```bash
   curl http://localhost:5002/api/health
   ```
   Should return: `{"status":"healthy","message":"ಕನ್ನಡ ಕಲಿಕೆ ವೇದಿಕೆ ಸಕ್ರಿಯವಾಗಿದೆ"}`

2. **Frontend:**
   - Open http://localhost:3000
   - You should see the Kannada Learning Platform homepage
   - Click "ಶಿಫಾರಸುಗಳು" (Recommendations) to see concepts

## 🐛 Troubleshooting

### Backend Port Changes on Restart

If Flask's debug mode restarts and uses a different port:
1. Check the terminal output for the new port
2. Update `BACKEND_PORT` environment variable
3. Restart frontend

### Frontend Can't Connect

1. **Check Backend is Running:**
   ```bash
   curl http://localhost:5002/api/health
   ```

2. **Check Port Match:**
   - Backend port (from terminal)
   - Frontend `BACKEND_PORT` variable
   - Should match!

3. **Check Browser Console:**
   - Open DevTools (F12)
   - Look for network errors
   - Check if API calls are going to correct port

### Port Already in Use

If you see "Address already in use":
- The app will automatically find another port
- Note the new port number
- Update frontend `BACKEND_PORT` accordingly

## 📝 Quick Reference

**Backend:**
- Default port: 5000 (auto-finds if busy)
- Health check: `http://localhost:PORT/api/health`
- API docs: See `README.md`

**Frontend:**
- Default port: 3000
- Backend proxy: `/api/*` → `http://localhost:PORT/api/*`
- Set `BACKEND_PORT` to match backend

**Environment Variables:**
- `GOOGLE_API_KEY` - Required for AI features
- `PORT` - Backend port (optional, auto-detected)
- `BACKEND_PORT` - Frontend backend port (set to match backend)

## 🎯 Next Steps

1. ✅ Backend running on port X
2. ✅ Frontend running with `BACKEND_PORT=X`
3. ✅ Browser open to http://localhost:3000
4. 🎉 Start learning!

