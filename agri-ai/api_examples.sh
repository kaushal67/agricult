#!/bin/bash
# AgriMind API Examples - cURL Commands
# ===========================================

API_BASE="http://localhost:8000"

echo "🌾 AgriMind API Examples"
echo "========================\n"

# 1. Health Check
echo "1️⃣ Health Check"
echo "---"
curl -X GET "${API_BASE}/health" \
  -H "Content-Type: application/json" | jq .
echo "\n"

# 2. Root Info
echo "2️⃣ API Information"
echo "---"
curl -X GET "${API_BASE}/" \
  -H "Content-Type: application/json" | jq .
echo "\n"

# 3. Full Farm Analysis
echo "3️⃣ Complete Farm Analysis (Wheat)"
echo "---"
curl -X POST "${API_BASE}/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "crop_type": "wheat",
    "location": "Punjab, India",
    "nitrogen": 45.0,
    "phosphorus": 35.0,
    "potassium": 50.0,
    "ph_level": 7.2,
    "soil_moisture": 65.0,
    "temperature": 22.5,
    "rainfall": 2.5,
    "humidity": 72.0,
    "wind_speed": 5.0,
    "symptoms": ["slight yellowing"],
    "field_stage": "vegetative",
    "language": "en"
  }' | jq .
echo "\n"

# 4. Soil Analysis
echo "4️⃣ Soil Analysis (Rice)"
echo "---"
curl -X POST "${API_BASE}/soil-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "crop_type": "rice",
    "nitrogen": 40.0,
    "phosphorus": 28.0,
    "potassium": 35.0,
    "ph_level": 6.8,
    "moisture": 70.0,
    "location": "Haryana, India",
    "language": "en"
  }' | jq .
echo "\n"

# 5. Weather Analysis
echo "5️⃣ Weather Analysis (Cotton)"
echo "---"
curl -X POST "${API_BASE}/weather-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Maharashtra, India",
    "crop_type": "cotton",
    "current_temperature": 28.5,
    "rainfall": 5.2,
    "humidity": 65.0,
    "wind_speed": 12.0,
    "language": "en"
  }' | jq .
echo "\n"

# 6. Crop Health Analysis
echo "6️⃣ Crop Health Analysis (Wheat Disease)"
echo "---"
curl -X POST "${API_BASE}/crop-health" \
  -H "Content-Type: application/json" \
  -d '{
    "crop_type": "wheat",
    "symptoms": [
      "Leaf spots with yellow halo",
      "Premature leaf senescence",
      "Stunted growth"
    ],
    "field_stage": "flowering",
    "affected_area_percentage": 25.0,
    "language": "en"
  }' | jq .
echo "\n"

# 7. Chat Query
echo "7️⃣ Chat Q&A with RAG"
echo "---"
curl -X POST "${API_BASE}/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How do I treat rice blast disease?",
    "language": "en"
  }' | jq .
echo "\n"

# 8. Knowledge Search
echo "8️⃣ Search Knowledge Base"
echo "---"
curl -X GET "${API_BASE}/search-knowledge?query=nitrogen+deficiency&crop_type=rice&num_results=5" \
  -H "Content-Type: application/json" | jq .
echo "\n"

# 9. Vector Store Status
echo "9️⃣ Vector Store Statistics"
echo "---"
curl -X GET "${API_BASE}/vector-store-status" \
  -H "Content-Type: application/json" | jq .
echo "\n"

# 10. Hindi Language Support
echo "🔟 Chat in Hindi"
echo "---"
curl -X POST "${API_BASE}/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "गेहूं के पत्तों के धब्बे कैसे ठीक करें?",
    "language": "hi"
  }' | jq .
echo "\n"

echo "✅ API examples completed!"
