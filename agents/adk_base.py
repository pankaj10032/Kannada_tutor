"""
Base ADK Agent Setup
Provides common functionality for all agents using Google ADK
"""

from __future__ import annotations
import os
from typing import Dict, List, Optional, Any, TYPE_CHECKING
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Type checking imports - only for type hints
if TYPE_CHECKING:
    try:
        from google.adk import Tool, Function, Agent as ADKAgent
    except ImportError:
        Tool = Any
        Function = Any
        ADKAgent = Any

# Runtime imports
try:
    # Import Agent from google.adk
    from google.adk import Agent
    ADK_AVAILABLE = True
    
    # Try to import tools - ADK uses function_tool
    try:
        from google.adk.tools import function_tool, FunctionTool
        Tool = function_tool  # Use function_tool for creating tools
        FunctionToolClass = FunctionTool
    except ImportError:
        try:
            import google.adk.tools as adk_tools
            Tool = getattr(adk_tools, 'function_tool', None)
            FunctionToolClass = getattr(adk_tools, 'FunctionTool', None)
        except:
            Tool = None
            FunctionToolClass = None
    
    if Tool is None:
        # Tools are optional - agent can work without them
        print("ℹ️  ADK Tools not found - agents will work without tools")
        Tool = None
        FunctionToolClass = None
except ImportError:
    ADK_AVAILABLE = False
    # Define placeholders for runtime
    Tool = None
    Function = None
    Agent = None
    
    print("Warning: google-adk not available. Install with: pip install google-adk")
    print("Falling back to Gemini API...")

# Always import genai for fallback
import google.generativeai as genai

class BaseADKAgent:
    """Base class for ADK agents with common functionality"""
    
    def __init__(self, agent_name: str, model_name: str = "gemini-2.5-flash"):
        self.agent_name = agent_name
        self.model_name = model_name
        self.api_key = os.getenv('GOOGLE_API_KEY')
        
        # Always initialize Gemini API as fallback first
        self._init_fallback()
        
        # Then try to initialize ADK if available
        if ADK_AVAILABLE and self.api_key:
            try:
                # Initialize ADK agent
                self.agent = self._create_adk_agent()
                if self.agent:
                    self.use_adk = True
                    print(f"✅ {self.agent_name}: ADK agent initialized (Gemini API available as fallback)")
                else:
                    self.use_adk = False
                    print(f"⚠️  {self.agent_name}: ADK agent creation failed, using Gemini API")
            except Exception as e:
                print(f"Warning: Could not initialize ADK agent: {e}")
                self.use_adk = False
                # Gemini API already initialized in _init_fallback
    
    def _create_adk_agent(self) -> Optional[Any]:
        """Create ADK agent with tools"""
        try:
            # Define tools for the agent
            tools = self._define_tools()
            
            # Try ADK initialization with different patterns
            try:
                # ADK Agent requires 'name' parameter
                # Set API key in environment if not passed directly
                if self.api_key:
                    import os
                    os.environ['GOOGLE_API_KEY'] = self.api_key
                
                # Build agent kwargs - name is required
                agent_kwargs = {
                    'name': self.agent_name,
                    'model': self.model_name,
                }
                
                # Add tools if available
                if tools:
                    agent_kwargs['tools'] = tools
                
                # Add system instruction
                agent_kwargs['instructions'] = self._get_system_instruction()
                
                agent = Agent(**agent_kwargs)
                print(f"✅ ADK Agent '{self.agent_name}' initialized successfully")
                return agent
            except Exception as e1:
                print(f"ADK initialization failed: {e1}, trying minimal setup...")
                try:
                    # Minimal initialization with required 'name'
                    if self.api_key:
                        import os
                        os.environ['GOOGLE_API_KEY'] = self.api_key
                    agent = Agent(name=self.agent_name, model=self.model_name)
                    print(f"✅ ADK Agent '{self.agent_name}' initialized (minimal)")
                    return agent
                except Exception as e2:
                    print(f"Minimal ADK setup also failed: {e2}")
                    return None
        except Exception as e:
            print(f"Error creating ADK agent: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _define_tools(self) -> List[Any]:
        """Define tools available to this agent - override in subclasses"""
        return []
    
    def _get_system_instruction(self) -> str:
        """Get system instruction for the agent - override in subclasses"""
        return f"You are a helpful {self.agent_name} agent. Always respond in Kannada."
    
    def _init_fallback(self):
        """Fallback to basic Gemini API if ADK not available"""
        self.use_adk = False
        if self.api_key:
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel(self.model_name)
                print(f"✅ {self.agent_name}: Using Gemini API with model {self.model_name}")
            except Exception as e:
                print(f"Warning: Could not initialize Gemini model {self.model_name}: {e}")
                try:
                    self.model = genai.GenerativeModel('gemini-pro')
                    print(f"✅ {self.agent_name}: Using fallback model gemini-pro")
                except Exception as e2:
                    print(f"Error: Could not initialize any Gemini model: {e2}")
                    self.model = None
        else:
            self.model = None
            print(f"⚠️  {self.agent_name}: GOOGLE_API_KEY not set. Please set environment variable.")
    
    def generate_content(self, prompt: str, **kwargs) -> str:
        """Generate content using ADK agent or fallback to Gemini API"""
        if self.use_adk and hasattr(self, 'agent') and self.agent:
            try:
                # Use ADK agent - try different methods
                response = None
                
                # ADK Agent uses run_live which returns an async generator
                if hasattr(self.agent, 'run_live'):
                    # run_live returns an async generator, we need async context
                    # For now, skip ADK and use direct Gemini API (synchronous)
                    # ADK async support would require async/await throughout the app
                    print(f"Note: ADK run_live is async, using Gemini API fallback for {self.agent_name}")
                    return self._fallback_generate(prompt)
                elif hasattr(self.agent, 'run'):
                    response = self.agent.run(prompt)
                elif hasattr(self.agent, 'invoke'):
                    response = self.agent.invoke(prompt)
                elif hasattr(self.agent, 'generate'):
                    response = self.agent.generate(prompt)
                elif callable(self.agent):
                    response = self.agent(prompt)
                else:
                    raise AttributeError("Agent has no callable method")
                
                # Extract text from response
                if hasattr(response, 'text'):
                    return response.text
                elif hasattr(response, 'content'):
                    return response.content
                elif hasattr(response, 'output'):
                    return response.output
                elif hasattr(response, 'message'):
                    msg = response.message
                    if hasattr(msg, 'content'):
                        return msg.content
                    return str(msg)
                elif isinstance(response, str):
                    return response
                else:
                    return str(response)
            except Exception as e:
                print(f"ADK agent error: {e}, falling back to Gemini API")
                import traceback
                traceback.print_exc()
                return self._fallback_generate(prompt)
        else:
            return self._fallback_generate(prompt)
    
    def _fallback_generate(self, prompt: str) -> str:
        """Fallback to basic Gemini API"""
        if hasattr(self, 'model') and self.model:
            try:
                response = self.model.generate_content(prompt)
                if response and hasattr(response, 'text'):
                    return response.text
                elif response:
                    return str(response)
                return ""
            except Exception as e:
                print(f"Error generating content with Gemini API: {e}")
                import traceback
                traceback.print_exc()
                return ""
        else:
            # No model available - return helpful error message
            print(f"Warning: No model available for {self.agent_name}. Please set GOOGLE_API_KEY environment variable.")
            return f"[Error: GOOGLE_API_KEY not set. Please configure your API key to use {self.agent_name}.]"

