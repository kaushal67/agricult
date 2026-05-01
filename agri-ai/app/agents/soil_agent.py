"""
Soil Analysis Agent for AgriMind.
Analyzes soil nutrients and provides fertilization recommendations.
"""
from typing import Dict, Any
from datetime import datetime
from app.utils.logger import setup_logger
from app.services.llm_service import get_llm_service

logger = setup_logger(__name__)

class SoilAgent:
    """
    Agent responsible for soil analysis and fertilizer recommendations.
    """
    
    def __init__(self):
        self.name = "SoilAgent"
        self.role = "Soil Science Specialist"
        self.goal = "Analyze soil parameters and recommend optimal nutrient management"
        self.llm_service = get_llm_service()
    
    def analyze(self,
                crop_type: str,
                nitrogen: float,
                phosphorus: float,
                potassium: float,
                ph_level: float,
                moisture: float,
                location: str,
                language: str = "en") -> Dict[str, Any]:
        """
        Analyze soil parameters and provide recommendations.
        
        Args:
            crop_type: Type of crop
            nitrogen: Nitrogen level (N)
            phosphorus: Phosphorus level (P)
            potassium: Potassium level (K)
            ph_level: Soil pH
            moisture: Soil moisture percentage
            location: Farm location
            language: Response language
        
        Returns:
            Soil analysis with fertilizer recommendations
        """
        logger.info(f"Analyzing soil for {crop_type} in {location}")
        
        # Create soil analysis prompt
        analysis_prompt = self._create_analysis_prompt(
            crop_type, nitrogen, phosphorus, potassium, ph_level, moisture, location
        )
        
        # Get LLM analysis
        analysis = self.llm_service.generate(
            analysis_prompt,
            system_prompt=self._get_system_prompt(),
            max_tokens=512
        )
        
        # Calculate confidence
        confidence = self._calculate_confidence(nitrogen, phosphorus, potassium, ph_level, moisture)
        
        return {
            "agent_name": self.name,
            "role": self.role,
            "analysis": analysis,
            "confidence": confidence,
            "metadata": {
                "crop_type": crop_type,
                "location": location,
                "npk_levels": {
                    "nitrogen": nitrogen,
                    "phosphorus": phosphorus,
                    "potassium": potassium
                },
                "ph_level": ph_level,
                "moisture": moisture,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def _create_analysis_prompt(self,
                                 crop_type: str,
                                 nitrogen: float,
                                 phosphorus: float,
                                 potassium: float,
                                 ph_level: float,
                                 moisture: float,
                                 location: str) -> str:
        """Create analysis prompt for soil assessment."""
        return f"""
        Analyze soil condition for {crop_type} farming in {location}:
        
        Soil Parameters:
        - Nitrogen (N): {nitrogen} ppm
        - Phosphorus (P): {phosphorus} ppm
        - Potassium (K): {potassium} ppm
        - pH Level: {ph_level}
        - Moisture: {moisture}%
        
        Provide:
        1. Assessment of NPK balance for {crop_type}
        2. pH suitability (optimal pH for {crop_type} is typically 6.0-7.5)
        3. Moisture status and irrigation needs
        4. Specific fertilizer recommendations with quantities
        5. Organic vs inorganic suggestions
        6. Application timing
        7. Expected crop yield impact and risk factors
        
        Be specific with fertilizer types and amounts.
        """
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for soil scientist."""
        return """You are an expert soil and crop nutrition specialist with knowledge of:
        - NPK requirements for different crops
        - Soil pH management and nutrient availability
        - Fertilizer types, brands, and application rates
        - Organic farming practices
        - Indian soil conditions and farming practices
        
        Provide detailed, cost-effective recommendations."""
    
    def _calculate_confidence(self,
                              nitrogen: float,
                              phosphorus: float,
                              potassium: float,
                              ph_level: float,
                              moisture: float) -> float:
        """Calculate confidence score based on parameter quality."""
        confidence = 0.85
        
        # Check if values are in reasonable ranges
        if nitrogen < 0 or nitrogen > 500:
            confidence -= 0.15
        if phosphorus < 0 or phosphorus > 500:
            confidence -= 0.15
        if potassium < 0 or potassium > 500:
            confidence -= 0.15
        if ph_level < 3 or ph_level > 10:
            confidence -= 0.15
        if moisture < 0 or moisture > 100:
            confidence -= 0.15
        
        return max(0.5, confidence)
