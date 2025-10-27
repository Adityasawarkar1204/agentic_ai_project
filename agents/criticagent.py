from transformers import pipeline

class CriticAgent:
    def __init__(self):
        self.summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

    def act(self, input_data):
        topic = input_data["topic"]
        draft = input_data["draft"]

        # Summarize draft to simulate critique
        critique_summary = self.summarizer(draft, max_length=80, min_length=30, do_sample=False)
        
        suggestions = [
            "Add real-world examples.",
            "Include citations or references.",
            "Make the introduction more engaging."
        ]

        improved = draft + "\n\n--- Critic Suggestions ---\n"
        for s in suggestions:
            improved += f"* {s}\n"

        return {"topic": topic, "improved_draft": improved}




