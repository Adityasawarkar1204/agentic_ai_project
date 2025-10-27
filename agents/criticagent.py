class CriticAgent:
    def __init__(self):
        pass

    def act(self, input_data):
        """
        Critic Agent:
        - Takes the draft
        - Adds suggestions
        - Returns dictionary with 'topic' and 'improved_draft'
        """
        topic = input_data["topic"]
        draft = input_data["draft"]

        suggestions = [
            "Add more real-world examples.",
            "Include references or citations.",
            "Make the introduction more detailed."
        ]

        improved = draft + "\n\n--- Critic Suggestions ---\n"
        for s in suggestions:
            improved += f"* {s}\n"

        return {"topic": topic, "improved_draft": improved}


