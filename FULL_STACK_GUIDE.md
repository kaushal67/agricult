# AgriMind Full Stack Guide

Complete setup and deployment guide for the AgriMind AI-powered agriculture system (backend + frontend).

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    Web Browser / Client                      │
└──────────────────────────┬──────────────────────────────────┘
                           │
                    HTTP/REST API
                           │
        ┌──────────────────┴──────────────────┐
        │                                     │
┌───────▼──────────┐            ┌────────────▼────────┐
│  React Frontend  │            │   FastAPI Backend   │
│   (Port 3000)    │◄──────────►│   (Port 8000)       │
└──────────────────┘            └────────┬────────────┘
       │                                  │
       │         ┌───────────────────────┤
       │         │                       │
       │   ┌─────▼─────┐        ┌────────▼────────┐
       │   │ Components│        │  6 AI Agents    │
       │   ├─ Analysis │        ├─ Weather Agent  │
       │   ├─ ChatBox  │        ├─ Soil Agent     │
       │   └─ Results  │        ├─ Crop Health    │
       │               │        ├─ Knowledge RAG  │
       │               │        ├─ Decision Agent │
       │               │        └─ Action Agent   │
       │               │                 │
       │               │        ┌────────▼────────┐
       │               │        │  Services       │
       │               │        ├─ LLM Service    │
       │               │        ├─ Vector Store   │
       │               │        └─ Orchestrator   │
       │               │                 │
       │               │        ┌────────▼────────┐
       │               │        │ External APIs   │
       │               │        ├─ Groq LLM       │
       │               │        ├─ FAISS Index    │
       │               │        └─ Knowledge Base │
```

## Quick Start (5 minutes)

### Prerequisites
- Python 3.9+
- Node.js 14+
- npm or yarn
- GROQ API key (from https://console.groq.com)

### Backend + Frontend in 5 Minutes

#### 1. Backend Setup

```bash
cd agri-ai

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
echo "GROQ_API_KEY=your_groq_api_key_here" > .env

# Run backend
python -m uvicorn app.main:app --reload
```

Backend starts at: `http://localhost:8000`

#### 2. Frontend Setup (in new terminal)

```bash
cd agrimind-frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend opens at: `http://localhost:3000`

#### 3. Test the System

- Open http://localhost:3000
- Fill out farm analysis form
- Click "Analyze Farm"
- View results

## Detailed Setup

### Backend Setup

**Location:** `c:\Users\heman\OneDrive\Desktop\agricult\agri-ai\`

#### 1. Environment Configuration

```bash
# Create .env file
GROQ_API_KEY=your_api_key_here
LOG_LEVEL=INFO
```

Get GROQ API key:
1. Visit https://console.groq.com
2. Create account
3. Generate API key
4. Add to `.env` file

#### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Key packages:**
- FastAPI 0.104.1
- CrewAI 0.1.7
- LangChain 0.1.0
- Groq 0.4.2
- FAISS 1.7.4
- Pydantic 2.5.0

#### 3. Run Backend

```bash
# Development (with auto-reload)
python -m uvicorn app.main:app --reload

# Production
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

#### 4. Verify Backend

```bash
# Check health
curl http://localhost:8000/health

# View API docs
open http://localhost:8000/docs
```

### Frontend Setup

**Location:** `c:\Users\heman\OneDrive\Desktop\agricult\agrimind-frontend\`

#### 1. Install Dependencies

```bash
npm install
```

#### 2. Configure API URL

Edit `.env`:
```
REACT_APP_API_URL=http://localhost:8000
```

#### 3. Run Frontend

```bash
npm start
```

#### 4. Access Application

Open `http://localhost:3000`

## Full Stack with Docker

### Running Everything with Docker Compose

```bash
cd /path/to/agricult

# Set environment variables
export GROQ_API_KEY=your_api_key_here

# Start all services
docker-compose up -d

# Check services
docker-compose ps

# View logs
docker-compose logs -f
```

**Services started:**
- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- Nginx: http://localhost

### Stop Services

