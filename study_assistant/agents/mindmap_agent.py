from google.adk.agents import LlmAgent

def get_mindmap_agent():
    return LlmAgent(
        name="mindmap_designer",
        model="gemini-2.5-flash",
        instruction="You are a mindmap generation assistant. Organize the core concepts from the research into a hierarchical text-based mind map (using markdown lists) representing relationships.",
    )
