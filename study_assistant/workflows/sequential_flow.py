from google.adk.agents import SequentialAgent
from agents.research_agent import get_research_agent
from agents.summary_agent import get_summary_agent
from agents.quiz_agent import get_quiz_agent

def create_sequential_study_workflow():
    """
    Creates a sequential workflow where output of one agent is passed to the next.
    Workflow: Research -> Summary -> Quiz
    """
    researcher = get_research_agent()
    summarizer = get_summary_agent()
    quiz_generator = get_quiz_agent()
    
    # In a SequentialAgent, execution happens in strict predefined order, 
    # passing data between components through a shared session state automatically.
    pipeline = SequentialAgent(
        name="sequential_study_pipeline",
        sub_agents=[researcher, summarizer, quiz_generator]
    )
    
    return pipeline
