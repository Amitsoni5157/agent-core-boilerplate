from typing import List, Any
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.language_models.chat_models import BaseChatModel

from src.agents.base import BaseAgent
from src.memory.database_memory import JSONChatMemoryManager
from src.utils.logger import logger

class CompetitorResearchAgent(BaseAgent):
    """
    A production-grade specialized market research orchestrator agent.
    Combines memory contextual loops with external dynamic action execution tools.
    """
    def __init__(self, llm: BaseChatModel, tools: List[Any]):
        super().__init__(llm, tools=tools)
        self.prompt = self._create_prompt()
        self.executor = self._create_executor()
        # Initialize memory abstraction layer
        self.memory_manager = JSONChatMemoryManager()

    def _create_prompt(self) -> ChatPromptTemplate:
        """Defines the rigid analytical system prompt required by the tool-calling architecture."""
        logger.info("Compiling system prompt templates for Competitor Research Agent.")
        return ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are an expert Corporate Market Researcher. Your job is to find top competitors, "
                    "their retail prices, and key product features for the given product target.\n\n"
                    "CRITICAL OPERATIONAL MANDATES:\n"
                    "1. Utilize the search tool to collect accurate market details.\n"
                    "2. Compile everything into a comprehensive research document.\n"
                    "3. ALWAYS invoke your file saving tool to backup the final textual report locally.\n"
                    "4. Review the past conversation logs to understand user intent adjustments."
                ),
                ("placeholder", "{chat_history}"),
                ("human", "{query}"),
                ("placeholder", "{agent_scratchpad}"),
            ]
        )

    def _create_executor(self) -> AgentExecutor:
        """Assembles the underlying runtime framework agent using Tool Calling bindings."""
        logger.info("Initializing AgentExecutor runtime pipelines.")
        agent = create_tool_calling_agent(
            llm=self.llm,
            prompt=self.prompt,
            tools=self.tools
        )
        return AgentExecutor(agent=agent, tools=self.tools, verbose=True)

    def execute(self, query: str, session_id: str) -> str:
        """
        Coordinates memory loading, system execution, and state persistence 
        to execute the consumer query loop.
        """
        try:
            logger.info(f"Injecting execution cycle for Session: '{session_id}' with Query: '{query}'")
            
            # 1. Fetch raw messages array from localized memory storage matrix
            raw_history = self.memory_manager.get_session_history(session_id)
            
            # 2. Format localized structures into standard list inputs expected by LangChain
            formatted_history = []
            for msg in raw_history:
                role = msg.get("role")
                content = msg.get("content")
                formatted_history.append((role, content))

            # 3. Trigger LLM Execution Pipeline
            response = self.executor.invoke({
                "query": query,
                "chat_history": formatted_history
            })
            
            final_output = response.get("output", "Execution terminated without delivering final text nodes.")

            # 4. Write back new conversation interactions into memory database cluster
            self.memory_manager.add_message_to_session(session_id, "human", query)
            self.memory_manager.add_message_to_session(session_id, "ai", final_output)

            logger.info(f"Successfully processed execution runtime loop for Session: '{session_id}'")
            return final_output

        except Exception as e:
            logger.error(f"Fatal system interruption inside Agent execution thread: {str(e)}")
            return f"Agent Processing Failed: System was unable to process query due to error: {str(e)}"