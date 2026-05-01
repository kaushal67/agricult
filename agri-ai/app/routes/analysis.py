"""
FastAPI routes for analysis endpoints.
"""
from fastapi import APIRouter, HTTPException, Query
from datetime import datetime
from typing import Optional

from app.models.schemas import (
    FullAnalysisRequest, AnalysisResponse,
    SoilAnalysisRequest, WeatherAnalysisRequest,
    CropHealthRequest, ChatRequest, ChatResponse,
    QuizGenerateRequest, QuizCheckRequest
)
from app.services.orchestrator import AgentOrchestrator
from app.services.llm_service import get_llm_service
from app.services.farm_agent import farm_agent
from app.services.quiz_service import quiz_service

from app.utils.logger import setup_logger

logger = setup_logger(__name__)
router = APIRouter()

# Initialize services
orchestrator = AgentOrchestrator()
llm_service = get_llm_service()


@router.post("/analyze", response_model=AnalysisResponse, tags=["Analysis"])
async def full_analysis(request: FullAnalysisRequest) -> AnalysisResponse:
    """
    Perform complete farm analysis with all agents.
    
    This endpoint runs:
    - Weather analysis
    - Soil analysis
    - Crop health assessment
    - Knowledge retrieval
    - Decision synthesis
    - Action planning
    """
    try:
        logger.info(f"Received analysis request for {request.crop_type}")
        response = orchestrator.run_full_analysis(request)
        return response
    except Exception as e:
        logger.error(f"Error in full analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat_endpoint(request: ChatRequest) -> ChatResponse:
    try:
        logger.info(f"Chat query: {request.query}")
        agent_response = farm_agent.respond(
            query=request.query,
            language=request.language or "en"
        )

        return ChatResponse(
            status=agent_response["status"],
            query=agent_response["query"],
            response=agent_response["response"],
            relevant_knowledge=[],
            language=request.language or "en",
            timestamp=agent_response["timestamp"],
            confidence=agent_response["confidence"],
            tool_used=agent_response["tool_used"],
            metadata=agent_response["metadata"],
        )

    except Exception as e:
        logger.error(f"Error in chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/quiz/generate", tags=["Learning"])
async def generate_quiz(request: QuizGenerateRequest):
    try:
        quiz = quiz_service.generate_quiz(topic=request.topic, count=request.count)
        return {
            "status": "success",
            "data": quiz,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating quiz: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/quiz/check", tags=["Learning"])
async def check_quiz(request: QuizCheckRequest):
    try:
        result = quiz_service.check_answers(request.questions, request.answers)
        return {
            "status": "success",
            "data": result,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error checking quiz: {e}")
        raise HTTPException(status_code=500, detail=str(e))
@router.post("/soil-analysis", tags=["Analysis"])
async def soil_analysis(request: SoilAnalysisRequest):
    """
    Analyze soil parameters and provide fertilizer recommendations.
    """
    try:
        logger.info(f"Soil analysis for {request.crop_type}")
        
        from app.agents.soil_agent import SoilAgent
        soil_agent = SoilAgent()
        
        result = soil_agent.analyze(
            crop_type=request.crop_type,
            nitrogen=request.nitrogen,
            phosphorus=request.phosphorus,
            potassium=request.potassium,
            ph_level=request.ph_level,
            moisture=request.moisture,
            location=request.location,
            language=request.language or "en"
        )
        
        return {
            "status": "success",
            "data": result,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        logger.error(f"Error in soil analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/weather-analysis", tags=["Analysis"])
async def weather_analysis(request: WeatherAnalysisRequest):
    """
    Analyze weather conditions and provide crop recommendations.
    """
    try:
        logger.info(f"Weather analysis for {request.crop_type}")
        
        from app.agents.weather_agent import WeatherAgent
        weather_agent = WeatherAgent()
        
        result = weather_agent.analyze(
            location=request.location,
            crop_type=request.crop_type,
            temperature=request.current_temperature,
            rainfall=request.rainfall,
            humidity=request.humidity,
            wind_speed=request.wind_speed,
            language=request.language or "en"
        )
        
        return {
            "status": "success",
            "data": result,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        logger.error(f"Error in weather analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/crop-health", tags=["Analysis"])
async def crop_health_analysis(request: CropHealthRequest):
    """
    Analyze crop health and disease symptoms.
    """
    try:
        logger.info(f"Crop health analysis for {request.crop_type}")
        
        from app.agents.crop_health_agent import CropHealthAgent
        health_agent = CropHealthAgent()
        
        result = health_agent.analyze(
            crop_type=request.crop_type,
            symptoms=request.symptoms,
            field_stage=request.field_stage,
            affected_area_percentage=request.affected_area_percentage,
            language=request.language or "en"
        )
        
        return {
            "status": "success",
            "data": result,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        logger.error(f"Error in crop health analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/vector-store-status", tags=["System"])
async def vector_store_status():
    """
    Get vector store status and statistics.
    """
    try:
        from app.agents.knowledge_agent import KnowledgeRetrievalAgent
        knowledge_agent = KnowledgeRetrievalAgent()
        
        status = knowledge_agent.get_vector_store_status()
        return {
            "status": "success",
            "data": status
        }
    
    except Exception as e:
        logger.error(f"Error getting vector store status: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/search-knowledge", tags=["RAG"])
async def search_knowledge(
    query: str = Query(..., description="Search query"),
    crop_type: str = Query(..., description="Crop type for context"),
    num_results: int = Query(5, ge=1, le=10)
):
    """
    Search agricultural knowledge base.
    """
    try:
        logger.info(f"Knowledge search: {query}")
        
        from app.agents.knowledge_agent import KnowledgeRetrievalAgent
        knowledge_agent = KnowledgeRetrievalAgent()
        
        result = knowledge_agent.retrieve_knowledge(
            query=query,
            crop_type=crop_type,
            num_results=num_results
        )
        
        return {
            "status": "success",
            "data": result,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        logger.error(f"Error in knowledge search: {e}")
        raise HTTPException(status_code=500, detail=str(e))
