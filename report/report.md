# Agentic AI — Individual Assignment Report

## 1. Overview
The goal of this project is to build a **multi-agent system** that performs a research-to-article workflow.  
This demonstrates how multiple specialized agents can collaborate step by step to complete a complex task.  

The system is divided into three agents:
- **ResearchAgent** → Collects 3–4 key notes about the given topic  
- **WriterAgent** → Converts the research notes into a structured draft article  
- **CriticAgent** → Reviews the draft and provides suggestions for improvement  

The entire workflow is controlled by an **Orchestrator**, which ensures smooth execution of all agents, while a **Logger** records each step for reproducibility.

## 2. Architecture
The system is designed as a **sequential pipeline**, where the output of one agent becomes the input for the next.  
This ensures that each agent has a clear role and the workflow is easy to follow.

### Workflow Steps
1. The **user enters a topic** (e.g., *The future of Agentic AI and autonomous system*).  
2. The **ResearchAgent** collects 3–4 key notes about the topic.  
3. The **WriterAgent** takes these notes and creates a structured draft article.  
4. The **CriticAgent** reviews the draft and adds suggestions for improvement.  
5. The **Logger** records each step with timestamps for reproducibility.  
6. The **final article** (draft + suggestions) is stored in the `outputs/` folder.  

### Pipeline Diagram (text form)
Topic → ResearchAgent → WriterAgent → CriticAgent → Final Article


## 3. Implementation Details
The system has been implemented in **Python 3.10**.  
It consists of three agents, one orchestrator, and a logger. Each agent is modular and communicates with the next using dictionaries.  
This design makes the workflow simple, transparent, and easy to debug.

### ResearchAgent
- **Role:** Acts like a researcher.  
- **Input:** A topic entered by the user (e.g., "The future of Agentic AI and autonomous systems*").  
- **Process:** Generates 3–4 key notes or insights about the topic.  
- **Output Format:**
  ```python
  {
    "topic": "The future of Agentic AI and autonomous systems",
    "notes": [
        "The future of Agentic AI will involve collaboration between multiple autonomous systems.",
        "Agentic AI can automate tasks in healthcare, education, and transportation.",
        "Challenges include ethics, safety, and accountability.",
        "It may reshape how humans and machines work together."
    ]
  }


## 4. Results

The system was tested with the topic **"The future of Agentic AI and autonomous systems"**.  
The pipeline executed successfully and produced the expected output.  

### Console Log
[2025-10-27 12:37:33] Starting research on topic: The future of Agentic AI and autonomous systems
[2025-10-27 12:37:33] Pipeline complete. Final article saved to outputs/final_article.txt


### Generated Output (outputs/final_article.txt)
--- Draft Article on The future of Agentic AI and autonomous systems ---

The future of Agentic AI and autonomous systems is becoming one of the most important areas of Artificial Intelligence.

Key insights include:
- The future of The future of Agentic AI and autonomous systems will involve collaboration between multiple autonomous AI systems.
- The future of Agentic AI and autonomous systems can automate tasks across industries such as healthcare, education, and transportation.
- Challenges in The future of Agentic AI and autonomous systems include safety, ethics, and accountability.
- In coming years, The future of Agentic AI and autonomous systems may reshape how humans and machines work together.

In conclusion, the future of The future of Agentic AI and autonomous systems will depend on innovation, regulation, and ethical design.

--- Critic Suggestions ---
* Provide concrete examples of autonomous AI in daily life.
* Add references to recent research or reports.
* Discuss possible risks such as job loss or bias.

## 5. Learnings & Improvements
### Learnings
- Learned how to design agents with clear roles (Research, Writer, Critic).
- Understood how to pass data step by step between agents using dictionary formats.
- Gained experience in writing modular Python code with separate files and classes.
- Learned how to use an Orchestrator to connect multiple agents into one pipeline.
- Understood the importance of logging for reproducibility and debugging.
- Practiced preparing project deliverables (code, report, demo) 

### Improvements (Future Scope)
  
- Add an iterative loop (Critic → Writer → Critic) so the article improves multiple times.

- Connect the ResearchAgent to real data sources (Wikipedia API, web search) instead of static notes.

- Integrate RAG (Retrieval-Augmented Generation) for more factual accuracy.

- Add a Streamlit/Gradio UI for interactive demo instead of command line.

- Include evaluation metrics (e.g., readability score, token count) to measure article quality.

- Expand CriticAgent to check grammar and plagiarism in future versions.
