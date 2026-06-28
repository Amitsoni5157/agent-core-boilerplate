from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.tools import Tool

# Core structural system imports
from config.settings import settings
from src.tools.search import competitor_web_search
from src.tools.file_ops import save_report_to_disk
from src.agents.research_agent import CompetitorResearchAgent
from src.utils.logger import logger
from langchain_core.tools import StructuredTool


router = APIRouter(tags=["Research Agent Endpoints"])

# Define input validation schema for HTTP Requests
class ResearchRequestBody(BaseModel):
    product_name: str = Field(
        ..., 
        description="The target product or topic profile to initiate competitor analysis for.",
        example="Samsung Galaxy S24"
    )
    session_id: str = Field(
        ..., 
        description="Unique session tracker or conversational thread identifier.",
        example="user_session_101"
    )


@router.post("/api/research")
async def run_market_research(payload: ResearchRequestBody):
    """
    HTTP POST Endpoint that intercepts external consumer payloads, 
    orchestrates agent execution lifecycles, and serves standardized JSON arrays.
    """
    try:
        logger.info(
            f"API Endpoint reached. Target: '{payload.product_name}' | Session: '{payload.session_id}'"
        )
        
        # 1. Instantiate the language model backend using configurations securely
        llm = ChatGroq(
            model="llama-3.3-70b-versatile", 
            groq_api_key=settings.GROQ_API_KEY,
            temperature=0.3 # Low temperature for more factual research output
        )
        
        # 2. Package standalone python utilities into standardized LangChain Tool models
        tools = [
            StructuredTool.from_function(
                func=competitor_web_search,
                name="Web_Competitor_Search",
                description="Use this tool to lookup real-time competitor pricing and features on the live internet."
            ),
            StructuredTool.from_function(
                func=save_report_to_disk,
                name="Save_Report_To_File",
                description="Use this tool to save your finalized text research document into local system files."
            )
        ]
        
        # 3. Instantiate our custom orchestrator agent layer
        agent = CompetitorResearchAgent(llm=llm, tools=tools)
        
        # 4. Trigger processing pipeline
        agent_output = agent.execute(query=payload.product_name, session_id=payload.session_id)
        
        # 5. Serve production structural JSON contract response
        return {
            "status": "success",
            "meta": {
                "session_id": payload.session_id,
                "target_queried": payload.product_name
            },
            "data": {
                "execution_output": agent_output
            }
        }
        
    except Exception as api_err:
        logger.critical(f"HTTP Gateway thread collapsed unexpectedly: {str(api_err)}")
        raise HTTPException(
            status_code=500, 
            detail=f"Internal Server Failure: Processing thread crashed: {str(api_err)}"
        )