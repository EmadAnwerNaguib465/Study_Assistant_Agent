from google.adk.agents import LlmAgent

def get_quiz_agent():
    return LlmAgent(
        name="quiz_generator",
        model="gemini-2.5-flash",
        instruction="You are a quiz generation assistant. Based on the provided research or topic, generate a 5-question multiple-choice quiz to test the user's understanding.",
    )
