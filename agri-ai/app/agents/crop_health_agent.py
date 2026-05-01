"""
Crop Health Agent for AgriMind.
Analyzes crop diseases and pest issues.
"""
from typing import Dict, Any, List, Optional
from datetime import datetime
from app.utils.logger import setup_logger
from app.services.llm_service import get_llm_service

logger = setup_logger(__name__)

class CropHealthAgent:
    """
    Agent responsible for crop health analysis and disease management.
    """
    
    def __init__(self):
        self.name = "CropHealthAgent"
        self.role = "Plant Pathology and Pest Management Specialist"
        self.goal = "Identify crop diseases and pests, provide treatment strategies"
        self.llm_service = get_llm_service()
    
    def analyze(self,
                crop_type: str,
                symptoms: List[str],
                field_stage: str,
                affected_area_percentage: float,
                language: str = "en") -> Dict[str, Any]:
        """
        Analyze crop health and disease symptoms.
        
        Args:
            crop_type: Type of crop
            symptoms: List of observed symptoms
            field_stage: Growth stage (seedling, vegetative, reproductive, maturity)
            affected_area_percentage: Percentage of field affected
            language: Response language
        
        Returns:
            Crop health analysis with treatment recommendations
        """
        logger.info(f"Analyzing health of {crop_type} at {field_stage} stage")
        
        # Create health analysis prompt
        analysis_prompt = self._create_analysis_prompt(
            crop_type, symptoms, field_stage, affected_area_percentage
        )
        
        # Get LLM analysis
        analysis = self.llm_service.generate(
            analysis_prompt,
            system_prompt=self._get_system_prompt(),
            max_tokens=512
        )
        
        # Calculate confidence
        confidence = self._calculate_confidence(symptoms, affected_area_percentage)
        
        return {
            "agent_name": self.name,
            "role": self.role,
            "analysis": analysis,
            "confidence": confidence,
            "metadata": {
                "crop_type": crop_type,
                "symptoms": symptoms,
                "field_stage": field_stage,
                "affected_area": affected_area_percentage,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def _create_analysis_prompt(self,
                                 crop_type: str,
                                 symptoms: List[str],
                                 field_stage: str,
                                 affected_area_percentage: float) -> str:
        """Create analysis prompt for crop health."""
        symptoms_str = "\n".join([f"- {s}" for s in symptoms])
        
        return f"""
        Analyze crop health for {crop_type} at {field_stage} stage:
        
        Observed Symptoms:
        {symptoms_str}
        
        Affected Area: {affected_area_percentage}%
        Growth Stage: {field_stage}
        
        Provide:
        1. Likely disease/pest identification
        2. Severity assessment (mild/moderate/severe)
        3. Urgency of treatment
        4. Recommended treatments (chemical and organic options)
        5. Chemical names with application rates
        6. Timeline for treatment and expected recovery
        7. Preventive measures for future
        8. Resistant varieties if applicable
        9. Isolation/quarantine recommendations
        
        Be specific about products, dosages, and safety precautions.
        """
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for plant pathologist."""
        return """You are an expert plant pathologist and integrated pest management (IPM) specialist with:
        - Deep knowledge of crop diseases and pests
        - Expertise in chemical and organic pest control
        - Understanding of different crop growth stages
        - Knowledge of Indian agricultural context and available treatments
        
        Provide comprehensive, actionable disease management plans."""
    
    def _calculate_confidence(self, symptoms: List[str], affected_area: float) -> float:
        """Calculate confidence score based on symptom clarity and severity."""
        confidence = 0.75
        
        # More symptoms = more data
        if len(symptoms) >= 3:
            confidence += 0.1
        elif len(symptoms) == 0:
            confidence -= 0.25
        
        # Moderate affected area = more typical
        if 5 <= affected_area <= 80:
            confidence += 0.1
        elif affected_area == 0 or affected_area > 100:
            confidence -= 0.1
        
        return max(0.5, min(0.95, confidence))
