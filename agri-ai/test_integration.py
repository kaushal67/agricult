"""
Integration tests for AgriMind system.
Run with: pytest test_integration.py -v
"""
import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models.schemas import (
    FullAnalysisRequest, SoilAnalysisRequest,
    WeatherAnalysisRequest, CropHealthRequest, ChatRequest
)
from app.services.orchestrator import AgentOrchestrator
from app.agents.weather_agent import WeatherAgent
from app.agents.soil_agent import SoilAgent
from app.agents.crop_health_agent import CropHealthAgent
from app.agents.knowledge_agent import KnowledgeRetrievalAgent
from app.agents.decision_agent import DecisionAgent
from app.agents.action_agent import ActionAgent
from app.services.llm_service import get_llm_service
from app.rag.vector_store import get_vector_store
from app.config import config

class TestConfiguration:
    """Test configuration loading."""
    
    def test_config_loaded(self):
        """Test that configuration is properly loaded."""
        assert config is not None
        assert config.LOG_LEVEL in ["DEBUG", "INFO", "WARNING", "ERROR"]
    
    def test_groq_api_configured(self):
        """Test Groq API is configured."""
        assert config.GROQ_API_KEY, "GROQ_API_KEY not set"
        assert config.GROQ_MODEL, "GROQ_MODEL not set"
    
    def test_supported_languages(self):
        """Test language configuration."""
        assert "en" in config.SUPPORTED_LANGUAGES

class TestVectorStore:
    """Test FAISS vector store."""
    
    def test_vector_store_initialized(self):
        """Test vector store initialization."""
        vector_store = get_vector_store()
        assert vector_store is not None
    
    def test_vector_store_has_documents(self):
        """Test vector store contains documents."""
        vector_store = get_vector_store()
        stats = vector_store.get_stats()
        assert stats['total_documents'] > 0, "Vector store is empty"
    
    def test_search_functionality(self):
        """Test knowledge search."""
        vector_store = get_vector_store()
        results = vector_store.search("rice nitrogen", k=3)
        assert len(results) > 0, "No search results"
        
        # Verify result format
        for content, distance in results:
            assert isinstance(content, str)
            assert isinstance(distance, float)
            assert 0 <= distance <= 1000

class TestLLMService:
    """Test Groq LLM service."""
    
    def test_llm_initialized(self):
        """Test LLM service initialization."""
        llm = get_llm_service()
        assert llm is not None
    
    def test_text_generation(self):
        """Test text generation."""
        llm = get_llm_service()
        response = llm.generate(
            "What is nitrogen in plants?",
            max_tokens=100
        )
        assert response is not None
        assert len(response) > 0
        assert isinstance(response, str)
    
    def test_explanation_generation(self):
        """Test farmer-friendly explanation."""
        llm = get_llm_service()
        explanation = llm.generate_explanation(
            "NPK levels: N=40, P=28, K=35",
            language="en"
        )
        assert explanation is not None
        assert len(explanation) > 0

class TestWeatherAgent:
    """Test Weather Agent."""
    
    def test_weather_agent_initialization(self):
        """Test weather agent can be created."""
        agent = WeatherAgent()
        assert agent.name == "WeatherAgent"
        assert agent.role is not None
        assert agent.goal is not None
    
    def test_weather_analysis(self):
        """Test weather analysis."""
        agent = WeatherAgent()
        result = agent.analyze(
            location="Punjab, India",
            crop_type="wheat",
            temperature=22.5,
            rainfall=2.5,
            humidity=72.0,
            wind_speed=5.0,
            language="en"
        )
        
        assert result['agent_name'] == "WeatherAgent"
        assert 'analysis' in result
        assert 'confidence' in result
        assert 0 <= result['confidence'] <= 1

class TestSoilAgent:
    """Test Soil Agent."""
    
    def test_soil_agent_initialization(self):
        """Test soil agent can be created."""
        agent = SoilAgent()
        assert agent.name == "SoilAgent"
    
    def test_soil_analysis(self):
        """Test soil analysis."""
        agent = SoilAgent()
        result = agent.analyze(
            crop_type="rice",
            nitrogen=40.0,
            phosphorus=28.0,
            potassium=35.0,
            ph_level=6.8,
            moisture=70.0,
            location="Haryana, India",
            language="en"
        )
        
        assert result['agent_name'] == "SoilAgent"
        assert 'analysis' in result
        assert 'confidence' in result

class TestCropHealthAgent:
    """Test Crop Health Agent."""
    
    def test_crop_health_agent_initialization(self):
        """Test crop health agent can be created."""
        agent = CropHealthAgent()
        assert agent.name == "CropHealthAgent"
    
    def test_crop_health_analysis(self):
        """Test crop health analysis."""
        agent = CropHealthAgent()
        result = agent.analyze(
            crop_type="wheat",
            symptoms=["leaf spots", "yellowing"],
            field_stage="flowering",
            affected_area_percentage=15.0,
            language="en"
        )
        
        assert result['agent_name'] == "CropHealthAgent"
        assert 'analysis' in result

