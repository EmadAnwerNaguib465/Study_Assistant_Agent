from google.adk.agents import ParallelAgent, SequentialAgent
from agents.research_agent import get_research_agent
from agents.flashcard_agent import get_flashcard_agent
from agents.mindmap_agent import get_mindmap_agent
from agents.quiz_agent import get_quiz_agent

def create_parallel_study_workflow():
    """
    Creates a workflow where research is done first, then flashcards, 
    mindmap, and quiz are generated in parallel based on the research context.
    """
    researcher = get_research_agent()
    flashcard_creator = get_flashcard_agent()
    mindmap_designer = get_mindmap_agent()
    quiz_generator = get_quiz_agent()
    
    # The ParallelAgent executes its sub-agents concurrently.
    parallel_content_generators = ParallelAgent(
        name="parallel_content_generation",
        sub_agents=[flashcard_creator, mindmap_designer, quiz_generator]
    )
    
    # We can nest workflow agents: a sequential flow that starts with research, 
    # then passes the shared state/context to the parallel step.
    pipeline = SequentialAgent(
        name="research_then_parallel_pipeline",
        sub_agents=[researcher, parallel_content_generators]
    )
    
    return pipeline
