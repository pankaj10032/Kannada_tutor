
import os
import sys

# Add current directory to path so we can import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def print_status(message, status="INFO"):
    icons = {
        "INFO": "ℹ️ ",
        "SUCCESS": "✅",
        "WARNING": "⚠️ ",
        "ERROR": "❌"
    }
    icon = icons.get(status, "")
    print(f"{icon} {message}")

def verify_setup():
    print_status("Verifying ADK (Gemini) Setup...", "INFO")
    
    # 1. Check API Key
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        print_status("GOOGLE_API_KEY environment variable is NOT set", "WARNING")
        print_status("Agent functionality will be limited to placeholders", "INFO")
    else:
        print_status(f"GOOGLE_API_KEY found (starts with {api_key[:4]}...)", "SUCCESS")

    # 2. Check google-generativeai installation
    try:
        import google.generativeai as genai
        print_status(f"google-generativeai installed (version: {genai.__version__})", "SUCCESS")
    except ImportError:
        print_status("google-generativeai NOT installed", "ERROR")
        return

    # 3. Verify Agent Initialization (Fallback Logic)
    try:
        from agents.learning_agent import LearningAgent
        agent = LearningAgent()
        
        if agent.use_adk:
            print_status("LearningAgent initialized using Google ADK (Agent class)", "SUCCESS")
            # Verify tools
            try:
                tools = agent._define_tools()
                print_status(f"  - Verified {len(tools)} tools defined", "INFO")
            except Exception as e:
                print_status(f"  - Tool definition error: {e}", "WARNING")
        else:
            print_status("LearningAgent initialized using Standard Gemini API (Fallback)", "INFO")
            # Verify model
            if agent.model:
                print_status("  - Gemini Model initialized successfully", "SUCCESS")
            else:
                if api_key:
                    print_status("  - Gemini Model FAILED to initialize despite API key", "ERROR")
                else:
                    print_status("  - Gemini Model skipped (No API Key)", "INFO")
                    
    except Exception as e:
        print_status(f"Failed to initialize LearningAgent: {e}", "ERROR")
        import traceback
        traceback.print_exc()

    # 4. Imports verification
    print_status("Checking for legacy Google Cloud imports...", "INFO")
    try:
        from google.cloud import speech
        print_status("google.cloud.speech is importable (Optional)", "INFO")
    except ImportError:
        print_status("google.cloud.speech not present (Correct for No-Cloud version)", "SUCCESS")

if __name__ == "__main__":
    verify_setup()
