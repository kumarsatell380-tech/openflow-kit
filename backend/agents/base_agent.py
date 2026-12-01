class BaseAgent:
    name = "base"

    def run(self, task: str) -> dict:
        raise NotImplementedError("Agent must implement run()")
