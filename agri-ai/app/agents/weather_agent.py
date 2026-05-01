"""
Weather Agent for AgriMind.
Analyzes weather conditions and makes crop recommendations.
"""
from typing import Dict, Any, Optional
from datetime import datetime
from app.utils.logger import setup_logger
from app.services.llm_service import get_llm_service

logger = setup_logger(__name__)

class WeatherAgent:
    """
    Agent responsible for weather analysis and recommendations.
    """
    
    def __init__(self):
        self.name = "WeatherAgent"
        self.role = "Agricultural Weather Specialist"
        self.goal = "Analyze weather conditions and provide crop-specific recommendations"
        self.llm_service = get_llm_service()
    
    def analyze(self,
                location: str,
                crop_type: str,
                temperature: float,
                rainfall: float,
                humidity: float,
                wind_speed: float,
                language: str = "en") -> Dict[str, Any]:
        """
        Analyze weather conditions for crop.
        
        Args:
            location: Farm location
            crop_type: Type of crop
            temperature: Current temperature in Celsius
            rainfall: Rainfall in mm
            humidity: Humidity percentage
            wind_speed: Wind speed in km/h
            language: Response language
        
        Returns:
            Weather analysis with recommendations
        """
        logger.info(f"Analyzing weather for {crop_type} in {location}")
        
        # Create weather assessment prompt
        assessment_prompt = self._create_assessment_prompt(
            location, crop_type, temperature, rainfall, humidity, wind_speed
        )
        
        # Get LLM analysis
        analysis = self.llm_service.generate(
            assessment_prompt,
            system_prompt=self._get_system_prompt(),
            max_tokens=512
        )
        
        # Calculate confidence based on data completeness
        confidence = self._calculate_confidence(temperature, rainfall, humidity, wind_speed)
        
        return {
            "agent_name": self.name,
            "role": self.role,
            "analysis": analysis,
            "confidence": confidence,
            "metadata": {
                "crop_type": crop_type,
                "location": location,
                "temperature": temperature,
                "rainfall": rainfall,
                "humidity": humidity,
                "wind_speed": wind_speed,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def _create_assessment_prompt(self,
                                   location: str,
                                   crop_type: str,
                                   temperature: float,
                                   rainfall: float,
                                   humidity: float,
                                   wind_speed: float) -> str:
        """Create assessment prompt for weather analysis."""
        return f"""
        Analyze the following weather conditions for {crop_type} farming in {location}:
        
        Current Weather Data:
        - Temperature: {temperature}°C
        - Rainfall: {rainfall}mm
        - Humidity: {humidity}%
        - Wind Speed: {wind_speed}km/h
        
        Provide:
        1. Overall weather suitability for {crop_type}
        2. Potential risks or favorable conditions
        3. Immediate recommendations (watering, pest management, harvesting timing)
        4. Next 3-day forecast impact
        5. Confidence level in recommendations
        
        Be specific and actionable for farmers.
        """
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for weather specialist."""
        return """You are an expert agricultural meteorologist with deep knowledge of:
        - Crop-weather interactions
        - Seasonal patterns and climate impact
        - Water management and irrigation timing
        - Pest/disease weather relationships
        
        Provide practical, farmer-friendly recommendations."""
    
    def _calculate_confidence(self, *values) -> float:
        """Calculate confidence score based on data quality."""
        # All values present = high confidence
        base_confidence = 0.8
        
        # Penalize extreme values
        temp, rainfall, humidity, wind = values
        
        if temp > 50 or temp < -10:
            base_confidence -= 0.1
        if humidity > 100 or humidity < 0:
            base_confidence -= 0.1
        if wind < 0:
            base_confidence -= 0.1
        
        return min(0.95, max(0.5, base_confidence))
