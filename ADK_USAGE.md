# Google ADK Usage Guide

## Overview

This project uses **Google ADK (Agent Development Kit)** for building agentic AI systems. ADK provides a framework for creating agents that can use tools, make decisions, and exhibit true agentic behavior.

## What is Google ADK?

Google ADK is a code-first framework for building AI agents that:
- **Use Tools**: Agents can call functions and use capabilities
- **Make Decisions**: Autonomous decision-making based on context
- **Multi-Agent Systems**: Compose multiple specialized agents
- **Deployment Flexibility**: Deploy locally or on cloud

## Implementation in This Project

### Base ADK Agent (`agents/adk_base.py`)

All agents inherit from `BaseADKAgent` which provides:
- ADK agent initialization with tools
- Fallback to Gemini API if ADK not available
- Common content generation interface

### Agent Architecture

1. **LearningAgent** (`agents/learning_agent.py`)
   - Uses ADK for concept learning
   - Tools: `search_concept_info`, `generate_code_example`
   - Agentic behavior: Decides when to search for info, when to generate examples

2. **ProblemAgent** (`agents/problem_agent.py`)
   - Uses ADK for problem solving
   - Tools: `analyze_problem_complexity`, `generate_solution_code`
   - Agentic behavior: Analyzes problems, decides solution approaches

3. **ChatAgent** (`agents/chat_agent.py`)
   - Uses ADK for conversational AI
   - Tools: `search_concept`
   - Agentic behavior: Decides when to search for concepts to answer questions

4. **VideoAgent** (`agents/video_agent.py`)
   - Uses Gemini API for video script generation
   - Can be extended with ADK for video generation decisions

## Agentic Behavior Examples

### Example 1: Concept Learning
```
User: "What is an array?"
Agent: 
  1. Decides to search for array concept info (uses search_concept_info tool)
  2. Generates code examples (uses generate_code_example tool)
  3. Combines information to provide comprehensive answer
```

### Example 2: Problem Solving
```
User clicks problem: "Two Sum"
Agent:
  1. Analyzes problem (uses analyze_problem_complexity tool)
  2. Identifies required concepts (arrays, hashing)
  3. Generates solutions (uses generate_solution_code tool for each approach)
  4. Returns structured solutions
```

### Example 3: Chat Interaction
```
User: "How do I solve problems with arrays?"
Agent:
  1. Recognizes need for concept information
  2. Uses search_concept tool to find relevant info
  3. Provides personalized answer based on search results
```

## Installation

```bash
pip install google-adk
```

## Configuration

Only one environment variable needed:
```bash
GOOGLE_API_KEY=your_api_key_here
```

## ADK vs Direct Gemini API

### Using ADK (Recommended)
- ✅ Agentic behavior (tools, decisions)
- ✅ Structured agent architecture
- ✅ Tool ecosystem
- ✅ Multi-agent coordination

### Direct Gemini API (Fallback)
- ✅ Simple prompt-response
- ✅ Works without ADK
- ❌ No tool usage
- ❌ No agentic decisions

## Code Structure

```python
from agents.adk_base import BaseADKAgent

class MyAgent(BaseADKAgent):
    def __init__(self):
        super().__init__("MyAgent", "gemini-1.5-flash")
    
    def _define_tools(self):
        # Define tools agent can use
        return [Tool(...)]
    
    def _get_system_instruction(self):
        # Define agent's role and behavior
        return "You are a helpful agent..."
```

## Benefits of ADK

1. **True Agentic Behavior**: Agents make decisions and use tools
2. **Modularity**: Easy to add new tools and capabilities
3. **Testability**: Code-first approach enables testing
4. **Scalability**: Multi-agent systems for complex tasks
5. **Flexibility**: Works with different models and frameworks

## Fallback Behavior

If ADK is not installed or fails:
- Automatically falls back to Gemini API
- All functionality still works
- No breaking changes
- Graceful degradation

## Tools Available

### LearningAgent Tools
- `search_concept_info`: Search for concept information
- `generate_code_example`: Generate Python code examples

### ProblemAgent Tools
- `analyze_problem_complexity`: Analyze problem requirements
- `generate_solution_code`: Generate solution code

### ChatAgent Tools
- `search_concept`: Search for concept information

## Extending with More Tools

To add new tools:

```python
def _define_tools(self):
    new_tool = Tool(
        name="my_tool",
        description="What the tool does",
        function=Function(
            name="my_tool",
            description="Tool description",
            parameters={...}
        )
    )
    return [new_tool]
```

## Best Practices

1. **Always provide fallback**: Code should work without ADK
2. **Use tools appropriately**: Let agents decide when to use tools
3. **Clear system instructions**: Define agent behavior clearly
4. **Error handling**: Handle ADK failures gracefully
5. **Testing**: Test both ADK and fallback paths

## Troubleshooting

### ADK Not Installed
- Install: `pip install google-adk`
- Or use fallback (automatic)

### Import Errors
- Check ADK version: `pip show google-adk`
- Update if needed: `pip install --upgrade google-adk`

### Agent Not Using Tools
- Check tool definitions
- Verify system instructions
- Check agent initialization

## References

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [ADK Python GitHub](https://github.com/google/adk-python)
- [ADK Examples](https://github.com/google/adk-python/tree/main/examples)

