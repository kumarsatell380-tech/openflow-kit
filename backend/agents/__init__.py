from .base_agent import BaseAgent
from .echo_agent import EchoAgent

AGENTS = {"echo": EchoAgent()}

__all__ = ["BaseAgent", "EchoAgent", "AGENTS"]
