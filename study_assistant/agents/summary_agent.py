from google.adk.agents import LlmAgent

def get_summary_agent():
    return LlmAgent(
        name="summarizer",
        model="gemini-2.5-flash",
        instruction="You are a summarizing assistant. Take the detailed research provided and create a concise, easy-to-read summary with bullet points for key takeaways.",
    )
