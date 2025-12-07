# Architecture Documentation

## System Overview

The Kannada Learning Platform is built using a microservices architecture with clear separation between backend (Python/Flask) and frontend (Next.js/React).

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend Layer                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Next.js    │  │   React      │  │   Tailwind   │      │
│  │   Pages      │  │ Components   │  │     CSS      │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST API
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      Backend Layer                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Flask Application (app.py)               │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Learning     │  │  Problem     │  │   Video      │      │
│  │  Agent       │  │   Agent      │  │   Agent     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
│  ┌──────────────┐                                           │
│  │   Chat       │                                           │
│  │   Agent      │                                           │
│  └──────────────┘                                           │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Google     │    │   Google     │    │   Google     │
│   Gemini     │    │   Cloud      │    │   Cloud      │
│   (ADK)      │    │   Speech     │    │   TTS        │
└──────────────┘    └──────────────┘    └──────────────┘
        │
        ▼
┌──────────────┐
│   SQLite     │
│  Database    │
└──────────────┘
```

## Component Details

### 1. Frontend (Next.js/React)

**Pages:**
- `pages/index.js` - Main application page with routing
- `pages/_app.js` - App wrapper with global styles

**Components:**
- `ConceptCard.js` - Displays concept cards
- `ProblemList.js` - Lists problems with filtering
- `AudioChat.js` - Audio/text chat interface
- `VideoPlayer.js` - Video playback component

**Features:**
- Server-side rendering with Next.js
- Client-side routing
- Responsive design with Tailwind CSS
- Real-time audio recording
- Video playback

### 2. Backend (Flask/Python)

**Main Application (`app.py`):**
- RESTful API endpoints
- Request/response handling
- Error handling
- CORS configuration

**Agents (Google ADK):**

1. **LearningAgent** (`agents/learning_agent.py`)
   - Concept recommendations
   - Concept detail generation
   - Uses Gemini Pro for content generation

2. **ProblemAgent** (`agents/problem_agent.py`)
   - Problem solution generation
   - Concept requirement identification
   - Three-tier solution approach (brute force, medium, optimal)

3. **VideoAgent** (`agents/video_agent.py`)
   - Video script generation
   - Video generation API integration
   - Concept explanation videos

4. **ChatAgent** (`agents/chat_agent.py`)
   - Audio transcription (Speech-to-Text)
   - Text-to-Speech conversion
   - Context-aware responses

### 3. Database Layer

**Models (`database/models.py`):**
- `Concept` - Programming concepts
- `Problem` - Coding problems

**Features:**
- SQLAlchemy ORM
- SQLite database
- Auto-initialization with 400 problems
- 6 core concepts

### 4. External Services

**Google Services:**
- **Gemini Pro**: Content generation, translations
- **Cloud Speech-to-Text**: Audio transcription
- **Cloud Text-to-Speech**: Audio responses

**Video Generation:**
- Integration with video-avatars-agent
- Placeholder system for development

## Data Flow

### Concept Learning Flow:

```
User selects concept
    ↓
Frontend: GET /api/concept/<id>
    ↓
Backend: LearningAgent.get_concept_details()
    ↓
VideoAgent.generate_concept_video()
    ↓
ProblemAgent.get_concept_problems()
    ↓
Return: Concept + Video + Problems
    ↓
Frontend: Display video and problems
```

### Problem Solving Flow:

```
User clicks problem
    ↓
Frontend: GET /api/problem/<id>
    ↓
Backend: ProblemAgent.get_required_concepts()
    ↓
ProblemAgent.generate_solutions()
    ↓
Return: Problem + Concepts + Solutions
    ↓
Frontend: Display problem with solutions
```

### Audio Chat Flow:

```
User records audio
    ↓
Frontend: POST /api/chat/audio
    ↓
Backend: ChatAgent.process_audio_chat()
    ↓
ChatAgent._transcribe_audio() → Google Speech-to-Text
    ↓
ChatAgent.process_text_chat() → Gemini Pro
    ↓
ChatAgent._text_to_speech() → Google TTS
    ↓
Return: Text + Audio response
    ↓
Frontend: Display response
```

## Security Considerations

1. **API Keys**: Stored in environment variables
2. **CORS**: Configured for frontend origin
3. **Input Validation**: All inputs validated
4. **Error Handling**: Graceful error responses
5. **Database**: SQLite with proper query parameterization

## Scalability

**Current:**
- Single Flask instance
- SQLite database
- Suitable for demo/small scale

**Future Enhancements:**
- PostgreSQL for production
- Redis for caching
- Multiple Flask workers (Gunicorn)
- CDN for video storage
- Load balancing

## Performance Optimizations

1. **Database Indexing**: On difficulty and concept fields
2. **Caching**: Concept data can be cached
3. **Lazy Loading**: Problems loaded in pages
4. **Video Streaming**: Videos served as streams
5. **API Rate Limiting**: Can be added for production

## Deployment

**Development:**
- Flask dev server
- Next.js dev server
- SQLite database

**Production:**
- Gunicorn for Flask
- Next.js production build
- PostgreSQL database
- Nginx reverse proxy
- SSL/TLS certificates

## Monitoring & Logging

- Flask logging for backend
- Console logging for frontend
- Error tracking (can integrate Sentry)
- Performance monitoring
- User analytics

