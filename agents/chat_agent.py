"""
Chat Agent for audio and text chat using Google ADK
No Google Cloud required
"""

from __future__ import annotations
import os
from typing import Optional, List, Any, TYPE_CHECKING
import io
import tempfile
from agents.adk_base import BaseADKAgent, ADK_AVAILABLE

# Type checking imports
if TYPE_CHECKING:
    try:
        from google.adk import Tool, Function
    except ImportError:
        Tool = Any
        Function = Any

# Runtime imports
try:
    from google.adk import Tool, Function
except ImportError:
    Tool = None
    Function = None

class ChatAgent(BaseADKAgent):
    """Agent for handling audio and text chat in Kannada using Google ADK"""
    
    def __init__(self):
        super().__init__("ChatAgent", "gemini-2.5-flash")
        
        # Audio features disabled (no Google Cloud)
        # Can be enabled with alternative TTS/STT services if needed
        self.speech_client = None
        self.tts_client = None
        print("ℹ️  Audio chat uses text-only mode (no Google Cloud required)")
    
    def _get_system_instruction(self) -> str:
        """System instruction for chat agent"""
        return """
        ನೀವು ಕನ್ನಡ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಕಲಿಕೆ ಸಹಾಯಕರಾಗಿದ್ದೀರಿ.
        ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ವಿಷಯಗಳು, ಸಮಸ್ಯೆ ಪರಿಹಾರ, ಮತ್ತು ಕೋಡ್ ವಿವರಣೆಗಳಲ್ಲಿ ಸಹಾಯ ಮಾಡಿ.
        ಎಲ್ಲಾ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ.
        ಸ್ನೇಹಪರ ಮತ್ತು ಉತ್ತೇಜನಕಾರಿಯಾಗಿರಿ.
        ವಿದ್ಯಾರ್ಥಿಗಳ ಪ್ರಶ್ನೆಗಳಿಗೆ ವಿವರವಾದ ಮತ್ತು ಸಹಾಯಕ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡಿ.
        """
    
    def _define_tools(self) -> List[Any]:
        """Define tools for chat agent"""
        if not ADK_AVAILABLE or Tool is None:
            return []
        
        try:
            from google.adk.tools import function_tool
            
            # Tool to search for concept information
            def search_concept(concept: str) -> str:
                """Search for information about programming concepts"""
                # This would search for concept info
                return f"Information about {concept}"
            
            search_tool = function_tool(search_concept)
            
            return [search_tool]
        except Exception as e:
            print(f"Error defining tools: {e}")
            return []
    
    def process_audio_chat(self, audio_file, context: str = "") -> dict:
        """
        Process audio input and return text response
        
        Args:
            audio_file: Audio file object
            context: Context about the conversation
        
        Returns:
            Dictionary with text response and optional audio response
        """
        # Convert audio to text
        transcript = self._transcribe_audio(audio_file)
        
        if not transcript:
            return {
                "text": "ಕ್ಷಮಿಸಿ, ನಿಮ್ಮ ಆಡಿಯೊವನ್ನು ಅರ್ಥೈಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ.",
                "audio_url": None
            }
        
        # Process text chat
        text_response = self.process_text_chat(transcript, context)
        
        # Convert response to audio (optional)
        audio_url = None
        if self.tts_client:
            try:
                audio_url = self._text_to_speech(text_response.get('text', ''))
            except:
                pass
        
        return {
            "text": text_response.get('text', ''),
            "audio_url": audio_url,
            "transcript": transcript
        }
    
    def process_text_chat(self, message: str, context: str = "") -> dict:
        """
        Process text message and return response
        
        Args:
            message: User's text message
            context: Context about the conversation
        
        Returns:
            Dictionary with response text
        """
        system_prompt = """
        ನೀವು ಕನ್ನಡ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಕಲಿಕೆ ಸಹಾಯಕರಾಗಿದ್ದೀರಿ.
        ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ವಿಷಯಗಳು, ಸಮಸ್ಯೆ ಪರಿಹಾರ, ಮತ್ತು ಕೋಡ್ ವಿವರಣೆಗಳಲ್ಲಿ ಸಹಾಯ ಮಾಡಿ.
        ಎಲ್ಲಾ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ.
        ಸ್ನೇಹಪರ ಮತ್ತು ಉತ್ತೇಜನಕಾರಿಯಾಗಿರಿ.
        """
        
        full_prompt = f"""
        {system_prompt}
        
        ಸಂದರ್ಭ: {context}
        
        ವಿದ್ಯಾರ್ಥಿಯ ಪ್ರಶ್ನೆ: {message}
        
        ಕನ್ನಡದಲ್ಲಿ ಸಹಾಯಕ ಮತ್ತು ವಿವರವಾದ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡಿ.
        """
        
        try:
            if not hasattr(self, 'model') or not self.model:
                # Use ADK agent
                response_text = self.generate_content(full_prompt)
            else:
                # Fallback to direct model call
                response = self.model.generate_content(full_prompt)
                response_text = response.text
            
            return {
                "text": response_text,
                "context_updated": True
            }
        except Exception as e:
            return {
                "text": f"ಕ್ಷಮಿಸಿ, ದೋಷ ಸಂಭವಿಸಿದೆ: {str(e)}",
                "context_updated": False
            }
    
    def _transcribe_audio(self, audio_file) -> Optional[str]:
        """Convert audio to text - placeholder (no Google Cloud)"""
        # Audio transcription requires Google Cloud Speech-to-Text or alternative service
        # For now, return placeholder message
        return "ಆಡಿಯೊ ಪ್ರಸಂಗವನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಲಾಗುತ್ತಿದೆ... (Audio transcription requires additional service)"
    
    def _text_to_speech(self, text: str) -> str:
        """Convert text to speech - placeholder (no Google Cloud)"""
        # Text-to-speech requires Google Cloud TTS or alternative service
        # For now, return None (text-only responses)
        return None

