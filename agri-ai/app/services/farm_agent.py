"""
Tool-using farm assistant agent.
"""
import re
from datetime import datetime
from typing import Dict

from app.services.llm_service import get_llm_service
from app.services.quiz_service import quiz_service
from app.services.weather_service import weather_service


class FarmAutonomyAgent:
    """Choose and run farm tools before falling back to the LLM."""

    def __init__(self):
        self.llm_service = get_llm_service()

    def respond(self, query: str, language: str = "en") -> Dict:
        plan = self._plan(query)
        tool = plan["tool"]

        if tool == "live_weather":
            return self._run_weather_tool(query, language)

        if tool == "quiz":
            return self._run_quiz_tool(query, language)

        if tool == "learning_help":
            response = self.llm_service.answer_query(
                query=self._learning_prompt(query),
                context=None,
                language=language,
            )
            return self._response(query, response, tool, 0.78)

        response = self.llm_service.answer_query(query=query, context=None, language=language)
        return self._response(query, response, tool, 0.7)

    def _plan(self, query: str) -> Dict:
        text = query.lower()
        if weather_service.is_weather_query(query):
            return {"tool": "live_weather"}
        if any(word in text for word in ("quiz", "mcq", "test me", "question paper", "practice questions")):
            return {"tool": "quiz"}
        if any(word in text for word in ("teach me", "learn", "explain step", "lesson")):
            return {"tool": "learning_help"}
        return {"tool": "llm_answer"}

    def _run_weather_tool(self, query: str, language: str) -> Dict:
        location = weather_service.extract_location(query)
        if not location:
            return self._response(query, "Please include a location, for example: live weather of Dewas.", "live_weather", 0.8)

        try:
            weather_data = weather_service.get_current_weather(location)
            response = weather_service.format_current_weather(location, weather_data)
            return self._response(query, response, "live_weather", 0.95)
        except Exception:
            return self._response(
                query,
                f"I could not fetch live weather for {location} right now. Please try again in a moment, or check the city spelling.",
                "live_weather",
                0.45,
            )

    def _run_quiz_tool(self, query: str, language: str) -> Dict:
        topic = self._extract_quiz_topic(query)
        quiz = quiz_service.generate_quiz(topic=topic, count=3)
        lines = [f"Here is a quick {quiz['topic']} quiz for farmers:"]
        for item in quiz["questions"]:
            lines.append(f"\n{item['id']}. {item['question']}")
            for option_index, option in enumerate(item["options"], start=1):
                lines.append(f"   {option_index}. {option}")
        lines.append("\nReply with answers like: 1-2, 2-1, 3-4.")
        return self._response(query, "\n".join(lines), "quiz", 0.9, {"quiz": quiz})

    def _extract_quiz_topic(self, query: str) -> str:
        match = re.search(r"(?:quiz|mcq|test me|practice questions)(?:\s+on|\s+about|\s+for)?\s+(.+)$", query, re.IGNORECASE)
        return match.group(1).strip(" ?.!") if match else "general"

    def _learning_prompt(self, query: str) -> str:
        return (
            f"{query}\n\nTeach this like a patient agriculture tutor for farmers. "
            "Use simple language, practical examples, and end with 2 short practice questions."
        )

    def _response(self, query: str, response: str, tool: str, confidence: float, metadata: Dict = None) -> Dict:
        return {
            "status": "success",
            "query": query,
            "response": response,
            "tool_used": tool,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat(),
            "confidence": confidence,
        }


farm_agent = FarmAutonomyAgent()
