"""
Problem Agent using Google ADK
Handles problem solving and solution generation with agentic behavior
"""

from __future__ import annotations
import os
from typing import Dict, List, Any, TYPE_CHECKING
from database.models import Problem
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

class ProblemAgent(BaseADKAgent):
    """Agent for handling problem solving and solution generation using Google ADK"""
    
    def __init__(self):
        super().__init__("ProblemAgent", "gemini-2.5-flash")
    
    def _get_system_instruction(self) -> str:
        """System instruction for problem agent"""
        return """
        ನೀವು ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಸಮಸ್ಯೆ ಪರಿಹಾರ ವಿಶೇಷಜ್ಞರಾಗಿದ್ದೀರಿ.
        ಸಮಸ್ಯೆಗಳನ್ನು ವಿಶ್ಲೇಷಿಸಿ, ಅಗತ್ಯವಾದ ವಿಷಯಗಳನ್ನು ಗುರುತಿಸಿ, ಮತ್ತು ಮೂರು ರೀತಿಯ ಪರಿಹಾರಗಳನ್ನು ನೀಡಿ:
        1. ಬ್ರೂಟ್ ಫೋರ್ಸ್ ಪರಿಹಾರ
        2. ಮಧ್ಯಮ ಪರಿಹಾರ
        3. ಆಪ್ಟಿಮಲ್ ಪರಿಹಾರ
        ಎಲ್ಲಾ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ.
        """
    
    def _define_tools(self) -> List[Any]:
        """Define tools for problem agent"""
        if not ADK_AVAILABLE or Tool is None:
            return []
        
        try:
            from google.adk.tools import function_tool
            
            # Tool to analyze problem complexity
            def analyze_problem_complexity(problem_description: str) -> str:
                """Analyze the complexity and requirements of a programming problem"""
                # This would analyze the problem
                return f"Analysis for: {problem_description}"
            
            analyze_tool = function_tool(analyze_problem_complexity)
            
            # Tool to generate solution code
            def generate_solution_code(problem: str, approach: str) -> str:
                """Generate Python code solution for a problem"""
                # This would generate solution code
                return f"Solution code for {problem} using {approach}"
            
            solution_tool = function_tool(generate_solution_code)
            
            return [analyze_tool, solution_tool]
        except Exception as e:
            print(f"Error defining tools: {e}")
            return []
    
    def get_required_concepts(self, problem_id: str) -> List[Dict]:
        """Get 2-3 concepts required to solve a problem using LLM"""
        from database.models import get_problem_by_id
        
        problem = get_problem_by_id(problem_id)
        
        if not problem:
            return []
        
        prompt = f"""
        ಈ ಸಮಸ್ಯೆಗೆ ಪರಿಹಾರಿಸಲು ಅಗತ್ಯವಾದ 2-3 ಪ್ರೋಗ್ರಾಮಿಂಗ್ ವಿಷಯಗಳನ್ನು ಗುರುತಿಸಿ ಮತ್ತು ವಿವರಿಸಿ:
        
        ಸಮಸ್ಯೆ: {problem.get('title', '')}
        ವಿವರಣೆ: {problem.get('description', '')}
        
        ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಈ ರೀತಿಯಲ್ಲಿ ನೀಡಿ (JSON format):
        {{
            "concepts": [
                {{
                    "id": "concept_id",
                    "name": "ವಿಷಯದ ಹೆಸರು (ಕನ್ನಡ)",
                    "name_en": "Concept Name (English)",
                    "description": "ಸಂಕ್ಷಿಪ್ತ ವಿವರಣೆ",
                    "why_needed": "ಈ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಈ ವಿಷಯ ಏಕೆ ಅಗತ್ಯವಿದೆ"
                }}
            ]
        }}
        
        ಕೇವಲ 2-3 ಅತ್ಯಂತ ಮುಖ್ಯವಾದ ವಿಷಯಗಳನ್ನು ಮಾತ್ರ ಗುರುತಿಸಿ.
        ಕನ್ನಡದಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡಿ.
        """
        
        try:
            response_text = self.generate_content(prompt)
            concepts = self._parse_concepts_from_llm_response(response_text)
            
            # Ensure we have 2-3 concepts
            if len(concepts) < 2:
                # Generate more if needed
                concepts = self._generate_more_concepts(problem, concepts)
            
            return concepts[:3]  # Return max 3 concepts
        except Exception as e:
            print(f"Error generating concepts: {e}")
            # Fallback to problem's tags
            tags = problem.get('tags', []) or problem.get('concepts', []) or []
            return [{"id": tag, "name": tag, "description": f"{tag} ವಿಷಯ", "why_needed": "ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಅಗತ್ಯ"} for tag in tags[:3]]
    
    def generate_solutions(self, problem_id: str, problem: Dict) -> Dict:
        """Generate brute force, medium, and optimal solutions in Kannada"""
        prompt = f"""
        ಈ ಸಮಸ್ಯೆಗೆ ಮೂರು ರೀತಿಯ ಪರಿಹಾರಗಳನ್ನು ಕನ್ನಡದಲ್ಲಿ ನೀಡಿ:
        
        ಸಮಸ್ಯೆ: {problem.get('title', '')}
        ವಿವರಣೆ: {problem.get('description', '')}
        
        1. ಬ್ರೂಟ್ ಫೋರ್ಸ್ ಪರಿಹಾರ (Brute Force Solution)
           - ಸರಳ ಮತ್ತು ನೇರವಾದ ವಿಧಾನ
           - ಸಮಯ ಸಂಕೀರ್ಣತೆ: O(n²) ಅಥವಾ ಹೆಚ್ಚು
           - ಕೋಡ್ ಉದಾಹರಣೆಯೊಂದಿಗೆ ವಿವರವಾದ ವಿವರಣೆ
        
        2. ಮಧ್ಯಮ ಪರಿಹಾರ (Medium Solution)
           - ಸುಧಾರಿತ ವಿಧಾನ
           - ಸಮಯ ಸಂಕೀರ್ಣತೆ: O(n log n) ಅಥವಾ O(n)
           - ಕೋಡ್ ಉದಾಹರಣೆಯೊಂದಿಗೆ ವಿವರವಾದ ವಿವರಣೆ
        
        3. ಆಪ್ಟಿಮಲ್ ಪರಿಹಾರ (Optimal Solution)
           - ಅತ್ಯುತ್ತಮ ಸಮಯ ಸಂಕೀರ್ಣತೆ
           - ಸಾಮಾನ್ಯವಾಗಿ O(n) ಅಥವಾ O(log n)
           - ಕೋಡ್ ಉದಾಹರಣೆಯೊಂದಿಗೆ ವಿವರವಾದ ವಿವರಣೆ
           - ಸಮಯ ಮತ್ತು ಸ್ಥಳ ಸಂಕೀರ್ಣತೆಯ ವಿಶ್ಲೇಷಣೆ
        
        ಪ್ರತಿ ಪರಿಹಾರಕ್ಕೆ:
        - ಕನ್ನಡದಲ್ಲಿ ವಿವರವಾದ ವಿವರಣೆ
        - Python ಕೋಡ್ ಉದಾಹರಣೆ
        - ಸಮಯ ಮತ್ತು ಸ್ಥಳ ಸಂಕೀರ್ಣತೆ
        - ಹಂತ-ಹಂತದ ವಿವರಣೆ
        """
        
        try:
            response_text = self.generate_content(prompt)
            solutions = self._parse_solutions_from_response(response_text)
            return solutions
        except Exception as e:
            return self._get_default_solutions(problem)
    
    def get_concept_problems(self, concept_id: str, count: int = 15) -> List[Dict]:
        """Get practice problems for a concept (delegated to learning_agent)"""
        from agents.learning_agent import LearningAgent
        learning_agent = LearningAgent()
        return learning_agent.get_concept_problems(concept_id, count)
    
    def _parse_concepts_from_llm_response(self, response_text: str) -> List[Dict]:
        """Parse concepts from LLM JSON response"""
        import json
        import re
        
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                return data.get('concepts', [])
        except:
            pass
        
        # Fallback: parse text response
        concepts = []
        lines = response_text.split('\n')
        current_concept = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                if current_concept:
                    concepts.append(current_concept)
                    current_concept = {}
                continue
            
            # Look for concept indicators
            if any(keyword in line.lower() for keyword in ['array', 'string', 'tree', 'graph', 'dp', 'dynamic', 'linked', 'stack', 'queue']):
                concept_id = line.lower().replace(' ', '_').replace('-', '_')
                concepts.append({
                    "id": concept_id,
                    "name": line,
                    "name_en": line,
                    "description": f"{line} ವಿಷಯದ ವಿವರಣೆ",
                    "why_needed": "ಈ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಅಗತ್ಯವಾದ ವಿಷಯ"
                })
        
        return concepts if concepts else [
            {"id": "arrays", "name": "ಸರಣಿಗಳು", "name_en": "Arrays", "description": "ಡೇಟಾ ರಚನೆಗಳ ಮೂಲಭೂತ", "why_needed": "ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಅಗತ್ಯ"},
            {"id": "algorithms", "name": "ಕ್ರಮಾವಳಿಗಳು", "name_en": "Algorithms", "description": "ಸಮಸ್ಯೆ ಪರಿಹಾರ ತಂತ್ರ", "why_needed": "ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಅಗತ್ಯ"}
        ]
    
    def _generate_more_concepts(self, problem: Dict, existing_concepts: List[Dict]) -> List[Dict]:
        """Generate additional concepts if needed"""
        existing_ids = [c.get('id', '') for c in existing_concepts]
        
        prompt = f"""
        ಸಮಸ್ಯೆ: {problem.get('title', '')}
        ವಿವರಣೆ: {problem.get('description', '')}
        
        ಈಗಾಗಲೇ ಗುರುತಿಸಲಾದ ವಿಷಯಗಳು: {', '.join(existing_ids)}
        
        ಇನ್ನೂ 1-2 ಹೆಚ್ಚುವರಿ ವಿಷಯಗಳನ್ನು ಸೂಚಿಸಿ.
        JSON format ನಲ್ಲಿ ನೀಡಿ.
        """
        
        try:
            response_text = self.generate_content(prompt)
            additional = self._parse_concepts_from_llm_response(response_text)
            return existing_concepts + additional
        except:
            return existing_concepts
    
    def _parse_solutions_from_response(self, response_text: str) -> Dict:
        """Parse solutions from AI response"""
        # Parse the response and structure it
        solutions = {
            "brute_force": {
                "title": "ಬ್ರೂಟ್ ಫೋರ್ಸ್ ಪರಿಹಾರ",
                "description": "",
                "code": "",
                "time_complexity": "O(n²)",
                "space_complexity": "O(1)",
                "explanation": ""
            },
            "medium": {
                "title": "ಮಧ್ಯಮ ಪರಿಹಾರ",
                "description": "",
                "code": "",
                "time_complexity": "O(n log n)",
                "space_complexity": "O(n)",
                "explanation": ""
            },
            "optimal": {
                "title": "ಆಪ್ಟಿಮಲ್ ಪರಿಹಾರ",
                "description": "",
                "code": "",
                "time_complexity": "O(n)",
                "space_complexity": "O(1)",
                "explanation": ""
            }
        }
        
        # Extract solutions from response
        sections = response_text.split('\n\n')
        current_solution = None
        
        for section in sections:
            if 'ಬ್ರೂಟ್' in section or 'brute' in section.lower():
                current_solution = 'brute_force'
            elif 'ಮಧ್ಯಮ' in section or 'medium' in section.lower():
                current_solution = 'medium'
            elif 'ಆಪ್ಟಿಮಲ್' in section or 'optimal' in section.lower():
                current_solution = 'optimal'
            
            if current_solution:
                solutions[current_solution]['explanation'] += section + '\n\n'
        
        return solutions
    
    def _get_default_solutions(self, problem: Dict) -> Dict:
        """Get default solutions when AI fails"""
        return {
            "brute_force": {
                "title": "ಬ್ರೂಟ್ ಫೋರ್ಸ್ ಪರಿಹಾರ",
                "description": "ಎಲ್ಲಾ ಸಂಭಾವ್ಯತೆಗಳನ್ನು ಪರೀಕ್ಷಿಸುವ ಸರಳ ವಿಧಾನ",
                "code": "# ಬ್ರೂಟ್ ಫೋರ್ಸ್ ಪರಿಹಾರ\n# ಕೋಡ್ ಇಲ್ಲಿ ಸೇರಿಸಲಾಗುವುದು",
                "time_complexity": "O(n²)",
                "space_complexity": "O(1)",
                "explanation": "ಈ ವಿಧಾನದಲ್ಲಿ, ನಾವು ಎಲ್ಲಾ ಸಂಭಾವ್ಯತೆಗಳನ್ನು ಪರೀಕ್ಷಿಸುತ್ತೇವೆ."
            },
            "medium": {
                "title": "ಮಧ್ಯಮ ಪರಿಹಾರ",
                "description": "ಸುಧಾರಿತ ವಿಧಾನ",
                "code": "# ಮಧ್ಯಮ ಪರಿಹಾರ\n# ಕೋಡ್ ಇಲ್ಲಿ ಸೇರಿಸಲಾಗುವುದು",
                "time_complexity": "O(n log n)",
                "space_complexity": "O(n)",
                "explanation": "ಈ ವಿಧಾನವು ಸುಧಾರಿತ ಕ್ರಮಾವಳಿಯನ್ನು ಬಳಸುತ್ತದೆ."
            },
            "optimal": {
                "title": "ಆಪ್ಟಿಮಲ್ ಪರಿಹಾರ",
                "description": "ಅತ್ಯುತ್ತಮ ಸಮಯ ಸಂಕೀರ್ಣತೆ",
                "code": "# ಆಪ್ಟಿಮಲ್ ಪರಿಹಾರ\n# ಕೋಡ್ ಇಲ್ಲಿ ಸೇರಿಸಲಾಗುವುದು",
                "time_complexity": "O(n)",
                "space_complexity": "O(1)",
                "explanation": "ಈ ವಿಧಾನವು ಅತ್ಯುತ್ತಮ ಸಮಯ ಸಂಕೀರ್ಣತೆಯನ್ನು ಹೊಂದಿದೆ."
            }
        }

