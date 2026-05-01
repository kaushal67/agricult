"""
Action Agent for AgriMind.
Generates detailed, implementable action plans.
"""
from typing import Dict, Any, List
from datetime import datetime, timedelta
from app.utils.logger import setup_logger
from app.services.llm_service import get_llm_service

logger = setup_logger(__name__)

class ActionAgent:
    """
    Agent responsible for converting decisions into detailed action plans.
    """
    
    def __init__(self):
        self.name = "ActionAgent"
        self.role = "Action Planning Specialist"
        self.goal = "Generate detailed, cost-effective, implementable action plans"
        self.llm_service = get_llm_service()
    
    def generate_action_plan(self,
                            crop_type: str,
                            recommendations: List[Dict[str, Any]],
                            farm_context: Dict[str, Any],
                            language: str = "en") -> Dict[str, Any]:
        """
        Generate detailed action plan from recommendations.
        
        Args:
            crop_type: Type of crop
            recommendations: List of recommendations
            farm_context: Farm information context
            language: Response language
        
        Returns:
            Detailed action plan
        """
        logger.info(f"Generating action plan for {crop_type}")
        
        # Create action plan prompt
        action_prompt = self._create_action_prompt(
            crop_type, recommendations, farm_context
        )
        
        # Get detailed action plan
        action_plan_text = self.llm_service.generate(
            action_prompt,
            system_prompt=self._get_system_prompt(),
            max_tokens=1024
        )
        
        # Parse and structure actions
        structured_actions = self._structure_actions(action_plan_text)
        
        return {
            "agent_name": self.name,
            "role": self.role,
            "crop_type": crop_type,
            "action_plan_summary": action_plan_text,
            "structured_actions": structured_actions,
            "estimated_timeline_days": self._estimate_timeline_days(structured_actions),
            "estimated_cost": self._estimate_cost(structured_actions),
            "metadata": {
                "actions_count": len(structured_actions),
                "timestamp": datetime.now().isoformat(),
                "farm_context": farm_context
            }
        }
    
    def generate_irrigation_plan(self,
                                crop_type: str,
                                soil_moisture: float,
                                rainfall: float,
                                weather_forecast: str) -> Dict[str, Any]:
        """
        Generate specific irrigation action plan.
        
        Args:
            crop_type: Type of crop
            soil_moisture: Current soil moisture
            rainfall: Expected rainfall
            weather_forecast: Weather forecast text
        
        Returns:
            Irrigation action plan
        """
        logger.info(f"Generating irrigation plan for {crop_type}")
        
        prompt = f"""
        Create a detailed irrigation schedule for {crop_type}:
        
        Current Conditions:
        - Soil Moisture: {soil_moisture}%
        - Expected Rainfall: {rainfall}mm
        - Weather Forecast: {weather_forecast}
        
        Provide:
        1. Irrigation schedule (when, how much, method)
        2. Water source recommendations
        3. Equipment needs
        4. Cost estimation
        5. Signs to monitor
        
        Be specific with quantities and timing.
        """
        
        action_plan_text = self.llm_service.generate(
            prompt,
            system_prompt=self._get_system_prompt()
        )
        
        return {
            "agent_name": self.name,
            "action_type": "irrigation",
            "crop_type": crop_type,
            "action_plan": action_plan_text,
            "timestamp": datetime.now().isoformat()
        }
    
    def generate_fertilizer_application(self,
                                       crop_type: str,
                                       npk_levels: Dict[str, float],
                                       field_stage: str) -> Dict[str, Any]:
        """
        Generate fertilizer application action plan.
        
        Args:
            crop_type: Type of crop
            npk_levels: Current N, P, K levels
            field_stage: Current growth stage
        
        Returns:
            Fertilizer application plan
        """
        logger.info(f"Generating fertilizer plan for {crop_type} at {field_stage}")
        
        prompt = f"""
        Create a detailed fertilizer application plan for {crop_type} at {field_stage} stage:
        
        Current NPK Levels:
        - Nitrogen: {npk_levels.get('nitrogen', 0)} ppm
        - Phosphorus: {npk_levels.get('phosphorus', 0)} ppm
        - Potassium: {npk_levels.get('potassium', 0)} ppm
        
        Provide:
        1. Type and quantity of fertilizer needed
        2. Application method and timing
        3. Specific product recommendations (brands if available)
        4. Cost breakdown
        5. Safety precautions
        6. Expected nutrient uptake timeline
        7. Monitoring indicators
        
        Include both organic and chemical options.
        """
        
        action_plan_text = self.llm_service.generate(
            prompt,
            system_prompt=self._get_system_prompt()
        )
        
        return {
            "agent_name": self.name,
            "action_type": "fertilization",
            "crop_type": crop_type,
            "field_stage": field_stage,
            "action_plan": action_plan_text,
            "timestamp": datetime.now().isoformat()
        }
    
    def _create_action_prompt(self,
                              crop_type: str,
                              recommendations: List[Dict[str, Any]],
                              farm_context: Dict[str, Any]) -> str:
        """Create detailed action plan prompt."""
        
        rec_text = "\n".join([
            f"- {r.get('action', 'Action')} (Priority: {r.get('priority', 'medium')})"
            for r in recommendations[:5]
        ])
        
        return f"""
        Convert these recommendations into a detailed, day-by-day action plan for {crop_type}:
        
        Recommendations:
        {rec_text}
        
        Farm Context:
        - Location: {farm_context.get('location', 'N/A')}
        - Farm Size: {farm_context.get('farm_size', 'Unknown')}
        - Available Resources: {farm_context.get('resources', 'Standard')}
        
        For each action, provide:
        1. Specific action description
        2. Exact day/date to perform (starting tomorrow)
        3. Estimated duration
        4. Required materials/equipment
        5. Estimated cost
        6. Success indicators
        7. Contingency if weather delays
        
        Make it practical and implementable for a farmer.
        """
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for action planning specialist."""
        return """You are an expert agricultural implementation consultant who:
        - Converts strategies into practical, step-by-step actions
        - Provides realistic timelines and cost estimates
        - Considers farmer capacity and local availability
        - Includes safety and environmental considerations
        - Focuses on cost-effectiveness
        
        Provide highly detailed, implementable action plans."""
    
    def _structure_actions(self, action_text: str) -> List[Dict[str, Any]]:
        """Structure action text into actionable items."""
        actions = []
        
        try:
            lines = action_text.split('\n')
            current_action = None
            
            for line in lines:
                if line.strip() and any(desc in line.lower() for desc in ['day', 'week', 'month']):
                    if current_action:
                        actions.append(current_action)
                    
                    current_action = {
                        'description': line.strip(),
                        'timeline': 'asap',
                        'cost_estimate': 'Varies',
                        'success_indicators': []
                    }
            
            if current_action:
                actions.append(current_action)
        
        except Exception as e:
            logger.warning(f"Error structuring actions: {e}")
        
        return actions[:10]  # Return top 10 actions
    
    def _estimate_timeline_days(self, actions: List[Dict[str, Any]]) -> int:
        """Estimate total timeline in days."""
        # Simple estimate based on number of actions
        return len(actions) * 2  # Assume 2 days per action on average
    
    def _estimate_cost(self, actions: List[Dict[str, Any]]) -> str:
        """Estimate total cost of actions."""
        # Placeholder - could be enhanced to parse costs
        return "₹[Cost varies based on local market rates]"
