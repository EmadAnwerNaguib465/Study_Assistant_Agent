# Study Assistant Agent using Google ADK

This project demonstrates a multi-agent Study Assistant built using the **Google Agent Development Kit (ADK)**. It implements both sequential and parallel workflows to process study topics into summaries, quizzes, flashcards, and mind maps.

## Architecture

The system leverages the core concepts of Google ADK:
*   **`LlmAgent`**: Acts as the "brains", leveraging models like `gemini-2.5-flash` to reason and generate content.
*   **Workflow Agents (`SequentialAgent`, `ParallelAgent`)**: Act as "managers" that orchestrate the execution flow and handle agent communication through shared context/state.

## Directory Structure

```text
study_assistant/
├── agents/
│   ├── research_agent.py
│   ├── quiz_agent.py
│   ├── summary_agent.py
│   ├── flashcard_agent.py
│   └── mindmap_agent.py
├── workflows/
│   ├── sequential_flow.py
│   └── parallel_flow.py
├── main.py
└── README.md
```

## Agent Communication & Shared Context/State

In the Google ADK, context and state management are handled natively by the framework when using Workflow Agents. 

*   **Sequential Flow (`SequentialAgent`)**: The pipeline automatically passes the output of one step (e.g., the `researcher`'s output) as the context for the next step (e.g., the `summarizer`). This creates a continuous shared session state throughout the pipeline without manual state management.
*   **Parallel Flow (`ParallelAgent`)**: When multiple agents execute concurrently, the `ParallelAgent` provides them all with the exact same incoming state/context (e.g., the results from the initial research phase). It then automatically aggregates their distinct results into a unified output state.

## Setup & Execution

1. Ensure the Google ADK framework is installed in your Python environment.
2. Set your Google API credentials in your environment (e.g., `export GEMINI_API_KEY="your_api_key"`).
3. Run `python main.py` to test both workflows on a sample topic.
