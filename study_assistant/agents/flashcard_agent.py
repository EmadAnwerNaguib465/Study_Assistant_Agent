from google.adk.agents import LlmAgent

def get_flashcard_agent():
    return LlmAgent(
        name="flashcard_creator",
        model="gemini-2.5-flash",
        instruction="You are a flashcard creation assistant. Extract key terms and their definitions from the provided text and format them as Q&A flashcards.",
    )
