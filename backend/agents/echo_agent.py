from .base_agent import BaseAgent


class EchoAgent(BaseAgent):
    name = "echo"

    def run(self, task: str) -> dict:
        return {"agent": self.name, "result": task}