class TestKnowledgeAgent:
    """Test Knowledge Retrieval Agent."""
    
    def test_knowledge_agent_initialization(self):
        """Test knowledge agent can be created."""
        agent = KnowledgeRetrievalAgent()
        assert agent.name == "KnowledgeRetrievalAgent"
    
    def test_knowledge_retrieval(self):
        """Test knowledge retrieval."""
        agent = KnowledgeRetrievalAgent()
        result = agent.retrieve_knowledge(
            query="rice cultivation",
            crop_type="rice",
            num_results=3
        )
        
        assert result['agent_name'] == "KnowledgeRetrievalAgent"
        assert 'knowledge_chunks' in result
        assert len(result['knowledge_chunks']) > 0

class TestDecisionAgent:
    """Test Decision Agent."""
    
    def test_decision_agent_initialization(self):
        """Test decision agent can be created."""
        agent = DecisionAgent()
        assert agent.name == "DecisionAgent"
    
    def test_decision_making(self):
        """Test decision synthesis."""
        agent = DecisionAgent()
        
        # Create mock agent outputs
        agent_outputs = {
            "weather": {
                "analysis": "Favorable weather for wheat",
                "confidence": 0.85
            },
            "soil": {
                "analysis": "Adequate NPK levels",
                "confidence": 0.80
            }
        }
        
        result = agent.make_decision(
            crop_type="wheat",
            location="Punjab",
            agent_outputs=agent_outputs,
            language="en"
        )
        
        assert result['agent_name'] == "DecisionAgent"
        assert 'overall_assessment' in result

class TestActionAgent:
    """Test Action Agent."""
    
    def test_action_agent_initialization(self):
        """Test action agent can be created."""
        agent = ActionAgent()
        assert agent.name == "ActionAgent"
    
    def test_action_plan_generation(self):
        """Test action plan generation."""
        agent = ActionAgent()
        
        recommendations = [
            {"action": "Apply nitrogen", "priority": "high"},
            {"action": "Increase irrigation", "priority": "medium"}
        ]
        
        result = agent.generate_action_plan(
            crop_type="wheat",
            recommendations=recommendations,
            farm_context={"location": "Punjab"}
        )
        
        assert result['agent_name'] == "ActionAgent"
        assert 'action_plan_summary' in result

class TestOrchestrator:
    """Test Agent Orchestrator."""
    
    def test_orchestrator_initialization(self):
        """Test orchestrator can be created."""
        orchestrator = AgentOrchestrator()
        assert orchestrator is not None
        assert orchestrator.weather_agent is not None
        assert orchestrator.soil_agent is not None
    
    def test_full_analysis_workflow(self):
        """Test complete analysis workflow."""
        orchestrator = AgentOrchestrator()
        
        request = FullAnalysisRequest(
            crop_type="wheat",
            location="Punjab",
            nitrogen=45.0,
            phosphorus=35.0,
            potassium=50.0,
            ph_level=7.2,
            soil_moisture=65.0,
            temperature=22.5,
            rainfall=2.5,
            humidity=72.0,
            wind_speed=5.0,
            language="en"
        )
        
        response = orchestrator.run_full_analysis(request)
        
        assert response.status == "success"
        assert response.crop_type == "wheat"
        assert len(response.recommendations) > 0
        assert response.overall_assessment is not None

class TestEndToEnd:
    """End-to-end integration tests."""
    
    def test_complete_farming_workflow(self):
        """Test complete farming decision workflow."""
        # Initialize orchestrator
        orchestrator = AgentOrchestrator()
        
        # Create request with realistic farm data
        request = FullAnalysisRequest(
            crop_type="rice",
            location="Tamil Nadu, India",
            nitrogen=50.0,
            phosphorus=40.0,
            potassium=50.0,
            ph_level=6.8,
            soil_moisture=75.0,
            temperature=28.5,
            rainfall=5.0,
            humidity=80.0,
            wind_speed=8.0,
            symptoms=["brown spots on leaves"],
            field_stage="reproductive",
            affected_area=15.0,
            language="en"
        )
        
        # Run analysis
        response = orchestrator.run_full_analysis(request)
        
        # Verify response
        assert response.status == "success"
        assert response.crop_type == "rice"
        assert response.location == "Tamil Nadu, India"
        assert response.weather_analysis is not None
        assert response.soil_analysis is not None
        assert len(response.recommendations) > 0
        assert response.language == "en"
        
        # Print results
        print("\n✅ Full Analysis Completed")
        print(f"Assessment: {response.overall_assessment[:100]}...")
        print(f"Recommendations: {len(response.recommendations)}")

if __name__ == "__main__":
    print("🌾 AgriMind Integration Tests\n")
    
    # Run quick validation tests
    print("1️⃣  Testing Configuration...")
    test_config = TestConfiguration()
    test_config.test_config_loaded()
    test_config.test_groq_api_configured()
    print("✓ Configuration OK\n")
    
    print("2️⃣  Testing Vector Store...")
    test_vs = TestVectorStore()
    test_vs.test_vector_store_initialized()
    test_vs.test_vector_store_has_documents()
    print("✓ Vector Store OK\n")
    
    print("3️⃣  Testing LLM Service...")
    test_llm = TestLLMService()
    test_llm.test_llm_initialized()
    print("✓ LLM Service OK\n")
    
    print("4️⃣  Testing Agents...")
    test_agents = TestEndToEnd()
    test_agents.test_complete_farming_workflow()
    
    print("\n✅ All tests passed! AgriMind is ready to use.")
