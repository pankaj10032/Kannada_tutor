"""
Learning Agent using Google ADK
Handles concept learning and recommendations with agentic behavior
"""

from __future__ import annotations
import os
from typing import Dict, List, Any, TYPE_CHECKING
from database.models import Concept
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

class LearningAgent(BaseADKAgent):
    """Agent for handling concept learning and recommendations using Google ADK"""
    
    def __init__(self):
        super().__init__("LearningAgent", "gemini-2.5-flash")
        
        # Initialize vision model separately if needed
        if not self.use_adk and hasattr(self, 'model') and self.model:
            try:
                import google.generativeai as genai
                self.vision_model = genai.GenerativeModel('gemini-2.5-pro')
            except:
                self.vision_model = None
        else:
            self.vision_model = None
    
    def _get_system_instruction(self) -> str:
        """System instruction for learning agent"""
        return """
        ನೀವು ಕನ್ನಡ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಕಲಿಕೆ ಸಹಾಯಕರಾಗಿದ್ದೀರಿ.
        ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ವಿಷಯಗಳನ್ನು ಕಲಿಸಲು ಮತ್ತು ವಿವರಿಸಲು ನಿಮ್ಮ ಕೆಲಸ.
        ಎಲ್ಲಾ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ.
        ವಿವರವಾದ, ಸ್ಪಷ್ಟ, ಮತ್ತು ಶೈಕ್ಷಣಿಕ ವಿವರಣೆಗಳನ್ನು ನೀಡಿ.
        """
    
    def _define_tools(self) -> List[Any]:
        """Define tools for learning agent"""
        if not ADK_AVAILABLE or Tool is None:
            return []
        
        try:
            from google.adk.tools import function_tool
            
            # Tool to search for concept information
            def search_concept_info(concept_name: str) -> str:
                """Search for information about programming concepts"""
                # This would be implemented to search for concept info
                return f"Information about {concept_name}"
            
            search_tool = function_tool(search_concept_info)
            
            # Tool to generate code examples
            def generate_code_example(concept: str, example_type: str) -> str:
                """Generate Python code examples for concepts"""
                # This would be implemented to generate code
                return f"Code example for {concept}"
            
            code_tool = function_tool(generate_code_example)
            
            return [search_tool, code_tool]
        except Exception as e:
            print(f"Error defining tools: {e}")
            return []
    
    def get_recommendations(self) -> List[Dict]:
        """Get concept recommendations for students"""
        # Return hardcoded recommendations (no LLM call needed for this)
        # This ensures it always works even if API key is missing
        recommendations = [
            {
                "id": "arrays",
                "name": "ಸರಣಿಗಳು (Arrays)",
                "description": "ಡೇಟಾ ರಚನೆಗಳ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆ",
                "difficulty": "easy",
                "tags": ["data-structures", "basics"]
            },
            {
                "id": "strings",
                "name": "ಪದಗಳು (Strings)",
                "description": "ಪದಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು",
                "difficulty": "easy",
                "tags": ["strings", "basics"]
            },
            {
                "id": "linked_lists",
                "name": "ಲಿಂಕ್ ಪಟ್ಟಿಗಳು (Linked Lists)",
                "description": "ಡೈನಾಮಿಕ್ ಡೇಟಾ ರಚನೆ",
                "difficulty": "medium",
                "tags": ["data-structures", "linked-lists"]
            },
            {
                "id": "trees",
                "name": "ಮರಗಳು (Trees)",
                "description": "ಹೈರಾರ್ಕಿಕಲ್ ಡೇಟಾ ರಚನೆ",
                "difficulty": "medium",
                "tags": ["data-structures", "trees"]
            },
            {
                "id": "graphs",
                "name": "ಗ್ರಾಫ್ಗಳು (Graphs)",
                "description": "ಸಂಕೀರ್ಣ ಡೇಟಾ ರಚನೆ",
                "difficulty": "hard",
                "tags": ["data-structures", "graphs"]
            },
            {
                "id": "dynamic_programming",
                "name": "ಡೈನಾಮಿಕ್ ಪ್ರೋಗ್ರಾಮಿಂಗ್",
                "description": "ಸಮಸ್ಯೆ ಪರಿಹಾರ ತಂತ್ರ",
                "difficulty": "hard",
                "tags": ["algorithms", "dp"]
            }
        ]
        
        return recommendations
    
    def get_concept_details(self, concept_id: str) -> Dict:
        """Get detailed explanation of a concept in Kannada using ADK agent"""
        # Generate comprehensive concept explanation using ADK agent
        prompt = f"""
        {concept_id} ಪ್ರೋಗ್ರಾಮಿಂಗ್ ವಿಷಯದ ಬಗ್ಗೆ ಕನ್ನಡದಲ್ಲಿ ವಿವರವಾದ, ಸಂಪೂರ್ಣ ವಿವರಣೆ ನೀಡಿ.
        
        ಈ ಕೆಳಗಿನ ವಿಭಾಗಗಳನ್ನು ಒಳಗೊಂಡಿರಬೇಕು:
        
        1. **ವ್ಯಾಖ್ಯಾನ**: ವಿಷಯದ ಮೂಲಭೂತ ವ್ಯಾಖ್ಯಾನ
        2. **ಮುಖ್ಯ ಪರಿಕಲ್ಪನೆಗಳು**: ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳ ವಿವರಣೆ
        3. **ಕೋಡ್ ಉದಾಹರಣೆಗಳು**: Python ಕೋಡ್ ಉದಾಹರಣೆಗಳು (generate_code_example tool ಬಳಸಿ)
        4. **ಸಮಯ ಮತ್ತು ಸ್ಥಳ ಸಂಕೀರ್ಣತೆ**: ವಿಶ್ಲೇಷಣೆ
        5. **ಪ್ರಾಯೋಗಿಕ ಬಳಕೆಗಳು**: ನಿಜ-ವಿಶ್ವದ ಅನ್ವಯಗಳು
        6. **ಸಾಮಾನ್ಯ ತಪ್ಪುಗಳು**: ವಿದ್ಯಾರ್ಥಿಗಳು ಮಾಡುವ ಸಾಮಾನ್ಯ ತಪ್ಪುಗಳು
        7. **ಸಾರಾಂಶ**: ಮುಖ್ಯ ಅಂಶಗಳ ಸಾರಾಂಶ
        
        ಎಲ್ಲವನ್ನೂ ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ. ಕೋಡ್ ಉದಾಹರಣೆಗಳು Python ನಲ್ಲಿ ಇರಬೇಕು.
        ಅಗತ್ಯವಿದ್ದರೆ search_concept_info tool ಬಳಸಿ ಹೆಚ್ಚಿನ ಮಾಹಿತಿ ಪಡೆಯಿರಿ.
        """
        
        try:
            print(f"Generating concept details for: {concept_id}")
            explanation = self.generate_content(prompt)
            print(f"Explanation generated: {len(explanation) if explanation else 0} chars")
            
            if not explanation or explanation.strip() == "":
                print("Warning: Empty explanation, using fallback")
                explanation = f"{concept_id} ವಿಷಯದ ವಿವರವಾದ ವಿವರಣೆ."
            
            # Generate concept name in Kannada using ADK
            name_prompt = f"""
            {concept_id} ವಿಷಯದ ಹೆಸರನ್ನು ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ.
            Format: "ಕನ್ನಡ ಹೆಸರು (English Name)"
            """
            concept_name = self.generate_content(name_prompt).strip()
            print(f"Concept name generated: {concept_name}")
            
            if not concept_name or concept_name.strip() == "":
                concept_name = f"{concept_id} (ಕನ್ನಡ)"
            
            # Generate short description using ADK
            desc_prompt = f"""
            {concept_id} ವಿಷಯದ ಬಗ್ಗೆ ಒಂದು ವಾಕ್ಯದ ಸಂಕ್ಷಿಪ್ತ ವಿವರಣೆ ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ.
            """
            description = self.generate_content(desc_prompt).strip()
            print(f"Description generated: {description}")
            
            if not description or description.strip() == "":
                description = f"{concept_id} ವಿಷಯದ ವಿವರಣೆ"
            
            concept = {
                "id": concept_id,
                "name": concept_name,
                "name_kannada": concept_name.split('(')[0].strip() if '(' in concept_name else concept_name,
                "description": description,
                "explanation": explanation,
                "ai_explanation": explanation
            }
            
            return concept
        except Exception as e:
            print(f"Error generating concept details: {e}")
            # Fallback
            return {
                "id": concept_id,
                "name": f"{concept_id} (ಕನ್ನಡ)",
                "description": f"{concept_id} ವಿಷಯದ ವಿವರಣೆ",
                "explanation": f"{concept_id} ವಿಷಯದ ವಿವರವಾದ ವಿವರಣೆ. LLM ವಿವರಣೆ ಲಭ್ಯವಿಲ್ಲ."
            }
    
    def get_concept_problems(self, concept_id: str, count: int = 10) -> List[Dict]:
        """Generate practice problems for a concept using LLM"""
        prompt = f"""
        {concept_id} ವಿಷಯಕ್ಕೆ ಸಂಬಂಧಿಸಿದ {count} ಅಭ್ಯಾಸ ಸಮಸ್ಯೆಗಳನ್ನು ರಚಿಸಿ.
        
        ಪ್ರತಿ ಸಮಸ್ಯೆಗೆ:
        - ಸಮಸ್ಯೆಯ ಹೆಸರು (ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲೀಷ್)
        - ಸಮಸ್ಯೆಯ ವಿವರಣೆ (ಕನ್ನಡ)
        - ಸಮಸ್ಯೆಯ ಕಠಿಣತೆ (ಸುಲಭ/ಮಧ್ಯಮ/ಕಠಿಣ)
        - ಸಂಕ್ಷಿಪ್ತ ಪರಿಹಾರ ಸುಳಿವು
        
        JSON format ನಲ್ಲಿ ನೀಡಿ:
        {{
            "problems": [
                {{
                    "title": "ಸಮಸ್ಯೆಯ ಹೆಸರು",
                    "title_en": "Problem Title",
                    "description": "ವಿವರಣೆ",
                    "difficulty": "easy/medium/hard",
                    "hint": "ಸುಳಿವು"
                }}
            ]
        }}
        """
        
        try:
            response_text = self.generate_content(prompt)
            import json
            import re
            
            # Extract JSON
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                return data.get('problems', [])
        except Exception as e:
            print(f"Error generating problems: {e}")
        
        # Fallback: return empty list
        return []

