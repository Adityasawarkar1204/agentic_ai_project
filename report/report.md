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
1. The **user enters a topic** (e.g., *Agentic AI*).  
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
- **Input:** A topic entered by the user (e.g., "Agentic AI").  
- **Process:** Generates 3–4 key notes or insights about the topic.  
- **Output Format:**
  ```python
  {
    "topic": "Agentic AI",
    "notes": [
        "Agentic AI allows multiple AI agents to work together.",
        "Agentic AI is useful for tasks like research, writing, and analysis.",
        ...
    ]
  }


## 4. Results

The system was tested with the topic **"Agentic AI"**.  
The pipeline executed successfully and produced the expected output.  

### Console Log
[2025-10-27 10:41:57] Starting research on topic: Agentic AI
[2025-10-27 10:41:57] Pipeline complete. Final article saved to outputs/final_article.txt

### Generated Output (outputs/final_article.txt)
--- Draft Article on Agentic AI ---

Agentic AI is an important idea in Artificial Intelligence.

- Agentic AI allows multiple AI agents to work together.
- Agentic AI is useful for tasks like research, writing, and analysis.
- In Agentic AI, each agent has a role (Researcher, Writer, Critic).
- Agentic AI can run step by step or in parallel using orchestration.

In conclusion, Agentic AI helps in building structured AI systems.

--- Critic Suggestions ---
* Add more real-world examples.
* Include references or citations.
* Make the introduction more detailed.


## 5. Learnings & Improvements

### Learnings
- Learned how to **design agents with clear roles** (Research, Writer, Critic).  
- Understood how to **pass data step by step** between agents using dictionary formats.  
- Gained experience in writing **modular Python code** with separate files and classes.  
- Learned how to use an **Orchestrator** to connect multiple agents into one pipeline.  
- Understood the importance of **logging** for reproducibility and debugging.  
- Practiced preparing **project deliverables** (code, report, demo).  

### Improvements (Future Scope)
- Add an **iterative loop** (Critic → Writer → Critic) so the article improves multiple times.  
- Connect the ResearchAgent to **real data sources** (Wikipedia API, web search) instead of static notes.  
- Integrate **RAG (Retrieval-Augmented Generation)** for more factual accuracy.  
- Add a **Streamlit/Gradio UI** for interactive demo instead of command line.  
- Include **evaluation metrics** (e.g., readability score, token count) to measure article quality.  
- Expand CriticAgent to check grammar and plagiarism in future versions.  

