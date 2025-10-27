class ResearchAgent:
    def __init__(self):
        pass

    def act(self, topic):
        """
        Research Agent:
        - Takes topic
        - Creates 3-4 research notes
        - Returns dictionary with 'topic' and 'notes'
        """
        notes = [
            f"{topic} allows multiple AI agents to work together.",
            f"{topic} is useful for tasks like research, writing, and analysis.",
            f"In {topic}, each agent has a role (Researcher, Writer, Critic).",
            f"{topic} can run step by step or in parallel using orchestration."
        ]

        return {"topic": topic, "notes": notes}

