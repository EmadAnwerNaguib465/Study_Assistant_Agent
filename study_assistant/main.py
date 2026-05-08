import os
import asyncio
from dotenv import load_dotenv

load_dotenv()
from google.adk.runners import InMemoryRunner
from google.genai.types import Content, Part
from workflows.sequential_flow import create_sequential_study_workflow
from workflows.parallel_flow import create_parallel_study_workflow

def run_workflow(workflow, topic: str, session_id: str):
    # Use InMemoryRunner to execute the workflow agent
    runner = InMemoryRunner(workflow)
    
    # Initialize the session for the runner
    asyncio.run(runner.session_service.create_session(
        session_id=session_id, 
        user_id="test_user", 
        app_name="InMemoryRunner"
    ))
    
    # Create the Content payload
    message = Content(role="user", parts=[Part.from_text(text=f"Topic: {topic}")])
    
    # Run the workflow and print emitted events
    events = runner.run(user_id="test_user", session_id=session_id, new_message=message)
    print("\n[Workflow Events]")
    for event in events:
        # Each event contains state updates or agent responses
        print(event)

def run_sequential_example(topic: str):
    print(f"\n--- Running Sequential Workflow for topic: '{topic}' ---")
    workflow = create_sequential_study_workflow()
    try:
        run_workflow(workflow, topic, "seq_session_1")
    except Exception as e:
        print(f"Error running sequential flow: {e}")

def run_parallel_example(topic: str):
    print(f"\n--- Running Parallel Workflow for topic: '{topic}' ---")
    workflow = create_parallel_study_workflow()
    try:
        run_workflow(workflow, topic, "par_session_1")
    except Exception as e:
        print(f"Error running parallel flow: {e}")

if __name__ == "__main__":
    # Make sure you have added your GEMINI_API_KEY to the .env file
    
    sample_topic = "The process of Photosynthesis"
    
    run_sequential_example(sample_topic)
    run_parallel_example(sample_topic)
