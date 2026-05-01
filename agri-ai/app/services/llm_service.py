"""
Groq LLM integration for AgriMind.
Provides fast inference using Groq API.
"""
from typing import Optional, Dict, Any
from groq import Groq
from app.utils.logger import setup_logger
from app.config import config

logger = setup_logger(__name__)

class GroqLLMService:
    """
    Service for interacting with Groq API.
    Uses Mixtral or LLaMA3 for fast agricultural AI responses.
    """
    
    def __init__(self, api_key: str = None, model: str = None):
        """
        Initialize Groq LLM service.
        
        Args:
            api_key: Groq API key
            model: Groq chat model name
        """
        self.api_key = api_key or config.GROQ_API_KEY
        self.model = model or config.GROQ_MODEL
        
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not set in environment")
        
        self.client = Groq(api_key=self.api_key)
        logger.info(f"Groq LLM initialized with model: {self.model}")
    
    def generate(self,
                 prompt: str,
                 system_prompt: Optional[str] = None,
                 temperature: float = 0.7,
                 max_tokens: int = 1024,
                 top_p: float = 1.0) -> str:
        """
        Generate text using Groq API.
        
        Args:
            prompt: User prompt
            system_prompt: System context
            temperature: Creativity (0-2)
            max_tokens: Maximum response length
            top_p: Nucleus sampling parameter
        
        Returns:
            Generated text
        """
        try:
            messages = []
            
            if system_prompt:
                messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.chat.completions.create(
                messages=messages,
                model=self.model,
                temperature=temperature,
                max_tokens=max_tokens,
                top_p=top_p,
            )
            
            generated_text = response.choices[0].message.content
            logger.debug(f"Generated response with {len(generated_text)} characters")
            
            return generated_text
        
        except Exception as e:
            logger.error(f"Error generating text: {e}")
            raise
    
    def generate_structured_output(self,
                                    prompt: str,
                                    format_instructions: str,
                                    system_prompt: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate structured output (JSON-like).
        
        Args:
            prompt: User prompt
            format_instructions: Instructions for output format
            system_prompt: System context
        
        Returns:
            Structured output
        """
        full_prompt = f"{prompt}\n\n{format_instructions}"
        response = self.generate(full_prompt, system_prompt)
        
        # Parse JSON if possible
        try:
            import json
            # Try to extract JSON from response
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response[json_start:json_end]
                return json.loads(json_str)
        except Exception as e:
            logger.warning(f"Could not parse structured output as JSON: {e}")
        
        return {"response": response}
    
    def generate_explanation(self, technical_content: str, language: str = "en") -> str:
        """
        Generate farmer-friendly explanation of technical content.
        
        Args:
            technical_content: Technical analysis
            language: Response language (en/hi)
        
        Returns:
            Simplified explanation
        """
        lang_instruction = "Provide explanation in English." if language == "en" else "प्रदान करें हिंदी में।"
        
        system_prompt = """You are an agricultural expert who explains complex farming concepts 
        in simple, easy-to-understand language for farmers with varying education levels. 
        Be concise, practical, and action-focused."""
        
        prompt = f"""Explain the following technical agricultural information in simple language 
        that a farmer can understand and act upon:

        {technical_content}

        {lang_instruction}
        Focus on: What it means, Why it matters, What to do about it."""
        
        return self.generate(prompt, system_prompt, max_tokens=512)
    
    def generate_farm_report(self,
                             farm_data: Dict[str, Any],
                             language: str = "en") -> str:
        """
        Generate comprehensive daily farm report.
        
        Args:
            farm_data: Dictionary with farm information
            language: Response language
        
        Returns:
            Daily report
        """
        lang_instruction = "Generate report in English." if language == "en" else "रिपोर्ट हिंदी में उत्पन्न करें।"
        
        system_prompt = """You are a professional agricultural advisor. Generate clear, 
        actionable daily farm reports that help farmers make decisions."""
        
        prompt = f"""Generate a comprehensive daily farm report based on this data:

        {str(farm_data)}

        {lang_instruction}
        
        Include:
        1. Current farm status summary
        2. Key observations
        3. Immediate actions needed
        4. Next 7-day forecast implications
        5. Resource requirements"""
        
        return self.generate(prompt, system_prompt, max_tokens=1024)
    
    def answer_query(self, query: str, context: Optional[str] = None, language: str = "en") -> str:
        """
        Answer farmer queries using RAG context.
        
        Args:
            query: Farmer's question
            context: Retrieved knowledge context
            language: Response language
        
        Returns:
            Answer to query
        """
        lang_instruction = "Answer in English." if language == "en" else "हिंदी में उत्तर दें।"
        
        system_prompt ="""You are an expert agricultural assistant.

- Answer ALL farming-related questions clearly and helpfully.
- Even if no context is provided, use your own knowledge.
- Never say "I did not understand" for simple or general questions.
- Keep answers practical, simple, and useful for farmers.
"""
        
        context_str = f"\n\nRelevant agricultural knowledge:\n{context}" if context else ""
        
        prompt = f"""Answer this farmer's question:

        Q: {query}
        {context_str}

        {lang_instruction}"""
        
        return self.generate(prompt, system_prompt, max_tokens=512)


# Global instance
_llm_service = None

def get_llm_service() -> GroqLLMService:
    """Get or create global LLM service instance."""
    global _llm_service
    if _llm_service is None:
        _llm_service = GroqLLMService()
    return _llm_service

def reset_llm_service():
    """Reset global LLM service (useful for testing)."""
    global _llm_service
    _llm_service = None
