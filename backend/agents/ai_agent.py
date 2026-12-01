import os

import requests

from .base_agent import BaseAgent

API_URL = "https://api.groq.com/openai/v1/chat/completions"
SYSTEM_PROMPT = (
    "You are a helpful assistant. Reply in the same language the user "
    "writes in (Tamil or English). Keep answers clear and short."
)


class AIAgent(BaseAgent):
    name = "ai"

    def run(self, task: str) -> dict:
        key = os.getenv("GROQ_API_KEY")
        if not key:
            return {"agent": self.name, "error": "GROQ_API_KEY not set"}
        model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        try:
            r = requests.post(
                API_URL,
                headers={"Authorization": f"Bearer {key}"},
                json={
                    "model": model,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": task},
                    ],
                },
                timeout=30,
            )
            r.raise_for_status()
            reply = r.json()["choices"][0]["message"]["content"]
        except (requests.RequestException, KeyError, IndexError, ValueError) as e:
            return {"agent": self.name, "error": f"AI request failed: {e}"}
        return {"agent": self.name, "result": reply}
