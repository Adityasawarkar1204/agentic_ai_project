class CriticAgent:
    def __init__(self):
        pass

    def act(self, input_data):
        """
        Critic Agent:
        - Reviews draft and adds suggestions
        """
        topic = input_data["topic"]
        draft = input_data["draft"]

        suggestions = [
            "Provide concrete examples of autonomous AI in daily life.",
            "Add references to recent research or reports.",
            "Discuss possible risks such as job loss or bias."
        ]

        improved = draft + "\n--- Critic Suggestions ---\n"
        for s in suggestions:
            improved += f"* {s}\n"

        return {"topic": topic, "improved_draft": improved}



