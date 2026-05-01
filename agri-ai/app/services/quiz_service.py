"""
Agriculture quiz generation and checking.
"""
import random
from typing import Dict, List


QUESTION_BANK = {
    "soil": [
        {
            "question": "Which soil pH range is generally best for many cereal crops?",
            "options": ["3.0-4.0", "6.0-7.5", "9.0-10.0", "Above 11.0"],
            "answer_index": 1,
            "explanation": "Many crops grow well around slightly acidic to neutral pH, roughly 6.0-7.5.",
        },
        {
            "question": "Which nutrient mainly supports leafy vegetative growth?",
            "options": ["Nitrogen", "Potassium", "Calcium", "Sulfur"],
            "answer_index": 0,
            "explanation": "Nitrogen is important for chlorophyll and leaf growth.",
        },
    ],
    "weather": [
        {
            "question": "Why should farmers avoid pesticide spraying during strong winds?",
            "options": ["It improves drift", "It causes spray drift", "It cools the soil", "It increases seed rate"],
            "answer_index": 1,
            "explanation": "Wind can carry spray away from the target crop, wasting chemical and harming nearby areas.",
        },
        {
            "question": "High humidity often increases the risk of which crop problem?",
            "options": ["Fungal diseases", "Soil salinity only", "Seed dormancy only", "Low germination always"],
            "answer_index": 0,
            "explanation": "Many fungal diseases spread faster when leaves remain moist in humid conditions.",
        },
    ],
    "irrigation": [
        {
            "question": "Which irrigation method usually saves the most water?",
            "options": ["Flood irrigation", "Drip irrigation", "Uncontrolled canal flow", "Overhead leakage"],
            "answer_index": 1,
            "explanation": "Drip irrigation applies water near plant roots and reduces evaporation losses.",
        },
        {
            "question": "What is a good first check before irrigating a field?",
            "options": ["Soil moisture", "Leaf color only", "Market price only", "Seed packet size"],
            "answer_index": 0,
            "explanation": "Checking soil moisture helps avoid both water stress and over-irrigation.",
        },
    ],
    "crop health": [
        {
            "question": "Yellowing leaves can be a sign of which issue?",
            "options": ["Nutrient deficiency", "Perfect nutrition always", "No possible disease", "Too much sunlight only"],
            "answer_index": 0,
            "explanation": "Yellowing can happen due to nitrogen deficiency, water stress, disease, or other nutrient issues.",
        },
        {
            "question": "What should a farmer do first when disease symptoms appear?",
            "options": ["Ignore them", "Identify the symptom and affected area", "Harvest immediately always", "Stop all irrigation forever"],
            "answer_index": 1,
            "explanation": "Correct identification helps choose the right treatment and prevents unnecessary spraying.",
        },
    ],
    "general": [
        {
            "question": "Why is crop rotation useful?",
            "options": ["It can reduce pests and improve soil health", "It removes all need for water", "It makes all crops mature in one day", "It prevents sunlight"],
            "answer_index": 0,
            "explanation": "Rotation breaks pest cycles and can improve nutrient balance.",
        },
        {
            "question": "What does mulching help with?",
            "options": ["Conserving soil moisture", "Increasing erosion", "Removing all nutrients", "Stopping roots"],
            "answer_index": 0,
            "explanation": "Mulch reduces evaporation, moderates soil temperature, and can suppress weeds.",
        },
    ],
}


class QuizService:
    """Create and grade farmer learning quizzes."""

    def normalize_topic(self, topic: str) -> str:
        text = (topic or "general").lower().strip()
        for key in QUESTION_BANK:
            if key in text:
                return key
        return "general"

    def generate_quiz(self, topic: str = "general", count: int = 5) -> Dict:
        normalized = self.normalize_topic(topic)
        pool: List[Dict] = QUESTION_BANK[normalized] + QUESTION_BANK["general"]
        count = max(1, min(count, 10))
        selected = random.sample(pool, min(count, len(pool)))

        questions = []
        for index, item in enumerate(selected, start=1):
            questions.append(
                {
                    "id": index,
                    "question": item["question"],
                    "options": item["options"],
                    "answer_index": item["answer_index"],
                    "explanation": item["explanation"],
                }
            )

        return {"topic": normalized, "questions": questions}

    def check_answers(self, questions: List[Dict], answers: Dict[int, int]) -> Dict:
        results = []
        score = 0

        for item in questions:
            question_id = int(item["id"])
            correct = int(item["answer_index"])
            selected = answers.get(question_id)
            is_correct = selected == correct
            if is_correct:
                score += 1

            results.append(
                {
                    "id": question_id,
                    "correct": is_correct,
                    "selected_answer": selected,
                    "correct_answer": correct,
                    "explanation": item.get("explanation", ""),
                }
            )

        total = len(questions)
        return {
            "score": score,
            "total": total,
            "percentage": round((score / total) * 100, 1) if total else 0,
            "results": results,
        }


quiz_service = QuizService()
