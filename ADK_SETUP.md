# Google ADK Setup and Verification

## Quick Setup

### 1. Install Google ADK

```bash
pip install google-adk
```

### 2. Verify Installation

```python
python -c "from google import adk; print('ADK installed successfully')"
```

### 3. Set API Key

```bash
export GOOGLE_API_KEY=your_api_key_here
```

## How to Verify ADK is Working

### Check Agent Initialization

When you start the app, you should see:
```
✅ ADK Agent 'LearningAgent' initialized successfully
✅ ADK Agent 'ProblemAgent' initialized successfully
✅ ADK Agent 'ChatAgent' initialized successfully
```

### If ADK Not Available

You'll see:
```
Warning: google-adk not installed. Install with: pip install google-adk
```

The app will automatically fall back to Gemini API and still work.

## Testing ADK Agents

### Test Learning Agent

```python
from agents.learning_agent import LearningAgent

agent = LearningAgent()
concept = agent.get_concept_details("arrays")
print(concept)
```

### Test Problem Agent

```python
from agents.problem_agent import ProblemAgent

agent = ProblemAgent()
concepts = agent.get_required_concepts("1")
print(concepts)
```

### Test Chat Agent

```python
from agents.chat_agent import ChatAgent

agent = ChatAgent()
response = agent.process_text_chat("ಸರಣಿ ಎಂದರೇನು?")
print(response)
```

## ADK Features in Use

### 1. Tool Usage
Agents can use tools to:
- Search for information
- Generate code
- Analyze problems
- Make decisions

### 2. Agentic Behavior
Agents:
- Decide when to use tools
- Make autonomous choices
- Adapt to context
- Provide intelligent responses

### 3. System Instructions
Each agent has specific instructions:
- LearningAgent: Focus on teaching concepts
- ProblemAgent: Focus on problem solving
- ChatAgent: Focus on conversation

## Troubleshooting

### Issue: "google-adk not installed"
**Solution**: `pip install google-adk`

### Issue: "ADK Agent initialization failed"
**Solution**: 
- Check API key is set
- Verify internet connection
- Check ADK version: `pip show google-adk`

### Issue: "Agents not using tools"
**Solution**:
- Tools are optional - agents work without them
- Check tool definitions in agent classes
- Verify ADK version supports tools

## Current Status

✅ **Base ADK Framework**: Implemented
✅ **Agent Classes**: All inherit from BaseADKAgent
✅ **Tool Definitions**: Tools defined for each agent
✅ **Fallback Support**: Works without ADK
✅ **Error Handling**: Graceful degradation

## Next Steps

1. Install ADK: `pip install google-adk`
2. Test agents individually
3. Verify tool usage in logs
4. Monitor agent decisions

## Notes

- ADK is optional - app works without it
- Fallback to Gemini API is automatic
- All features work in both modes
- ADK provides enhanced agentic behavior

