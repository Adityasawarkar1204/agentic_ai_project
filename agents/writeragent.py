class WriterAgent:
    def __init__(self):
        pass

    def act(self, input_data):
        """
        Writer Agent:
        - Takes notes from ResearchAgent
        - Creates a draft article
        """
        topic = input_data["topic"]
        notes = input_data["notes"]

        draft = f"--- Draft Article on {topic} ---\n\n"
        draft += f"{topic} is becoming one of the most important areas of Artificial Intelligence.\n\n"
        draft += "Key insights include:\n"
        for note in notes:
            draft += f"- {note}\n"
        draft += f"\nIn conclusion, the future of {topic} will depend on innovation, regulation, and ethical design.\n"

        return {"topic": topic, "draft": draft}



