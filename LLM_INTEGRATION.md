# LLM Integration & Video Generation Updates

## Overview

The platform now uses Google ADK with LLM for dynamic content generation and Veo 3 for video generation.

## Key Changes

### 1. Dynamic Concept Generation from Problems

**When user clicks on any problem:**
- LLM analyzes the problem and generates **2-3 required concepts**
- Each concept includes:
  - Concept ID and name (Kannada + English)
  - Description
  - Why it's needed for this problem

**Implementation:** `agents/problem_agent.py::get_required_concepts()`
- Uses Gemini to analyze problem
- Returns structured JSON with concept details
- Ensures exactly 2-3 concepts (not hardcoded)

### 2. LLM-Generated Concept Content

**When user clicks on a concept:**
- LLM generates complete concept explanation in Kannada:
  - Definition
  - Key concepts
  - Code examples (Python)
  - Time/Space complexity analysis
  - Practical applications
  - Common mistakes
  - Summary

**Implementation:** `agents/learning_agent.py::get_concept_details()`
- Fully generated from LLM (no hardcoded content)
- All content in Kannada
- Includes code examples

### 3. Video Generation with Google ADK

**Video generation process:**
1. **Image Generation**: Uses Gemini 2.5 Flash Image model to create concept visualization
2. **Script Generation**: Creates detailed Kannada script using Gemini
3. **Video Generation**: Uses Veo 3.1 to generate video with:
   - Reference image (from step 1)
   - Generated script
   - 8-second educational video
   - Audio narration

**Implementation:** `agents/video_agent.py`
- Uses `google-genai` library (Google ADK)
- Veo 3.1 for video generation
- Gemini 2.5 Flash Image for image generation
- Saves videos to `/videos` directory

### 4. Dynamic Problem Generation

**For each concept, generates 10 practice problems:**
- LLM creates problems tailored to the concept
- Each problem includes:
  - Title (Kannada + English)
  - Description (Kannada)
  - Difficulty level
  - Hint

**Implementation:** `agents/learning_agent.py::get_concept_problems()`
- Generates exactly 10 problems per concept
- All content in Kannada
- JSON format for easy parsing

## Configuration

### Required Environment Variables

```bash
# Google API Key (for Gemini API only - no Google Cloud required)
GOOGLE_API_KEY=your_api_key_here
```

**Note:** No Google Cloud project or Vertex AI setup needed! Only Gemini API key is required.

### Required Packages

```bash
pip install google-generativeai pillow
```

No Google Cloud SDK or `google-genai` package needed.

## API Endpoints

### Get Problem Details (with LLM-generated concepts)
```
GET /api/problem/<problem_id>
```

Returns:
- Problem details
- **2-3 required concepts** (generated from LLM)
- Solutions (brute force, medium, optimal)

### Get Concept Details (with LLM-generated content)
```
GET /api/concept/<concept_id>
```

Returns:
- **Complete concept explanation** (generated from LLM)
- **Video URL** (generated using Veo 3)
- **10 practice problems** (generated from LLM)

## Video Generation Flow

1. **User clicks concept** → `get_concept_details()` called
2. **LLM generates concept explanation** → Full Kannada content
3. **Script generation** → Detailed video script in Kannada using Gemini
4. **Image descriptions** → Gemini generates image descriptions for visualization
5. **Content package creation** → Script + image descriptions saved as JSON
6. **Content URL returned** → Served via `/api/video_content/<concept_id>`

**Note:** Video content is generated as a package (script + descriptions) that can be used to create videos client-side or with simple video generation tools. No Google Cloud/Veo 3 required.

## Example Usage

### Problem → Concepts Flow

```python
# User clicks problem ID 123
GET /api/problem/123

# Response includes:
{
    "problem": {...},
    "required_concepts": [
        {
            "id": "arrays",
            "name": "ಸರಣಿಗಳು",
            "name_en": "Arrays",
            "description": "ಡೇಟಾ ರಚನೆಗಳ ಮೂಲಭೂತ",
            "why_needed": "ಈ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಸರಣಿಗಳು ಅಗತ್ಯ"
        },
        {
            "id": "two_pointers",
            "name": "ಎರಡು ಪಾಯಿಂಟರ್ ತಂತ್ರ",
            "name_en": "Two Pointers",
            "description": "ಸಮಯ ಸಂಕೀರ್ಣತೆಯನ್ನು ಸುಧಾರಿಸಲು",
            "why_needed": "O(n²) ನಿಂದ O(n) ಗೆ ಸುಧಾರಿಸಲು"
        }
    ]
}
```

### Concept → Content Flow

```python
# User clicks concept "arrays"
GET /api/concept/arrays

# Response includes:
{
    "concept": {
        "id": "arrays",
        "name": "ಸರಣಿಗಳು (Arrays)",
        "explanation": "ವಿವರವಾದ LLM-ಜನರೇಟೆಡ್ ವಿವರಣೆ...",
        ...
    },
    "video_url": "/api/videos/arrays_1234567890.mp4",
    "problems": [
        {
            "title": "ಸರಣಿಯಲ್ಲಿ ಗರಿಷ್ಠ ಅಂಶ",
            "title_en": "Maximum Element in Array",
            "description": "...",
            "difficulty": "easy"
        },
        ... (10 problems total)
    ]
}
```

## Notes

- **Video generation takes time**: Veo 3 generation can take 2-5 minutes
- **Placeholder videos**: If generation fails, placeholder URLs are returned
- **Image generation**: Optional - videos work without reference images
- **LLM fallbacks**: If LLM fails, fallback to basic content

## Troubleshooting

### Video Generation Not Working

1. Check `GOOGLE_CLOUD_PROJECT` is set
2. Verify Vertex AI API is enabled
3. Check Veo 3 access (may require whitelist)
4. Review logs for generation errors

### LLM Generation Issues

1. Verify `GOOGLE_API_KEY` is valid
2. Check API quotas
3. Review error messages in console

### Image Generation Issues

1. Ensure `google-genai` is installed
2. Check Gemini Image model access
3. Verify project has image generation enabled

