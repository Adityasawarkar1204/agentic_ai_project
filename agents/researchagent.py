from transformers import pipeline

class ResearchAgent:
    def __init__(self):
        self.summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

    def act(self, topic):
        """
        Research Agent (Hugging Face):
        - Takes a topic
        - Generates 2–3 research insights using summarizer
        """
        text = f"{topic} is an important concept in AI. Explain its future and challenges."
        summary = self.summarizer(text, max_length=50, min_length=20, do_sample=False)
        
        notes = summary[0]["summary_text"].split(". ")
        
        return {"topic": topic, "notes": notes}




