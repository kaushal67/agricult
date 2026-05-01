"""
Agent orchestration service that coordinates all agents.
"""
from typing import Dict, Any, List, Optional
from app.utils.logger import setup_logger
from app.agents.weather_agent import WeatherAgent
from app.agents.soil_agent import SoilAgent
from app.agents.crop_health_agent import CropHealthAgent
from app.agents.knowledge_agent import KnowledgeRetrievalAgent
from app.agents.decision_agent import DecisionAgent
from app.agents.action_agent import ActionAgent
from app.models.schemas import (
    FullAnalysisRequest, AnalysisResponse, ActionRecommendation, AgentOutput
)
from datetime import datetime

logger = setup_logger(__name__)

class AgentOrchestrator:
    """
    Orchestrates all agents to perform comprehensive farm analysis.
    """
    
    def __init__(self):
        self.weather_agent = WeatherAgent()
        self.soil_agent = SoilAgent()
        self.crop_health_agent = CropHealthAgent()
        self.knowledge_agent = KnowledgeRetrievalAgent()
        self.decision_agent = DecisionAgent()
        self.action_agent = ActionAgent()
    
    def run_full_analysis(self, request: FullAnalysisRequest) -> AnalysisResponse:
        """
        Run complete farm analysis using all agents.
        
        Args:
            request: Full analysis request with all farm data
        
        Returns:
            Complete analysis response
        """
        logger.info(f"Starting full analysis for {request.crop_type} in {request.location}")
        
        # Step 1: Run parallel analyses (weather, soil, crop health)
        logger.debug("Step 1: Running parallel agent analyses...")
        
        weather_output = self.weather_agent.analyze(
            location=request.location,
            crop_type=request.crop_type,
            temperature=request.temperature,
            rainfall=request.rainfall,
            humidity=request.humidity,
            wind_speed=request.wind_speed,
            language=request.language
        )
        
        soil_output = self.soil_agent.analyze(
            crop_type=request.crop_type,
            nitrogen=request.nitrogen,
            phosphorus=request.phosphorus,
            potassium=request.potassium,
            ph_level=request.ph_level,
            moisture=request.soil_moisture,
            location=request.location,
            language=request.language
        )
        
        crop_health_output = None
        if request.symptoms:
            crop_health_output = self.crop_health_agent.analyze(
                crop_type=request.crop_type,
                symptoms=request.symptoms,
                field_stage=request.field_stage or "vegetative",
                affected_area_percentage=request.affected_area or 0,
                language=request.language
            )
        
        # Step 2: Retrieve relevant knowledge
        logger.debug("Step 2: Retrieving knowledge...")
        knowledge_output = self.knowledge_agent.retrieve_knowledge(
            query=f"{request.crop_type} farming practices",
            crop_type=request.crop_type,
            context_type="general",
            num_results=3
        )
        
        # Format knowledge context
        knowledge_context = self._format_knowledge_context(knowledge_output)
        
        # Step 3: Make decision
        logger.debug("Step 3: Making decision...")
        agent_outputs = {
            "weather": weather_output,
            "soil": soil_output,
            "crop_health": crop_health_output,
        }
        
        decision_output = self.decision_agent.make_decision(
            crop_type=request.crop_type,
            location=request.location,
            agent_outputs=agent_outputs,
            rag_context=knowledge_context,
            language=request.language
        )
        
        # Step 4: Generate action plan
        logger.debug("Step 4: Generating action plan...")
        action_output = self.action_agent.generate_action_plan(
            crop_type=request.crop_type,
            recommendations=decision_output.get('structured_recommendations', []),
            farm_context={
                'location': request.location,
                'crop_type': request.crop_type
            },
            language=request.language
        )
        
        # Step 5: Format final response
        logger.debug("Step 5: Formatting response...")
        
        final_recommendations = [
            ActionRecommendation(
                action=action.get('action', 'Action'),
                priority=action.get('priority', 'medium'),
                timing='1-3 days',
                expected_outcome='Improved farm condition'
            )
            for action in action_output.get('structured_actions', [])[:5]
        ]
        
        response = AnalysisResponse(
            status="success",
            crop_type=request.crop_type,
            location=request.location,
            weather_analysis=AgentOutput(
                agent_name=weather_output['agent_name'],
                analysis=weather_output['analysis'],
                confidence=weather_output['confidence']
            ),
            soil_analysis=AgentOutput(
                agent_name=soil_output['agent_name'],
                analysis=soil_output['analysis'],
                confidence=soil_output['confidence']
            ),
            crop_health_analysis=AgentOutput(
                agent_name=crop_health_output['agent_name'],
                analysis=crop_health_output['analysis'],
                confidence=crop_health_output['confidence']
            ) if crop_health_output else None,
            knowledge_context=knowledge_context,
            overall_assessment=decision_output.get('overall_assessment', ''),
            recommendations=final_recommendations,
            language=request.language,
            timestamp=datetime.now().isoformat(),
            reasoning_steps=[
                "Weather analysis completed",
                "Soil analysis completed",
                "Crop health assessed",
                "Knowledge retrieved",
                "Decision synthesized",
                "Action plan generated"
            ]
        )
        
        logger.info(f"Analysis completed successfully for {request.crop_type}")
        return response
    
    def _format_knowledge_context(self, knowledge_output: Dict[str, Any]) -> str:
        """Format knowledge base output into readable context."""
        context_parts = []
        
        for chunk in knowledge_output.get('knowledge_chunks', [])[:3]:
            context_parts.append(f"- {chunk.get('title', 'Information')}: {chunk.get('content', '')[:200]}")
        
        return "\n".join(context_parts) if context_parts else "No relevant knowledge found"
