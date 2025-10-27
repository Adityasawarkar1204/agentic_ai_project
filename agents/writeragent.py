class WriterAgent:
    def __init__(self):
        pass

    def act(self, input_data):
        """
        Writer Agent:
        - Takes research notes
        - Builds a draft article
        - Returns dictionary with 'topic' and 'draft'
        """
        topic = input_data["topic"]
        notes = input_data["notes"]

        draft = f"--- Draft Article on {topic} ---\n\n"
        draft += f"{topic} is an important idea in Artificial Intelligence.\n\n"

        for point in notes:
            draft += f"- {point}\n"

        draft += f"\nIn conclusion, {topic} helps in building structured AI systems."

        return {"topic": topic, "draft": draft}


