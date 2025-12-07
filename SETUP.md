# Setup Guide - Kannada Learning Platform

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn
- Google API Key (for Gemini/ADK)

## Installation Steps

### 1. Clone the Repository

```bash
cd adk_final_sol
```

### 2. Set Up Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and add your Google API key:

```
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_APPLICATION_CREDENTIALS=path/to/credentials.json
```

### 3. Set Up Backend

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python -c "from database.models import init_db; init_db()"
```

### 4. Set Up Frontend

```bash
cd frontend
npm install
cd ..
```

### 5. Run the Application

**Terminal 1 - Backend:**
```bash
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

## Features

### 1. Concept Learning
- Browse recommended concepts
- Select a concept to learn
- Watch Kannada explanation videos
- Practice with 10-20 problems per concept

### 2. Problem Bank
- 400 problems categorized by difficulty (Easy, Medium, Hard)
- Filter problems by difficulty
- Click on any problem to see:
  - Problem description
  - Required concepts
  - Three solution approaches (Brute Force, Medium, Optimal)

### 3. Audio Chat
- Click the microphone button in the bottom right
- Record audio questions in Kannada
- Get audio responses
- Text chat also available

### 4. Video Generation
- Concept explanation videos are generated automatically
- Videos are in Kannada with detailed explanations
- Integration with video-avatars-agent (optional)

## API Endpoints

- `GET /api/health` - Health check
- `GET /api/concepts` - Get all concepts
- `GET /api/concept/<id>` - Get concept details with video
- `GET /api/problems` - Get problems list (supports ?difficulty=easy|medium|hard)
- `GET /api/problem/<id>` - Get problem details with solutions
- `POST /api/video/generate` - Generate video for a concept
- `POST /api/chat/audio` - Audio chat endpoint
- `POST /api/chat/text` - Text chat endpoint
- `GET /api/recommendations` - Get concept recommendations

## Troubleshooting

### Database Issues
If you encounter database errors, delete the database file and reinitialize:
```bash
rm database/learning.db
python -c "from database.models import init_db; init_db()"
```

### API Key Issues
Make sure your Google API key is valid and has access to:
- Gemini Pro
- Google Cloud Speech-to-Text (for audio chat)
- Google Cloud Text-to-Speech (for audio responses)

### Video Generation
Video generation requires the video-avatars-agent service to be running. If not available, placeholder URLs will be returned.

## Development

### Adding New Concepts
Edit `database/models.py` and add to the `concepts_data` list in `init_db()`.

### Adding New Problems
The system generates 400 problems automatically. To customize, edit `generate_problems_data()` in `database/models.py`.

### Customizing Agents
Edit the agent files in the `agents/` directory:
- `learning_agent.py` - Concept learning logic
- `problem_agent.py` - Problem solving logic
- `video_agent.py` - Video generation logic
- `chat_agent.py` - Chat functionality

## License

This project is built for the ADK Hackathon.

