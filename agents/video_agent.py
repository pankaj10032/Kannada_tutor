"""
Video Agent for generating Kannada concept explanation videos
Uses Google ADK (Gemini API only) for image generation and content creation
No Google Cloud required - uses only Gemini API
"""

import os
from typing import Dict, Optional
import time
import base64
from io import BytesIO
import google.generativeai as genai

class VideoAgent:
    """Agent for generating concept explanation videos in Kannada using Gemini API only"""
    
    def __init__(self):
        api_key = os.getenv('GOOGLE_API_KEY')
        if api_key:
            genai.configure(api_key=api_key)
            try:
                self.model = genai.GenerativeModel('gemini-2.5-flash')
                self.image_model = genai.GenerativeModel('gemini-2.5-flash')
            except Exception as e:
                print(f"Warning: Could not initialize Gemini models: {e}")
                try:
                    self.model = genai.GenerativeModel('gemini-pro')
                    self.image_model = genai.GenerativeModel('gemini-pro')
                except:
                    self.model = None
                    self.image_model = None
        else:
            self.model = None
            self.image_model = None
            print("Warning: GOOGLE_API_KEY not set. Video generation will use placeholders.")
    
    def generate_concept_video(self, concept_id: Optional[str] = None, 
                               concept_data: Optional[Dict] = None,
                               concept_name: Optional[str] = None) -> str:
        """
        Generate a video explanation for a concept in Kannada
        Uses Gemini API to generate images and content (no Google Cloud required)
        
        Args:
            concept_id: ID of the concept
            concept_data: Concept data dictionary
            concept_name: Name of the concept
        
        Returns:
            URL or path to the generated video/image sequence
        """
        if not self.model:
            return self._get_placeholder_url(concept_id or concept_name or "concept")
        
        try:
            # Step 1: Generate concept explanation images (multiple frames)
            concept_images = self._generate_concept_images(concept_data, concept_name)
            
            # Step 2: Generate video script
            script = self._create_video_script(concept_data, concept_name)
            
            # Step 3: Create image sequence video or return image slideshow
            video_url = self._create_video_from_images(concept_images, script, concept_id or concept_name)
            
            return video_url
        except Exception as e:
            print(f"Error generating video: {e}")
            return self._get_placeholder_url(concept_id or concept_name or "concept")
    
    def _generate_concept_images(self, concept_data: Optional[Dict], concept_name: Optional[str]) -> list:
        """Generate multiple images visualizing the concept using Gemini API"""
        if not self.model:
            return []
        
        try:
            concept_name_display = concept_name or concept_data.get('name', '') if concept_data else 'Concept'
            explanation = concept_data.get('explanation', '')[:500] if concept_data else ''
            
            # Generate multiple image prompts for different aspects
            image_prompts = [
                f"Create an educational diagram showing the basic structure of {concept_name_display} programming concept. Clean, professional style with code examples visible.",
                f"Create a visual representation of {concept_name_display} with examples. Show data flow or structure clearly.",
                f"Create an illustration explaining how {concept_name_display} works in practice. Include code snippets and visual elements."
            ]
            
            images = []
            for prompt in image_prompts[:2]:  # Generate 2 images
                try:
                    # Use Gemini to generate image description, then create placeholder
                    # Note: Gemini API doesn't directly generate images, so we create descriptive content
                    response = self.model.generate_content(
                        f"Describe in detail how to visualize: {prompt}"
                    )
                    images.append({
                        'description': response.text,
                        'prompt': prompt
                    })
                except Exception as e:
                    print(f"Error generating image description: {e}")
            
            return images
        except Exception as e:
            print(f"Error generating images: {e}")
            return []
    
    def _create_video_script(self, concept_data: Optional[Dict], concept_name: Optional[str]) -> str:
        """Create a video script from concept data using Gemini API"""
        if not self.model:
            name = concept_name or (concept_data.get('name', '') if concept_data else 'Concept')
            return f"{name} ವಿಷಯದ ವಿವರಣೆ"
        
        if concept_data:
            name = concept_data.get('name', '')
            explanation = concept_data.get('explanation', '') or concept_data.get('description', '')
        else:
            name = concept_name or 'Concept'
            explanation = ''
        
        script_prompt = f"""
        Create a detailed video script in Kannada for explaining the programming concept: {name}
        
        Script structure:
        1. Introduction (10-15 seconds)
        2. Definition and basic concepts (30-45 seconds)
        3. Examples and code walkthrough (45-60 seconds)
        4. Practical applications (20-30 seconds)
        5. Summary (10-15 seconds)
        
        Total duration: 2-3 minutes
        Language: Kannada
        Style: Educational and clear
        
        Concept details: {explanation[:1000]}
        """
        
        try:
            response = self.model.generate_content(script_prompt)
            return response.text
        except Exception as e:
            print(f"Error generating script: {e}")
            # Fallback script
            return f"""
            {name} ವಿಷಯಕ್ಕೆ ಸ್ವಾಗತ.
            
            {explanation[:200]}
            
            ಈ ವಿಷಯವನ್ನು ನಾವು ಉದಾಹರಣೆಗಳೊಂದಿಗೆ ಕಲಿಯುತ್ತೇವೆ.
            """
    
    def _create_video_from_images(self, images: list, script: str, concept_id: str) -> str:
        """Create video content from generated images and script"""
        # Since we're not using Google Cloud/Veo, we'll create a content package
        # that can be used to generate videos client-side or via a simple service
        
        try:
            # Save script and image descriptions
            content_data = {
                'concept_id': concept_id,
                'script': script,
                'images': images,
                'created_at': time.time()
            }
            
            import json
            import os
            
            # Create content directory
            content_dir = os.path.join(os.path.dirname(__file__), '..', 'video_content')
            os.makedirs(content_dir, exist_ok=True)
            
            # Save content JSON
            content_file = os.path.join(content_dir, f"{concept_id}_content.json")
            with open(content_file, 'w', encoding='utf-8') as f:
                json.dump(content_data, f, ensure_ascii=False, indent=2)
            
            # Return URL that can be used to serve the content
            # Frontend can use this to create a slideshow or use TTS for audio
            return f"/api/video_content/{concept_id}"
            
        except Exception as e:
            print(f"Error creating video content: {e}")
            return self._get_placeholder_url(concept_id)
    
    
    def _get_placeholder_url(self, concept_id: str) -> str:
        """Get placeholder video URL"""
        return f"/api/videos/placeholder/{concept_id}.mp4"
    
    def generate_problem_solution_video(self, problem_id: str, solution_type: str) -> str:
        """Generate video explaining a problem solution"""
        from database.models import get_problem_by_id
        
        problem = get_problem_by_id(problem_id)
        if not problem:
            return ""
        
        script_prompt = f"""
        Create a video script in Kannada explaining the {solution_type} solution for:
        
        Problem: {problem.get('title', '')}
        Solution type: {solution_type}
        
        Include step-by-step explanation in Kannada.
        """
        
        try:
            if self.model:
                response = self.model.generate_content(script_prompt)
                script = response.text
                # Create content package (similar to concept video)
                return self._create_video_from_images([], script, f"{problem_id}_{solution_type}")
        except Exception as e:
            print(f"Error generating solution video: {e}")
        
        return ""
