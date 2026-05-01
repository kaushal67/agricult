"""
Decision Agent for AgriMind.
Coordinates all agents and makes final farming decisions.
"""
from typing import Dict, Any, List, Optional
from datetime import datetime
from app.utils.logger import setup_logger
from app.services.llm_service import get_llm_service

logger = setup_logger(__name__)

class DecisionAgent:
    """
    Agent responsible for coordinating other agents and making final decisions.
    """
    
    def __init__(self):
        self.name = "DecisionAgent"
        self.role = "Farm Decision Coordinator"
        self.goal = "Synthesize information from all agents to make optimal farming decisions"
        self.llm_service = get_llm_service()
    
    def make_decision(self,
                     crop_type: str,
                     location: str,
                     agent_outputs: Dict[str, Dict[str, Any]],
                     rag_context: Optional[str] = None,
                     language: str = "en") -> Dict[str, Any]:
        """
        Make final farming decision based on all agent inputs.
        
        Args:
            crop_type: Type of crop
            location: Farm location
            agent_outputs: Outputs from all agents
            rag_context: Retrieved knowledge context
            language: Response language
        
        Returns:
            Final decision with recommendations
        """
        logger.info(f"Making decision for {crop_type} in {location}")
        
        # Create decision prompt
        decision_prompt = self._create_decision_prompt(
            crop_type, location, agent_outputs, rag_context
        )
        
        # Get coordinated decision from LLM
        decision = self.llm_service.generate(
            decision_prompt,
            system_prompt=self._get_system_prompt(),
            max_tokens=1024
        )
        
        # Parse decisions and recommendations
        recommendations = self._extract_recommendations(decision)
        
        # Calculate overall confidence
        overall_confidence = self._calculate_overall_confidence(agent_outputs)
        
        return {
            "agent_name": self.name,
            "role": self.role,
            "crop_type": crop_type,
            "location": location,
            "overall_assessment": decision,
            "structured_recommendations": recommendations,
            "overall_confidence": overall_confidence,
            "metadata": {
                "agents_consulted": list(agent_outputs.keys()),
                "rag_context_used": rag_context is not None,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def _create_decision_prompt(self,
                                crop_type: str,
                                location: str,
                                agent_outputs: Dict[str, Dict[str, Any]],
                                rag_context: Optional[str] = None) -> str:
        """Create comprehensive decision prompt."""
        
        # Build context from agent outputs
        agent_info = self._build_agent_context(agent_outputs)
        
        rag_section = f"\n\nRelevant Knowledge Base Information:\n{rag_context}" if rag_context else ""
        
        prompt = f"""
        You are synthesizing information from multiple agricultural analysis agents to make final farming decisions.
        
        Farm Information:
        - Crop: {crop_type}
        - Location: {location}
        
        Agent Analyses:
        {agent_info}
        {rag_section}
        
        Based on all this information, provide:
        
        1. OVERALL FARM STATUS SUMMARY (2-3 sentences)
        
        2. KEY FINDINGS (3-4 bullet points)
        
        3. IMMEDIATE PRIORITY ACTIONS (ranked by urgency)
           - Action 1: [detail]
           - Action 2: [detail]
           - Action 3: [detail]
        
        4. RISK ASSESSMENT (identify major risks and mitigation)
        
        5. EXPECTED OUTCOMES if recommendations are followed
        
        6. TIMELINE (when to take each action)
        
        Be concise, specific, and farmer-friendly. Prioritize practical, implementable actions.
        """
        
        return prompt
    
    def _build_agent_context(self, agent_outputs: Dict[str, Dict[str, Any]]) -> str:
        """Build context string from all agent outputs."""
        context = []
        
        for agent_name, output in agent_outputs.items():
            if output:
                context.append(f"\n{agent_name}:")
                context.append(f"Analysis: {output.get('analysis', 'N/A')[:300]}")
                context.append(f"Confidence: {output.get('confidence', 0):.2%}")
        
        return "\n".join(context)
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for decision maker."""
        return """You are the chief decision-making advisor for farmers. Your role is to:
        - Synthesize complex agricultural data into actionable insights
        - Balance competing priorities (maximize yield, minimize cost, ensure sustainability)
        - Provide clear, implement able decisions
        - Focus on immediate, practical actions
        - Consider farmer capacity and resources
        
        Be authoritative but flexible. Acknowledge uncertainties while providing confident direction."""
    
    def _extract_recommendations(self, decision_text: str) -> List[Dict[str, str]]:
        """Extract structured recommendations from decision text."""
        recommendations = []
        
        try:
            # Simple extraction - could be enhanced with NLP
            lines = decision_text.split('\n')
            current_rec = None
            
            for line in lines:
                if line.strip().startswith('-'):
                    if current_rec:
                        recommendations.append(current_rec)
                    current_rec = {
                        'action': line.strip().lstrip('-').strip(),
                        'priority': 'medium',
                        'timing': 'asap'
                    }
                elif 'urgent' in line.lower() or 'immediately' in line.lower():
                    if current_rec:
                        current_rec['priority'] = 'high'
                elif 'later' in line.lower() or 'weekly' in line.lower():
                    if current_rec:
                        current_rec['priority'] = 'low'
            
            if current_rec:
                recommendations.append(current_rec)
        
        except Exception as e:
            logger.warning(f"Error extracting recommendations: {e}")
        
        return recommendations[:5]  # Return top 5 recommendations
    
    def _calculate_overall_confidence(self, agent_outputs: Dict[str, Dict[str, Any]]) -> float:
        """Calculate overall confidence from all agent confidences."""
        confidences = []
        
        for output in agent_outputs.values():
            if output and 'confidence' in output:
                confidences.append(output['confidence'])
        
        if not confidences:
            return 0.5
        
        return sum(confidences) / len(confidences)
