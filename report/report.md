# Agentic AI — Individual Assignment Report

## 1. Overview
The goal of this project is to build a multi-agent system that performs a research-to-article workflow.
This demonstrates how multiple specialized agents can collaborate step by step to complete a complex task.

For this implementation, instead of using external API keys (like OpenAI or SerpAPI), I used Hugging Face pipeline models such as "facebook/bart-large-cnn" and "sshleifer/distilbart-cnn-12-6".
These models run locally, are free to use, and make the system reproducible without depending on internet APIs.

The system is divided into three agents:

ResearchAgent → Uses Hugging Face summarization models to collect 3–4 key notes about the given topic

WriterAgent → Converts the research notes into a structured draft article (template-based + optional text-generation models)

CriticAgent → Reviews the draft and provides suggestions for improvement

The entire workflow is controlled by an Orchestrator, which ensures smooth execution of all agents, while a Logger records each step for reproducibility.

## 2. Architecture
- The system is designed as a sequential pipeline, where the output of one agent becomes the input for the next.
- This ensures that each agent has a clear role and the workflow is easy to follow.
# Workflow Steps
- The user enters a topic (e.g., The future of Agentic AI and autonomous systems).
- The ResearchAgent uses a Hugging Face summarization model (e.g., facebook/bart-large-cnn or sshleifer/distilbart-cnn-12-6) to generate 3–4 short research notes.
- The WriterAgent takes these notes and creates a structured draft article. It uses a template-based approach to guarantee clean output, while optionally integrating Hugging Face text-generation models (like distilgpt2 or EleutherAI/gpt-neo-125M).
- The CriticAgent reviews the draft. It can use Hugging Face summarization again to extract a critique and then append improvement suggestions.
- The Logger records each step with timestamps for reproducibility.
- The final article (draft + suggestions) is stored in the outputs/ folder.

### Pipeline Diagram (text form)
Topic → ResearchAgent (Hugging Face Summarizer) → WriterAgent (Template / Generator) → CriticAgent (Summarizer + Suggestions) → Final Article

## 3. Implementation Details
The system has been implemented in **Python 3.10**.  
It consists of three agents, one orchestrator, and a logger. Each agent is modular and communicates with the next using dictionaries.  
This design makes the workflow simple, transparent, and easy to debug.

### ResearchAgent
- **Role:** Acts like a researcher.  
- **Model Used:** "facebook/bart-large-cnn" (summarization) or its smaller distilled version "sshleifer/distilbart-cnn-12-6"
- **Input:** A topic entered by the user (e.g., "The future of Agentic AI and autonomous systems*").  
- **Process:** Generates 3–4 key notes or insights about the topic.  
- **Output Format:**

## 4. Results

The system was tested with the topic **"The future of Agentic AI and autonomous systems"**.  
The pipeline executed successfully and produced the expected output.  

### Console Log
[2025-10-27 15:46:18] Starting research on topic: future of Agentic AI and autonomous systems
[2025-10-27 15:46:53] Pipeline complete. Final article saved to outputs/final_article.txt


### Generated Output (outputs/final_article.txt)
--- Draft Article on The future of Agentic AI and autonomous systems ---

The future of Agentic AI and autonomous systems is a key area in Artificial Intelligence.  
It will enable multiple intelligent agents to collaborate on complex tasks.  
These systems can automate work in healthcare, education, and transportation.  
Challenges include safety, ethics, and accountability.  
The future of Agentic AI will depend on innovation and responsible design.  

--- Critic Suggestions ---
* Add real-world examples.  
* Include citations or references.  
* Make the introduction more engaging.  

## 5. Learnings & Improvements
### Learnings
- Learned how to design agents with specific roles (ResearchAgent, WriterAgent, CriticAgent).
- Understood how to orchestrate a sequential pipeline, where each agent’s output becomes the input for the next.
- Gained experience in using Hugging Face pipelines (e.g., facebook/bart-large-cnn) to simulate research and summarization without external APIs.
- Learned the importance of logging to track workflow execution and debugging.
- Improved understanding of how multi-agent collaboration can mimic real-world team workflows (researcher → writer → editor).
- Practiced preparing complete project deliverables (code, report, and outputs) similar to real hackathon tasks.

### Improvements (Future Scope)
- Replace static Hugging Face summarizer with live data sources (Wikipedia API, web search) to make research dynamic.
- Integrate RAG (Retrieval-Augmented Generation) for grounding responses with factual references.
- Build a simple UI (Streamlit/Gradio) to make the pipeline interactive and user-friendly.
- Expand CriticAgent to check for grammar, readability, and plagiarism.
- Add evaluation metrics (readability score, token count, accuracy check) to measure article quality automatically.
