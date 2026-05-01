# AgriMind Setup Guide

Complete step-by-step setup instructions for AgriMind system.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Development Setup](#local-development-setup)
3. [Docker Setup](#docker-setup)
4. [First Run Guide](#first-run-guide)
5. [Configuration](#configuration)
6. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### System Requirements
- **OS**: Windows, macOS, or Linux
- **Python**: 3.9 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Disk**: 2GB free space
- **Internet**: Required for Groq API and model downloads

### Required Accounts
1. **Groq API Key** (Free)
   - Sign up: https://console.groq.com
   - Create API key in your dashboard
   - Keep it confidential

### Software to Install

#### Windows
```bash
# Install Python 3.11
# From: https://www.python.org/downloads/

# Verify installation
python --version  # Should show Python 3.11+
```

#### macOS
```bash
brew install python@3.11
python3 --version
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3.11 python3.11-venv python3-pip
python3.11 --version
```

---

## Local Development Setup

### Step 1: Clone Repository

```bash
cd c:\Users\heman\OneDrive\Desktop\agricult
# or navigate to your desired location
```

The project should already be in: `agri-ai` directory

### Step 2: Create Virtual Environment

#### Windows
```bash
cd agri-ai
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux
```bash
cd agri-ai
python3 -m venv venv
source venv/bin/activate
```

**Verify activation**: You should see `(venv)` prefix in terminal

### Step 3: Install Dependencies

```bash
pip install --upgrade pip setuptools wheel

# Install required packages
pip install -r requirements.txt

# Verify key packages
pip list | grep -E "fastapi|groq|faiss|sentence-transformers|crewai"
```

**Expected packages**:
- fastapi==0.104.1
- groq==0.4.1
- faiss-cpu==1.7.4
- sentence-transformers==2.2.2
- crewai==0.1.7

### Step 4: Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env with your API keys
# Windows
notepad .env

# macOS/Linux
nano .env
vim .env
```

**Required Settings in .env**:
```bash
GROQ_API_KEY=your_actual_groq_key_here
DEBUG=False
LOG_LEVEL=INFO
```

### Step 5: Create Data Directory

```bash
mkdir -p data
```

### Step 6: Initialize FAISS Vector Store

This step embeds 8 agricultural documents and loads them into FAISS.

```bash
# Initialize
python scripts/init_faiss.py

# Expected output:
# Loading embedding model: sentence-transformers/all-MiniLM-L6-v2
# Creating new FAISS index...
# Adding 8 documents to FAISS index
# ✓ Vector store initialization complete!
# Total documents: 8
```

**First time only**: This downloads the embedding model (~100MB), may take 2-3 minutes.

### Step 7: Start FastAPI Server

```bash
# Method 1: Direct uvicorn
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Method 2: Using main.py
python app/main.py
```

**Expected Output**:
```
INFO: Uvicorn running on http://0.0.0.0:8000
INFO: Application startup complete
```

### Step 8: Verify Installation

Open browser and navigate to:
- **API Home**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Step 9: Test API

In a new terminal (keep server running):

```bash
# Test health check
curl http://localhost:8000/health

# Should return:
# {"status":"healthy","timestamp":"...","version":"1.0.0",...}
```

---

## Docker Setup

### Option 1: Using Docker Compose

```bash
# Create docker-compose.yml
```yaml
version: '3.8'

services:
  agrimind:
    build: .
    ports:
      - "8000:8000"
    environment:
      - GROQ_API_KEY=${GROQ_API_KEY}
      - DEBUG=False
      - LOG_LEVEL=INFO
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    command: python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

```bash
# Create .env for Docker
echo "GROQ_API_KEY=your_key_here" > .env

# Build and run
docker-compose up -d

# Check logs
docker-compose logs -f agrimind

# Stop
docker-compose down
```

### Option 2: Direct Docker

```bash
# Build image
docker build -t agrimind:latest .

# Run container
docker run -d \
  -p 8000:8000 \
  -e GROQ_API_KEY=your_key \
  -v $(pwd)/data:/app/data \
  --name agrimind \
  agrimind:latest

# Check status
docker logs agrimind

# Stop
docker stop agrimind
```

---

## First Run Guide

### Scenario 1: Quick Test (5 minutes)

```bash
# 1. Terminal 1: Start server
python -m uvicorn app.main:app --reload

# 2. Terminal 2: Run test
python -c "
from app.models.schemas import FullAnalysisRequest
from app.services.orchestrator import AgentOrchestrator

request = FullAnalysisRequest(
    crop_type='rice',
    location='Tamil Nadu',
    nitrogen=50, phosphorus=32, potassium=45,
    ph_level=6.8, soil_moisture=68,
    temperature=28, rainfall=0,
    humidity=75, wind_speed=8
)

orchestrator = AgentOrchestrator()
response = orchestrator.run_full_analysis(request)
print(f'✓ Analysis complete for {response.crop_type}')
print(f'Recommendations: {len(response.recommendations)}')
"
```

### Scenario 2: API Testing (Postman)

1. Import Postman collection: `AgriMind_Postman_Collection.json`
2. Set `base_url` variable to `http://localhost:8000`
3. Run requests from "System" folder first
4. Progress to "Analysis" folder

### Scenario 3: Command-line Testing

```bash
# Health check
curl http://localhost:8000/health

# Chat query
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"query":"How to treat rice blast?","language":"en"}'

# Full analysis
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d @- << 'EOF'
{
  "crop_type": "wheat",
  "location": "Punjab",
  "nitrogen": 45, "phosphorus": 35, "potassium": 50,
  "ph_level": 7.2, "soil_moisture": 65,
  "temperature": 22.5, "rainfall": 2.5,
  "humidity": 72, "wind_speed": 5
}
EOF
```

---

## Configuration

### .env File Options

```bash
# ====== LLM Configuration ======
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.1-8b-instant  # or llama2-70b-4096

# ====== Embeddings ======
HUGGINGFACE_MODEL=sentence-transformers/all-MiniLM-L6-v2
# Alternatives:
# - sentence-transformers/all-mpnet-base-v2 (larger, more accurate)
# - sentence-transformers/paraphrase-MiniLM-L6-v2 (compatible)

# ====== Server ======
DEBUG=False  # True for development
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
API_HOST=0.0.0.0
API_PORT=8000

# ====== Files & Paths ======
FAISS_INDEX_PATH=./data/faiss_index
DOCUMENTS_PATH=./data/documents

# ====== Agent Configuration ======
AGENT_MEMORY_SIZE=10
AGENT_TIMEOUT=300  # seconds

# ====== Multilingual ======
SUPPORTED_LANGUAGES=en,hi  # comma-separated
```

### Database Configuration

If adding new knowledge documents:

1. Edit `data/sample_documents.py`:

```python
AGRICULTURE_DOCUMENTS = [
    {
        "title": "Your Document Title",
        "category": "crop_guide",
        "source": "your_source",
        "content": "Your agricultural knowledge content..."
    }
]
```

2. Reinitialize FAISS:
```bash
python scripts/init_faiss.py
```

---

## Troubleshooting

### Issue 1: "ModuleNotFoundError: No module named 'groq'"

```bash
# Solution: Install dependencies again
pip install -r requirements.txt --force-reinstall

# Or specific package
pip install groq==0.4.1
```

### Issue 2: "GROQ_API_KEY' env variable not set"

```bash
# Verify .env file exists
cat .env

# Check if variable is set
echo $GROQ_API_KEY  # Linux/Mac
echo %GROQ_API_KEY%  # Windows

# Make sure to reload Python after setting env
```

### Issue 3: "FAISS index is empty"

```bash
# Solution: Initialize FAISS
python scripts/init_faiss.py

# Verify
python -c "from app.rag.vector_store import get_vector_store; vs = get_vector_store(); print(vs.get_stats())"
```

### Issue 4: "Port 8000 already in use"

```bash
# Find process using port
# Windows
netstat -ano | findstr :8000

# Kill process
taskkill /PID <PID> /F

# Or use different port
python -m uvicorn app.main:app --port 8001
```

### Issue 5: "Connection timeout on Groq API"

```bash
# Check internet connection
ping 8.8.8.8

# Verify API key
curl -H "Authorization: Bearer $GROQ_API_KEY" https://api.groq.com/health

# Check Groq status
# https://console.groq.com/status
```

### Issue 6: "Out of memory (OOM) with FAISS"

```bash
# For large indices, use approximate search
# Edit app/rag/vector_store.py:
# Use IndexIVFFlat instead of IndexFlatL2

# Or reduce document size
# Chunks = 500 words instead of 1000
```

### Issue 7: "Slow responses (>5 seconds)"

**Optimization steps**:

1. Check Groq API status
2. Reduce `max_tokens` in LLM calls
3. Use faster model: `llama3-70b-8192`
4. Implement caching:

```python
from functools import lru_cache

@lru_cache(maxsize=1000)
def cached_analysis(crop, location):
    # Your analysis code
```

5. Use Redis for distributed caching

### Issue 8: "Python version mismatch"

```bash
# Check current Python
python --version

# Use specific version
python3.11 -m venv venv
# or
python3 -m venv venv  # if default is 3.9+
```

---

## Production Deployment

### Pre-deployment Checklist

- [ ] Set `DEBUG=False` in `.env`
- [ ] Set strong `LOG_LEVEL=WARNING`
- [ ] Verify `GROQ_API_KEY` is secure
- [ ] Test all endpoints thoroughly
- [ ] Set up monitoring/logging
- [ ] Configure HTTPS/SSL
- [ ] Set up backup for FAISS index
- [ ] Configure rate limiting
- [ ] Test fail-over procedures

### Deployment Options

1. **AWS Lambda**
```bash
pip install mangum
# Create handler.py with Mangum adapter
```

2. **Heroku**
```bash
# Create Procfile
echo "web: gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app" > Procfile

git push heroku main
```

3. **Google Cloud Run**
```bash
gcloud run deploy agrimind --source .
```

4. **Self-hosted (DigitalOcean, Linode)**
```bash
# Use systemd service or supervisor
systemctl start agrimind
```

---

## Performance Benchmarks

**Expected Performance** (running locally):
- Health check: ~50ms
- Chat query: ~2-3 seconds (including LLM inference)
- Full analysis: ~10-15 seconds
- Knowledge search: ~200-500ms

**Optimization with Groq API**:
- Inference latency: ~0.5 seconds (vs 2-3s with local LLM)
- Throughput: ~10-15 requests/second per instance

---

## Monitoring & Logging

View logs:
```bash
# Live logs
tail -f agrimind.log

# Windows
Get-Content agrimind.log -Tail 20 -Wait

# Filter by level
grep "ERROR" agrimind.log
```

Set up log aggregation:
```bash
# Elasticsearch + Kibana for production
```

---

## Next Steps

1. ✅ Local setup complete
2. ✅ API endpoints tested
3. ✅ FAISS vector store initialized

### Then:
- [ ] Customize agents for your region
- [ ] Add local agricultural knowledge
- [ ] Integrate with farmer mobile app
- [ ] Set up monitoring dashboard
- [ ] Deploy to production

---

## Support

- **Documentation**: See [README.md](README.md)
- **Issues**: Report in GitHub Issues
- **API Docs**: http://localhost:8000/docs

---

**Happy Farming! 🌾**
