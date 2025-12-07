# Troubleshooting Guide

## Common Issues and Solutions

### 1. Port 5000 Already in Use

**Problem:**
```
Address already in use
Port 5000 is in use by another program.
```

**Solution:**

**Option A: Disable AirPlay Receiver (macOS)**
1. Open System Settings
2. Go to General → AirDrop & Handoff
3. Turn off "AirPlay Receiver"

**Option B: Use Different Port**
The app now automatically finds an available port. If you see:
```
⚠️  Port 5000 is in use. Trying alternative port...
✅ Using port 5001 instead
```

Update your frontend configuration:
```bash
# In frontend directory
export BACKEND_PORT=5001
npm run dev
```

**Option C: Kill Process Using Port 5000**
```bash
# Find process using port 5000
lsof -ti:5000

# Kill it
kill -9 $(lsof -ti:5000)
```

### 2. Google Cloud Credentials Warning

**Problem:**
```
Warning: Could not initialize Google Cloud clients: Your default credentials were not found.
```

**Solution:**

This is **optional** - the app works without Google Cloud credentials, but audio features will be disabled.

**To Enable Audio Features:**

1. **Get Google Cloud Credentials:**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing
   - Enable APIs:
     - Cloud Speech-to-Text API
     - Cloud Text-to-Speech API
   - Create a service account
   - Download JSON credentials

2. **Set Environment Variable:**
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
   ```
   
   Or add to `.env`:
   ```
   GOOGLE_APPLICATION_CREDENTIALS=/path/to/credentials.json
   ```

3. **Restart the app**

**Note:** Without credentials, you can still use:
- ✅ Text chat
- ✅ Concept learning
- ✅ Problem solving
- ✅ Video generation (if service available)
- ❌ Audio input/output (disabled)

### 3. Database Not Found

**Problem:**
```
Database file not found or corrupted
```

**Solution:**
```bash
# Delete old database
rm database/learning.db

# Reinitialize
python init_database.py
```

### 4. Frontend Can't Connect to Backend

**Problem:**
```
Network Error: Failed to fetch
```

**Solution:**

1. **Check Backend is Running:**
   ```bash
   curl http://localhost:5000/api/health
   ```

2. **Check Port Configuration:**
   - Backend port (check terminal output)
   - Frontend `next.config.js` should match

3. **Check CORS:**
   - Backend should have CORS enabled (already configured)

### 5. Module Not Found Errors

**Problem:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### 6. npm Install Fails

**Problem:**
```
npm ERR! code ELIFECYCLE
```

**Solution:**
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### 7. Google API Key Issues

**Problem:**
```
API key not valid
```

**Solution:**

1. **Get API Key:**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create new API key

2. **Set in .env:**
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

3. **Verify Key Works:**
   ```python
   import google.generativeai as genai
   genai.configure(api_key="your_key")
   model = genai.GenerativeModel('gemini-pro')
   response = model.generate_content("Hello")
   print(response.text)
   ```

### 8. Video Generation Not Working

**Problem:**
```
Video URL returns 404
```

**Solution:**

Video generation requires the video-avatars-agent service. Currently, the app uses placeholder URLs.

**To Enable Real Video Generation:**

1. **Set up video-avatars-agent:**
   ```bash
   git clone https://github.com/vladkol/video-avatars-agent.git
   cd video-avatars-agent
   # Follow their setup instructions
   ```

2. **Set Environment Variable:**
   ```
   VIDEO_API_URL=http://localhost:8000/generate
   ```

3. **Start Video Service:**
   ```bash
   # In video-avatars-agent directory
   python app.py  # or their start command
   ```

### 9. Audio Recording Not Working

**Problem:**
```
Microphone permission denied
```

**Solution:**

1. **Browser Permissions:**
   - Allow microphone access in browser
   - Check browser settings → Privacy → Microphone

2. **System Permissions (macOS):**
   - System Settings → Privacy & Security → Microphone
   - Enable for your browser

3. **HTTPS Required:**
   - Some browsers require HTTPS for microphone
   - Use `localhost` (allowed) or set up HTTPS

### 10. Kannada Text Not Displaying

**Problem:**
```
Kannada text shows as boxes or question marks
```

**Solution:**

1. **Install Kannada Font:**
   - The app uses 'Noto Sans Kannada' (loaded via Google Fonts)
   - Check browser console for font loading errors

2. **Browser Support:**
   - Use modern browser (Chrome, Firefox, Safari, Edge)
   - Update browser to latest version

## Getting Help

If you encounter other issues:

1. **Check Logs:**
   - Backend: Check terminal where `python app.py` is running
   - Frontend: Check browser console (F12)

2. **Verify Setup:**
   ```bash
   python --version  # Should be 3.8+
   node --version     # Should be 16+
   ```

3. **Test Components:**
   ```bash
   # Test backend
   curl http://localhost:5000/api/health
   
   # Test database
   python -c "from database.models import get_concepts; print(get_concepts())"
   ```

4. **Common Commands:**
   ```bash
   # Reset everything
   rm database/learning.db
   python init_database.py
   
   # Restart backend
   python app.py
   
   # Restart frontend
   cd frontend && npm run dev
   ```

## Still Having Issues?

1. Check all environment variables are set
2. Verify all dependencies are installed
3. Check firewall/antivirus isn't blocking ports
4. Try different port numbers
5. Check internet connection (for AI services)

