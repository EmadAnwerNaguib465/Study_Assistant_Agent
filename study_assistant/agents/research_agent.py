from google.adk.agents import LlmAgent

def get_research_agent():
    return LlmAgent(
        name="researcher",
        model="gemini-2.5-flash",
        instruction="You are an expert research assistant. Given a topic, gather the most relevant and accurate information, core concepts, and key definitions.",
    )
