from .base_agent import BaseAgent


class WordCountAgent(BaseAgent):
    name = "wordcount"

    def run(self, task: str) -> dict:
        words = task.split()
        return {
            "agent": self.name,
            "words": len(words),
            "characters": len(task),
        }
