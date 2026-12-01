from .base_agent import BaseAgent
from .echo_agent import EchoAgent
from .wordcount_agent import WordCountAgent

AGENTS = {
    "echo": EchoAgent(),
    "wordcount": WordCountAgent(),
}

__all__ = ["BaseAgent", "EchoAgent", "WordCountAgent", "AGENTS"]
