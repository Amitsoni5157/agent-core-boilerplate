from abc import ABC, abstractmethod
from typing import List, Any
from langchain_core.language_models.chat_models import BaseChatModel

class BaseAgent(ABC):
    """
    Abstract Base Class that defines the mandatory lifecycle methods 
    and architectural contracts for all custom LLM agents in the system.
    """
    def __init__(self, llm: BaseChatModel, tools: List[Any]):
        self.llm = llm
        self.tools = tools
        super().__init__()

    @abstractmethod
    def _create_prompt(self) -> Any:
        """Abstract method to construct and return the specific prompt template matrix."""
        pass

    @abstractmethod
    def _create_executor(self) -> Any:
        """Abstract method to compile the agent wrapper and its runtime execution context."""
        pass

    @abstractmethod
    def execute(self, query: str, session_id: str) -> str:
        """Abstract method acting as the entry trigger to run user queries through the engine."""
        pass