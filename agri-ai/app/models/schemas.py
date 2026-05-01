"""
Pydantic models for AgriMind API.
"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

# ============= REQUEST MODELS =============

class SoilAnalysisRequest(BaseModel):
    """Model for soil analysis request."""
    crop_type: str = Field(..., description="Type of crop (e.g., wheat, rice, cotton)")
    nitrogen: float = Field(..., ge=0, le=100, description="Nitrogen level (0-100)")
    phosphorus: float = Field(..., ge=0, le=100, description="Phosphorus level (0-100)")
    potassium: float = Field(..., ge=0, le=100, description="Potassium level (0-100)")
    ph_level: float = Field(..., ge=3, le=10, description="Soil pH (3-10)")
    moisture: float = Field(..., ge=0, le=100, description="Soil moisture percentage")
    location: str = Field(..., description="Farm location")
    language: Optional[str] = Field("en", description="Response language (en/hi)")

class WeatherAnalysisRequest(BaseModel):
    """Model for weather analysis request."""
    location: str = Field(..., description="Location for weather analysis")
    crop_type: str = Field(..., description="Crop type")
    current_temperature: float = Field(..., description="Current temperature in Celsius")
    rainfall: float = Field(..., ge=0, description="Rainfall in mm")
    humidity: float = Field(..., ge=0, le=100, description="Humidity percentage")
    wind_speed: float = Field(..., ge=0, description="Wind speed in km/h")
    language: Optional[str] = Field("en", description="Response language (en/hi)")

class CropHealthRequest(BaseModel):
    """Model for crop health analysis request."""
    crop_type: str = Field(..., description="Type of crop")
    symptoms: List[str] = Field(..., description="List of observed symptoms")
    field_stage: str = Field(..., description="Growth stage (seedling, vegetative, reproductive, maturity)")
    affected_area_percentage: float = Field(..., ge=0, le=100, description="Percentage of affected area")
    language: Optional[str] = Field("en", description="Response language (en/hi)")

class ChatRequest(BaseModel):
    """Model for chat/Q&A request."""
    query: str = Field(..., description="Farmer's question")
    context: Optional[Dict[str, Any]] = Field(None, description="Optional context about farm/crop")
    language: Optional[str] = Field("en", description="Response language (en/hi)")

class QuizGenerateRequest(BaseModel):
    """Model for quiz generation request."""
    topic: str = Field("general", description="Agriculture topic for the quiz")
    count: int = Field(5, ge=1, le=10, description="Number of quiz questions")

class QuizCheckRequest(BaseModel):
    """Model for quiz answer checking."""
    questions: List[Dict[str, Any]]
    answers: Dict[int, int]

class FullAnalysisRequest(BaseModel):
    """Model for comprehensive farm analysis."""
    crop_type: str = Field(..., description="Type of crop")
    location: str = Field(..., description="Farm location")
    
    # Soil parameters
    nitrogen: float = Field(..., ge=0, le=100)
    phosphorus: float = Field(..., ge=0, le=100)
    potassium: float = Field(..., ge=0, le=100)
    ph_level: float = Field(..., ge=3, le=10)
    soil_moisture: float = Field(..., ge=0, le=100)
    
    # Weather parameters
    temperature: float
    rainfall: float = Field(..., ge=0)
    humidity: float = Field(..., ge=0, le=100)
    wind_speed: float = Field(..., ge=0)
    
    # Crop health
    symptoms: Optional[List[str]] = None
    field_stage: Optional[str] = None
    affected_area: Optional[float] = Field(None, ge=0, le=100)
    
    language: Optional[str] = Field("en", description="Response language (en/hi)")

# ============= RESPONSE MODELS =============

class AgentOutput(BaseModel):
    """Model for individual agent output."""
    agent_name: str
    analysis: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    metadata: Optional[Dict[str, Any]] = None

class ActionRecommendation(BaseModel):
    """Model for recommended action."""
    action: str
    priority: str = Field(..., description="high/medium/low")
    timing: str
    expected_outcome: str
    implementation_cost: Optional[str] = None

class AnalysisResponse(BaseModel):
    """Model for analysis response."""
    status: str = "success"
    crop_type: str
    location: str
    
    # Agent analyses
    weather_analysis: Optional[AgentOutput] = None
    soil_analysis: Optional[AgentOutput] = None
    crop_health_analysis: Optional[AgentOutput] = None
    knowledge_context: Optional[str] = None
    
    # Final recommendation
    overall_assessment: str
    recommendations: List[ActionRecommendation]
    
    # Metadata
    language: str
    timestamp: str
    reasoning_steps: Optional[List[str]] = None

class ChatResponse(BaseModel):
    """Model for chat response."""
    status: str = "success"
    query: str
    response: str
    relevant_knowledge: Optional[List[str]] = None
    language: str
    timestamp: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    tool_used: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class ReportResponse(BaseModel):
    """Model for generated farm report."""
    status: str = "success"
    report_date: str
    crop_type: str
    location: str
    daily_summary: str
    historical_comparison: Optional[str] = None
    next_7_days_forecast: Optional[str] = None
    critical_actions: List[str]
    language: str

class HealthCheckResponse(BaseModel):
    """Model for health check response."""
    status: str
    version: str
    faiss_index: bool
    groq_connection: bool
    timestamp: str
