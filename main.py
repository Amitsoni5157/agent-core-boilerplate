import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Structural setup and routing imports
from config.settings import settings
from api.routes import router as api_router
from src.utils.logger import logger

# Initialize the main FastAPI instance
app = FastAPI(
    title="Production-Grade Agentic API Boilerplate",
    description=(
        "An enterprise-ready, scalable architecture template for multi-agent workflows. "
        "Built using LangChain, FastAPI, Pydantic-Settings, and local persistent memory streams."
    ),
    version="1.0.0"
)

# Configure Cross-Origin Resource Sharing (CORS) Middleware
# Essential for production to allow your Frontend (React, Next.js, Android/iOS apps) to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, replace wildcard with specific allowed domain strings
    allow_credentials=True,
    allow_methods=["*"],  # Allows GET, POST, OPTIONS, PUT, DELETE, etc.
    allow_headers=["*"],
)

# Bind the operational endpoint routes to the main app instance
app.include_router(api_router)


@app.get("/", tags=["System Health"])
def system_health_check():
    """
    Root endpoint serving as an automated heartbeat or ping status check 
    for cloud load-balancers (AWS ALB, Kubernetes Liveness Probes).
    """
    return {
        "status": "healthy",
        "environment": settings.APP_ENV,
        "message": "Agentic API Microservice is operational and listening."
    }


if __name__ == "__main__":
    logger.info(f"Booting system engine in environment: [{settings.APP_ENV}]")
    logger.info(f"Target Cluster binding initiated on network terminal: http://{settings.HOST}:{settings.PORT}")
    
    # Run the ASGI web server daemon pipeline
    uvicorn.run(
        "main:app", 
        host=settings.HOST, 
        port=settings.PORT, 
        reload=True if settings.APP_ENV == "development" else False
    )