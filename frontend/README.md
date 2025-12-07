# Simple HTML/CSS/JS Frontend

This is a simple, vanilla JavaScript frontend for the Kannada Learning Platform.

## Structure

- `index.html` - Main HTML file
- `styles.css` - All styling
- `app.js` - All JavaScript functionality

## Features

- ✅ No build step required
- ✅ Works directly in browser
- ✅ All features from React version:
  - Concept learning
  - Problem browsing
  - Audio chat
  - Video playback
  - Solution viewing

## Usage

### Option 1: Serve via Flask (Recommended)

The Flask backend automatically serves the frontend:

```bash
python app.py
# Visit http://localhost:5000
```

### Option 2: Serve with Python HTTP Server

```bash
cd frontend
python3 -m http.server 8000
# Visit http://localhost:8000
```

### Option 3: Open Directly

Just open `index.html` in your browser (some features may not work due to CORS).

## Configuration

The frontend automatically detects the backend port. If your backend runs on a different port, edit `app.js`:

```javascript
const API_BASE = 'http://localhost:YOUR_PORT/api';
```

## Browser Support

- Chrome/Edge (recommended)
- Firefox
- Safari
- Any modern browser with ES6 support

## No Dependencies

This frontend has zero external dependencies - pure HTML, CSS, and JavaScript!