```bash
docker-compose down
```

### Rebuild Services

```bash
docker-compose down
docker-compose up --build
```

## Project Structure

```
agricult/
├── agri-ai/                          # Backend (FastAPI)
│   ├── app/
│   │   ├── agents/                   # 6 AI Agents
│   │   │   ├── weather_agent.py
│   │   │   ├── soil_agent.py
│   │   │   ├── crop_health_agent.py
│   │   │   ├── knowledge_agent.py
│   │   │   ├── decision_agent.py
│   │   │   └── action_agent.py
│   │   ├── services/                 # Business Logic
│   │   │   ├── llm_service.py
│   │   │   ├── orchestrator.py
│   │   │   └── vector_store.py
│   │   ├── routes/                   # API Endpoints
│   │   │   ├── analysis.py
│   │   │   └── system.py
│   │   ├── rag/                      # Vector Database
│   │   │   ├── vector_store.py
│   │   │   └── sample_documents.py
│   │   ├── main.py                   # FastAPI App
│   │   ├── config.py                 # Configuration
│   │   ├── logger.py                 # Logging
│   │   └── schemas.py                # Pydantic Models
│   ├── data/                         # Data Directory
│   │   └── faiss_index/              # FAISS Vector Index
│   ├── logs/                         # Application Logs
│   ├── tests/                        # Integration Tests
│   ├── requirements.txt              # Python Dependencies
│   ├── Dockerfile                    # Docker Config
│   └── .env                          # Environment Variables
│
├── agrimind-frontend/                # Frontend (React)
│   ├── src/
│   │   ├── components/               # React Components
│   │   │   ├── Header.jsx
│   │   │   ├── AnalysisForm.jsx
│   │   │   ├── ChatBox.jsx
│   │   │   └── ResultsDisplay.jsx
│   │   ├── pages/                    # Page Components
│   │   │   ├── HomePage.jsx
│   │   │   ├── AnalysisPage.jsx
│   │   │   └── ChatPage.jsx
│   │   ├── services/                 # API Services
│   │   │   └── api.js
│   │   ├── styles/                   # Stylesheets
│   │   │   ├── Header.css
│   │   │   ├── components.css
│   │   │   ├── pages.css
│   │   │   └── index.css
│   │   ├── App.jsx                   # Main Component
│   │   ├── App.css                   # Global Styles
│   │   └── index.js                  # Entry Point
│   ├── public/
│   │   └── index.html                # HTML Template
│   ├── package.json                  # Dependencies
│   ├── Dockerfile                    # Docker Config
│   ├── .env                          # Environment Config
│   └── README.md                     # Frontend Docs
│
├── docker-compose.yml                # Full Stack Docker
├── FRONTEND_SETUP_GUIDE.md           # Frontend Setup
├── FULL_STACK_GUIDE.md              # This File
└── README.md                         # Project Overview
```

## API Endpoints

### Analysis Endpoints

```
POST /analyze
├─ Input: Farm data (weather, soil, crop, symptoms)
└─ Output: Comprehensive analysis with recommendations

POST /soil-analysis
├─ Input: Soil parameters (NPK, pH)
└─ Output: Soil analysis and fertilizer recommendations

POST /weather-analysis
├─ Input: Weather conditions (temp, rainfall, humidity, wind)
└─ Output: Weather suitability and recommendations

POST /crop-health
├─ Input: Crop symptoms list
└─ Output: Disease diagnosis and treatment

POST /chat
├─ Input: User query
└─ Output: AI-generated answer
```

### System Endpoints

```
GET /health
├─ Output: System health status

GET /stats
├─ Output: System statistics

GET /search-knowledge
├─ Input: Query, crop type, number of results
└─ Output: Relevant knowledge documents
```

### Full API Documentation

Visit `http://localhost:8000/docs` (Swagger UI)

## Development Workflow

### Adding New Features

1. **Backend Feature:**
   ```bash
   cd agri-ai
   # Edit app/agents or services
   python -m pytest tests/
   ```

