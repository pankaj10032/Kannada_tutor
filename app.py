"""
Main Flask application for Kannada Learning Platform
Built with Google ADK for the ADK Hackathon
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from dotenv import load_dotenv
import json

from agents.learning_agent import LearningAgent
from agents.problem_agent import ProblemAgent
from agents.video_agent import VideoAgent
from agents.chat_agent import ChatAgent
from database.models import init_db, get_concepts, get_problems, get_problem_by_id
from utils.kannada_translator import translate_to_kannada

load_dotenv()

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

# Serve frontend files
@app.route('/')
def index():
    return app.send_static_file('index.html')

# Serve generated videos
@app.route('/api/videos/<filename>')
def serve_video(filename):
    videos_dir = os.path.join(os.path.dirname(__file__), 'videos')
    return send_from_directory(videos_dir, filename)

# Serve video content (script and image descriptions)
@app.route('/api/video_content/<concept_id>')
def serve_video_content(concept_id):
    import json
    content_dir = os.path.join(os.path.dirname(__file__), 'video_content')
    content_file = os.path.join(content_dir, f"{concept_id}_content.json")
    
    if os.path.exists(content_file):
        with open(content_file, 'r', encoding='utf-8') as f:
            content = json.load(f)
        return jsonify(content)
    else:
        return jsonify({"error": "Content not found"}), 404

# Initialize agents
learning_agent = LearningAgent()
problem_agent = ProblemAgent()
video_agent = VideoAgent()
chat_agent = ChatAgent()

# Initialize database
init_db()

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "ಕನ್ನಡ ಕಲಿಕೆ ವೇದಿಕೆ ಸಕ್ರಿಯವಾಗಿದೆ"})

@app.route('/api/concepts', methods=['GET'])
def get_concepts_list():
    """Get list of all available concepts"""
    concepts = get_concepts()
    return jsonify({
        "concepts": concepts,
        "message": "ವಿಷಯಗಳ ಪಟ್ಟಿ"
    })

@app.route('/api/concept/<concept_id>', methods=['GET'])
def get_concept_details(concept_id):
    """Get detailed information about a concept"""
    try:
        print(f"Loading concept: {concept_id}")
        
        # Get concept details using learning agent (generates from LLM)
        concept_data = learning_agent.get_concept_details(concept_id)
        print(f"Concept data retrieved: {concept_data.get('name', 'N/A')}")
        
        # Generate video explanation using Google ADK (non-blocking)
        video_url = None
        try:
            video_url = video_agent.generate_concept_video(concept_id, concept_data)
        except Exception as e:
            print(f"Video generation failed (non-critical): {e}")
            video_url = None
        
        # Get practice problems for this concept (10 problems generated from LLM)
        problems = []
        try:
            problems = learning_agent.get_concept_problems(concept_id, count=10)
        except Exception as e:
            print(f"Problem generation failed (non-critical): {e}")
            problems = []
        
        return jsonify({
            "concept": concept_data,
            "video_url": video_url,
            "problems": problems,
            "message": "ವಿಷಯದ ವಿವರಗಳು"
        })
    except Exception as e:
        print(f"Error in get_concept_details: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "error": str(e),
            "message": "ವಿಷಯವನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ"
        }), 500

@app.route('/api/problems', methods=['GET'])
def get_problems_list():
    """Get problems list with filters"""
    difficulty = request.args.get('difficulty', 'all')  # easy, medium, hard, all
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 50))
    
    problems = get_problems(difficulty=difficulty, page=page, per_page=per_page)
    
    return jsonify({
        "problems": problems,
        "total": len(problems),
        "page": page,
        "message": "ಸಮಸ್ಯೆಗಳ ಪಟ್ಟಿ"
    })

@app.route('/api/problem/<problem_id>', methods=['GET'])
def get_problem_details(problem_id):
    """Get detailed problem with solutions"""
    try:
        problem = get_problem_by_id(problem_id)
        
        if not problem:
            return jsonify({"error": "ಸಮಸ್ಯೆ ಕಂಡುಬಂದಿಲ್ಲ"}), 404
        
        # Get 2-3 required concepts for this problem (generated from LLM)
        required_concepts = problem_agent.get_required_concepts(problem_id)
        
        # Generate solutions
        solutions = problem_agent.generate_solutions(problem_id, problem)
        
        return jsonify({
            "problem": problem,
            "required_concepts": required_concepts,  # 2-3 concepts from LLM
            "solutions": solutions,
            "message": "ಸಮಸ್ಯೆಯ ವಿವರಗಳು"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/video/generate', methods=['POST'])
def generate_video():
    """Generate video for a concept"""
    try:
        data = request.json
        concept_id = data.get('concept_id')
        concept_name = data.get('concept_name')
        
        if not concept_id and not concept_name:
            return jsonify({"error": "ವಿಷಯ ID ಅಥವಾ ಹೆಸರು ಅಗತ್ಯವಿದೆ"}), 400
        
        # Generate video using video agent
        video_url = video_agent.generate_concept_video(
            concept_id=concept_id,
            concept_name=concept_name
        )
        
        return jsonify({
            "video_url": video_url,
            "message": "ವೀಡಿಯೊ ಉತ್ಪಾದನೆ ಸಫಲವಾಗಿದೆ"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/chat/audio', methods=['POST'])
def audio_chat():
    """Handle audio chat requests"""
    try:
        audio_file = request.files.get('audio')
        context = request.form.get('context', '')
        
        if not audio_file:
            return jsonify({"error": "ಆಡಿಯೊ ಫೈಲ್ ಅಗತ್ಯವಿದೆ"}), 400
        
        # Process audio chat using chat agent
        response = chat_agent.process_audio_chat(audio_file, context)
        
        return jsonify({
            "response": response,
            "message": "ಚಾಟ್ ಪ್ರತಿಕ್ರಿಯೆ"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/chat/text', methods=['POST'])
def text_chat():
    """Handle text chat requests"""
    try:
        data = request.json
        message = data.get('message')
        context = data.get('context', '')
        
        if not message:
            return jsonify({"error": "ಸಂದೇಶ ಅಗತ್ಯವಿದೆ"}), 400
        
        # Process text chat using chat agent
        response = chat_agent.process_text_chat(message, context)
        
        return jsonify({
            "response": response,
            "message": "ಚಾಟ್ ಪ್ರತಿಕ್ರಿಯೆ"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/recommendations', methods=['GET'])
def get_recommendations():
    """Get concept recommendations for students"""
    try:
        recommendations = learning_agent.get_recommendations()
        if not recommendations:
            # Fallback if agent returns empty
            recommendations = [
                {
                    "id": "arrays",
                    "name": "ಸರಣಿಗಳು (Arrays)",
                    "description": "ಡೇಟಾ ರಚನೆಗಳ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆ",
                    "difficulty": "easy",
                    "tags": ["data-structures"]
                },
                {
                    "id": "strings",
                    "name": "ಪದಗಳು (Strings)",
                    "description": "ಪದಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು",
                    "difficulty": "easy",
                    "tags": ["strings"]
                }
            ]
        return jsonify({
            "recommendations": recommendations,
            "message": "ಶಿಫಾರಸುಗಳು"
        })
    except Exception as e:
        print(f"Error in get_recommendations: {e}")
        import traceback
        traceback.print_exc()
        # Return fallback recommendations even on error
        return jsonify({
            "recommendations": [
                {
                    "id": "arrays",
                    "name": "ಸರಣಿಗಳು (Arrays)",
                    "description": "ಡೇಟಾ ರಚನೆಗಳ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆ",
                    "difficulty": "easy",
                    "tags": ["data-structures"]
                },
                {
                    "id": "strings",
                    "name": "ಪದಗಳು (Strings)",
                    "description": "ಪದಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು",
                    "difficulty": "easy",
                    "tags": ["strings"]
                }
            ],
            "message": "ಶಿಫಾರಸುಗಳು",
            "error": str(e)
        }), 200  # Return 200 with error message so frontend can still display

if __name__ == '__main__':
    import socket
    
    # Find an available port starting from 5000
    def find_free_port(start_port=5000):
        for port in range(start_port, start_port + 100):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.bind(('', port))
                    return port
            except OSError:
                continue
        return start_port  # Fallback
    
    # Get port from environment or find free port
    env_port = os.environ.get('PORT')
    if env_port:
        port = int(env_port)
    else:
        # Check if 5000 is available
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', 5000))
            port = 5000
        except OSError:
            print("⚠️  Port 5000 is in use. Finding alternative port...")
            port = find_free_port(5001)
            print(f"✅ Using port {port} instead")
    
    # Save port to environment so Flask reloader uses same port
    os.environ['PORT'] = str(port)
    
    print(f"\n{'='*60}")
    print(f"🚀 Starting Kannada Learning Platform")
    print(f"📡 Backend running on: http://localhost:{port}")
    print(f"📝 Frontend should connect to port: {port}")
    print(f"{'='*60}\n")
    
    app.run(host='0.0.0.0', port=port, debug=True, use_reloader=True)

