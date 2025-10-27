class ResearchAgent:
    def __init__(self):
        pass

    def act(self, topic):
        """
        Research Agent:
        - Takes a topic
        - Produces 3–4 key research notes
        - Returns dictionary
        """
        notes = [
            f"The future of {topic} will involve collaboration between multiple autonomous AI systems.",
            f"{topic} can automate tasks across industries such as healthcare, education, and transportation.",
            f"Challenges in {topic} include safety, ethics, and accountability.",
            f"In coming years, {topic} may reshape how humans and machines work together."
        ]
        return {"topic": topic, "notes": notes}