2. **Frontend Feature:**
   ```bash
   cd agrimind-frontend
   # Edit src/components or pages
   npm start
   ```

3. **Test Integration:**
   - Use http://localhost:3000 to test end-to-end

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Push to repository
git push origin feature/new-feature

# Create Pull Request
```

## Deployment

### Production Deployment Checklist

**Backend:**
- [ ] Set `GROQ_API_KEY` securely
- [ ] Set `LOG_LEVEL=WARNING`
- [ ] Use production database
- [ ] Configure CORS for frontend domain
- [ ] Enable HTTPS
- [ ] Set up monitoring
- [ ] Configure backup strategy

**Frontend:**
- [ ] Build production bundle: `npm run build`
- [ ] Set `REACT_APP_API_URL` to production backend
- [ ] Enable gzip compression
- [ ] Configure CDN for static assets
- [ ] Set up analytics
- [ ] Enable error tracking (Sentry)

### Cloud Deployment Options

#### AWS
```bash
# Backend: EC2 + RDS
# Frontend: S3 + CloudFront
# Database: RDS PostgreSQL
```

#### Google Cloud
```bash
# Backend: Cloud Run
# Frontend: Cloud Storage + CDN
# Database: Cloud SQL
```

#### Azure
```bash
# Backend: App Service
# Frontend: Static Web Apps
# Database: Database for PostgreSQL
```

## Monitoring & Logging

### Backend Logs

```bash
# View logs
tail -f agri-ai/logs/app.log

# Filter errors
grep ERROR agri-ai/logs/app.log
```

### Performance Monitoring

```bash
# Backend performance
# Visit http://localhost:8000/docs
# Monitor request times

# Frontend performance
# DevTools → Lighthouse
# Run performance audit
```

### Health Checks

```bash
# Backend health
curl http://localhost:8000/health

# Frontend health
# Check browser console for errors
```

## Troubleshooting

### Common Issues

**Issue:** Backend won't start
```bash
# Solution:
# 1. Check Python version: python --version (3.9+)
# 2. Verify virtual environment activated
# 3. Check GROQ_API_KEY set
# 4. Check port 8000 not in use
```

**Issue:** Frontend can't reach backend
```bash
# Solution:
# 1. Verify backend running on port 8000
# 2. Check .env file has correct API URL
# 3. Check CORS enabled in backend
# 4. Check firewall settings
```

**Issue:** Slow performance
```bash
# Solution:
# 1. Check backend logs for errors
# 2. Monitor CPU/memory usage
# 3. Check database query performance
# 4. Consider caching results
```

## Performance Optimization

### Backend
- Use connection pooling
- Implement caching (Redis)
- Optimize database queries
- Use async/await properly

### Frontend
- Code splitting by route
- Lazy load components
- Optimize images
- Enable compression

## Security Best Practices

1. **API Security**
   - Use HTTPS/TLS
   - Implement rate limiting
   - Validate input
   - Use CORS properly

2. **Secret Management**
   - Never commit `.env` files
   - Use environment variables
   - Rotate API keys regularly
   - Use secrets manager (AWS Secrets, etc.)

3. **Data Protection**
   - Encrypt sensitive data
   - Use HTTPS for all communication
   - Implement access control
   - Regular security audits

## Support & Resources

### Documentation
- Backend: See `agri-ai/README.md`
- Frontend: See `agrimind-frontend/README.md`
- Full Setup: See `FRONTEND_SETUP_GUIDE.md`

### API Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### External Resources
- FastAPI: https://fastapi.tiangolo.com
- React: https://react.dev
- CrewAI: https://crewai.io
- Groq: https://groq.com

## Next Steps

1. **Customize UI**: Update colors, fonts, branding
2. **Add Authentication**: Implement user login/signup
3. **Enhance Analytics**: Track user behavior and insights
4. **Mobile App**: Build React Native version
5. **CI/CD Pipeline**: Set up automated testing and deployment
6. **Monitoring**: Implement Application Performance Monitoring

## License

MIT License - See LICENSE file for details

## Contact

For support or questions, contact the AgriMind team.
