# 🚀 AgriMind - Quick Start Guide

Get the complete AI agriculture system up and running in 5 minutes!

## What is AgriMind?

AgriMind is a **production-ready AI agriculture system** combining:
- 🤖 **6 Autonomous AI Agents** (Weather, Soil, Crop Health, Knowledge, Decision, Action)
- 🧠 **Advanced RAG System** (FAISS vector database with 8 agricultural documents)
- 🌐 **Modern Web Interface** (React frontend)
- ⚡ **Fast API Backend** (FastAPI with async/await)
- 🔌 **Groq LLM Integration** (Sub-second AI inference)

## ✅ Prerequisites

- Python 3.9+
- Node.js 14+
- GROQ API key (free at https://console.groq.com)

## 🎯 5-Minute Setup

### Step 1: Get GROQ API Key (1 minute)

1. Visit https://console.groq.com
2. Sign up (free)
3. Generate API key
4. Copy the key

### Step 2: Start Backend (2 minutes)

```bash
cd agri-ai

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your API key
echo GROQ_API_KEY=your_groq_api_key > .env

# Run backend
python -m uvicorn app.main:app --reload
```

✅ Backend running at `http://localhost:8000`

### Step 3: Start Frontend (2 minutes)

Open a **new terminal**:

```bash
cd agrimind-frontend

# Install dependencies
npm install

# Start frontend
npm start
```

✅ Frontend running at `http://localhost:3000`

### Step 4: Use AgriMind (immediately)

1. Open http://localhost:3000
2. Click "**Start Analysis**"
3. Fill out farm details:
   - Crop Type: Wheat
   - Temperature: 25°C
   - Rainfall: 50mm
   - Humidity: 60%
   - Wind Speed: 10 km/h
   - Soil N/P/K: 50/30/200
   - Soil pH: 7
4. Click "**Analyze Farm**"
5. Get AI recommendations instantly! 🎉

## 📊 Features

### 🌾 Farm Analysis
- Weather suitability analysis
- Soil health assessment (NPK, pH)
- Crop disease detection
- Fertilizer recommendations
- Irrigation planning
- Action plans with timelines

### 💬 AI Q&A
- Ask agricultural questions
- Get expert answers from AI
- Learn about crop management
- Understand soil science

### 📈 6-Agent Architecture
| Agent | Purpose |
|-------|---------|
| 🌤️ Weather | Meteorological analysis & recommendations |
| 🌱 Soil | NPK analysis, pH levels & fertilizer planning |
| 🐛 Crop Health | Disease diagnosis & treatment plans |
| 🧠 Knowledge | FAISS RAG with 8,000+ documents |
| 🎯 Decision | Synthesizes all agents for final decisions |
| ✅ Action | Generates implementation plans |

## 📁 Project Structure

```
agricult/
├── agri-ai/                  # Backend (FastAPI)
│   ├── app/agents/           # 6 AI Agents
│   ├── app/services/         # LLM, Vector Store, Orchestrator
│   ├── app/routes/           # API Endpoints
│   └── requirements.txt       # Python packages
│
├── agrimind-frontend/        # Frontend (React)
│   ├── src/components/       # React components
│   ├── src/pages/            # Page components
│   ├── src/services/         # API client
│   └── package.json          # Node packages
│
├── FULL_STACK_GUIDE.md       # Complete setup guide
├── FRONTEND_SETUP_GUIDE.md   # Frontend details
└── QUICK_START.md            # This file
```

## 🔌 API Endpoints

```
Analysis Endpoints:
POST /analyze                 # Full farm analysis
POST /soil-analysis          # Soil-specific analysis
POST /weather-analysis       # Weather analysis
POST /crop-health            # Disease detection
POST /chat                   # AI Q&A

System Endpoints:
GET /health                  # System health
GET /stats                   # Statistics
GET /search-knowledge        # Knowledge search

📖 Full API Docs: http://localhost:8000/docs
```

## 🐳 Docker Deployment

Run everything with Docker:

```bash
docker-compose up
```

Access:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| `FULL_STACK_GUIDE.md` | Complete setup & deployment guide |
| `FRONTEND_SETUP_GUIDE.md` | React frontend detailed setup |
| `agri-ai/README.md` | Backend documentation |
| `agrimind-frontend/README.md` | Frontend documentation |
| `http://localhost:8000/docs` | Interactive API documentation |

## 🆘 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Must be 3.9+

# Check GROQ_API_KEY
more .env

# Check port 8000 not in use
netstat -an | grep 8000
```

### Frontend can't reach backend
```bash
# Verify backend running
curl http://localhost:8000/health

# Check .env has correct URL
cat agrimind-frontend/.env

# Restart frontend
npm start
```

### Port already in use
```bash
# Terminal 1: Backend on different port
python -m uvicorn app.main:app --reload --port 8001

# Terminal 2: Frontend on different port
PORT=3001 npm start
```

## 🚀 Next Steps

1. **Customize**: Modify colors, fonts, branding
2. **Add Users**: Implement authentication
3. **Deploy**: Use Vercel, Netlify, AWS, or Docker
4. **Monitor**: Set up error tracking and analytics
5. **Scale**: Add database, caching, load balancing

## 📊 Tech Stack

**Backend:**
- FastAPI 0.104 (async Python web framework)
- CrewAI 0.1.7 (multi-agent framework)
- LangChain 0.1.0 (LLM integration)
- Groq API (fast LLM inference)
- FAISS 1.7.4 (vector database)
- Pydantic 2.5.0 (data validation)

**Frontend:**
- React 18.2.0 (UI framework)
- React Router 6.20 (routing)
- Axios 1.6.0 (HTTP client)
- CSS Grid/Flexbox (responsive design)

**DevOps:**
- Docker & Docker Compose
- Python virtual environments
- npm/Node.js package management

## 💡 Key Features

✅ **Production Ready**
- Complete working code
- Comprehensive documentation
- Integration tests
- Error handling & logging

✅ **Scalable Architecture**
- Modular agent design
- Service layer pattern
- Async/await for concurrency
- Vector database for RAG

✅ **User Friendly**
- Intuitive React interface
- Real-time analysis results
- Responsive design (mobile-friendly)
- Clear error messages

✅ **Easy Deployment**
- Docker containerization
- Environment configuration
- Multiple deployment options
- Cloud-ready

## 📞 Support

- 📖 Read documentation in `/` directory
- 🔍 Check API docs at `http://localhost:8000/docs`
- 🐛 Review browser console for frontend errors
- 📋 Check backend logs in `agri-ai/logs/`

## 🎓 Learn More

- **FastAPI**: https://fastapi.tiangolo.com
- **React**: https://react.dev
- **CrewAI**: https://crewai.io
- **Vector Databases**: https://www.pinecone.io
- **Groq API**: https://groq.com

## 📝 License

MIT License - Free to use and modify

## 🎉 You're All Set!

Your complete AI agriculture system is ready. Start analyzing farms and getting AI-powered recommendations today!

**Happy Farming! 🌾**
