"""
Video Generation Service Integration
Inspired by video-avatars-agent for generating Kannada explanation videos
"""

import os
import requests
import json
from typing import Optional
from agents.video_agent import VideoAgent

class VideoGeneratorService:
    """Service for generating videos using video-avatars-agent or similar"""
    
    def __init__(self):
        self.video_agent = VideoAgent()
        self.api_url = os.getenv('VIDEO_API_URL', 'http://localhost:8000/generate')
    
    def generate_concept_video(self, concept_id: str, script: str) -> str:
        """
        Generate video for a concept explanation
        
        Args:
            concept_id: Concept identifier
            script: Kannada script for the video
        
        Returns:
            URL or path to generated video
        """
        # This would integrate with video-avatars-agent
        # For now, return a placeholder that can be replaced with actual video generation
        
        payload = {
            "script": script,
            "language": "kn",
            "voice": "kannada_female",
            "concept_id": concept_id,
            "duration": 180  # 3 minutes
        }
        
        try:
            # Try to call video generation API
            response = requests.post(
                self.api_url,
                json=payload,
                timeout=300  # 5 minutes timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('video_url', self._get_placeholder_url(concept_id))
        except Exception as e:
            print(f"Video generation API error: {e}")
        
        # Fallback: return placeholder URL
        return self._get_placeholder_url(concept_id)
    
    def _get_placeholder_url(self, concept_id: str) -> str:
        """Get placeholder video URL"""
        return f"/api/videos/placeholder/{concept_id}.mp4"
    
    def generate_solution_video(self, problem_id: str, solution_type: str, script: str) -> str:
        """Generate video for a problem solution"""
        payload = {
            "script": script,
            "language": "kn",
            "voice": "kannada_female",
            "problem_id": problem_id,
            "solution_type": solution_type,
            "duration": 240  # 4 minutes
        }
        
        try:
            response = requests.post(
                self.api_url,
                json=payload,
                timeout=300
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('video_url', self._get_placeholder_url(f"{problem_id}_{solution_type}"))
        except Exception as e:
            print(f"Video generation API error: {e}")
        
        return self._get_placeholder_url(f"{problem_id}_{solution_type}")

