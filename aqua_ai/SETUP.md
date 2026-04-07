# AQUA-AI Setup Guide

Complete setup instructions for the AQUA-AI water filter quality intelligence system.

## Prerequisites

- **Python**: 3.9 or higher
- **pip**: Package installer for Python
- **Git**: For cloning the repository (optional)
- **FFmpeg**: For document processing (optional, for PDF parsing)

## Installation Steps

### 1. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd aqua_ai

# Or if downloading as ZIP
# Extract the ZIP file and navigate to aqua_ai folder
cd aqua_ai
```

### 2. Create Virtual Environment

```bash
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Windows (Command Prompt)
python -m venv .venv
.venv\Scripts\activate.bat

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

You should see `(.venv)` prefix in your terminal after activation.

### 3. Install Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip setuptools wheel

# Install all required packages
pip install -r requirements.txt
```

**Dependencies include:**
- `crewai` - Multi-agent orchestration framework
- `fastapi` - Backend API framework
- `uvicorn` - ASGI server
- `groq` - LLM provider
- `scikit-learn` - ML utilities
- `pydantic` - Data validation

### 4. Configure Environment Variables

Create or update the `.env` file in the project root:

```bash
# .env file content
# LLM Configuration
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-8b-instant

# Optional: Search API (for extended features)
SERPER_API_KEY=your_serper_api_key_here

# Database Configuration (optional)
DATABASE_URL=postgresql://user:password@localhost:5432/aqua_ai
# or for MongoDB:
# MONGODB_URL=mongodb://localhost:27017/aqua_ai

# Port Configuration
PORT=8000
```

**Get API Keys:**
1. **Groq API**: Go to https://console.groq.com/ and create an account
2. **Serper API**: Go to https://serper.dev/ (optional, for enhanced search)

### 5. Verify Installation

```bash
# Test Python imports
python -c "import crewai; import fastapi; print('✅ All imports successful!')"

# Run quick verification
python verify_integration.py
```

Expected output:
```
✅ NSF Compliance Engine: WORKING
✅ Fraud Detection: WORKING
✅ Trust Score Calculator: WORKING
✅ API Endpoints: Configured
🎉 ALL SYSTEMS OPERATIONAL!
```

---

## Running the Application

### Option 1: Start Backend Server (Recommended)

#### Windows:
```bash
# Using batch script (one-click)
run_backend.bat

# Or manually
python -m uvicorn backend.main:app --port 8000 --reload
```

#### macOS/Linux:
```bash
# Using shell script (one-click)
bash run_backend.sh

# Or manually
python -m uvicorn backend.main:app --port 8000 --reload
```

Server will start at: **http://localhost:8000**

### Option 2: Access the Web UI

Once the backend is running:

1. Open your browser
2. Navigate to: `http://localhost:8000`
3. You'll see the beautiful AQUA-AI interface

### Option 3: Use Sample Data

1. Click the **"📊 Load Sample"** button
2. Click **"✅ Analyze"** button
3. View results with NSF compliance status, fraud detection, and trust score

---

## Project Structure

```
aqua_ai/
├── backend/
│   └── main.py                  # FastAPI application with 3 endpoints
├── frontend/
│   ├── index.html              # Beautiful responsive web UI
│   └── app.js                  # Frontend JavaScript logic
├── src/
│   └── aqua_ai/
│       ├── __init__.py
│       ├── main.py             # CLI entry point
│       ├── crew.py             # 7-agent orchestration
│       └── config/
│           ├── agents.yaml     # Agent definitions
│           └── tasks.yaml      # Task pipeline
├── utils/
│   ├── nsf_rules.py           # NSF compliance engine
│   ├── scoring.py             # Trust score calculator
│   └── parser.py              # Document parser
├── knowledge/
│   └── NSF_standards/
│       ├── NSF42_Aesthetic_Standards.md
│       ├── NSF53_Health_Effects_Standards.md
│       └── NSF_Best_Practices.md
├── data/
│   └── processed/
│       └── SAMPLE_REPORTS.md
├── .env                        # Environment variables
├── requirements.txt            # Python dependencies
├── pyproject.toml              # Project configuration
├── README.md                   # Project overview
├── AGENTS.md                   # Agent documentation
├── QUICKSTART.md               # Quick start guide
├── UI_SETUP.md                 # UI setup instructions
└── SETUP.md                    # This file
```

---

## API Endpoints

Once backend is running, access these endpoints:

### 1. Health Check
```bash
curl http://localhost:8000/api/health
```
Response: `{"status": "healthy"}`

### 2. Load Sample Report
```bash
curl http://localhost:8000/api/sample-report
```
Returns sample water quality data for testing

### 3. Analyze Water Quality
```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "chlorine_reduction_pct": 85,
    "lead_concentration_ppb": 8,
    "lead_reduction_pct": 95,
    "arsenic_concentration_ppb": 5,
    "arsenic_reduction_pct": 92,
    "cyst_log_reduction": 3.2,
    "turbidity_ntu": 0.3,
    "taste_odor_reduction_pct": 90
  }'
```

---

## Running Tests

### Quick Component Tests
```bash
python -m pytest tests/ -v
```

### Full Integration Test
```bash
python test_integration.py
```

### Verify All Systems
```bash
python verify_integration.py
```

---

## Troubleshooting

### Issue: ModuleNotFoundError: No module named 'aqua_ai'

**Solution:**
```bash
# Ensure you're in the project root directory
cd aqua_ai

# Reinstall in development mode
pip install -e .

# Or add to PYTHONPATH
set PYTHONPATH=%cd%\src
```

### Issue: GROQ_API_KEY not found

**Solution:**
1. Create `.env` file in project root (see Configuration section)
2. Add your Groq API key: `GROQ_API_KEY=your_key_here`
3. Restart the backend server

### Issue: Port 8000 already in use

**Solution:**
```bash
# Use a different port
python -m uvicorn backend.main:app --port 8001 --reload

# Then access at http://localhost:8001
```

### Issue: Frontend not connecting to backend

**Solution:**
1. Verify backend is running: `curl http://localhost:8000/api/health`
2. Check browser console for CORS errors (F12 → Console)
3. Ensure CORS middleware is enabled in `backend/main.py`

### Issue: Python/pip commands not found

**Solution:**
```bash
# Windows: Use Python directly
python.exe -m pip install -r requirements.txt
python.exe -m uvicorn backend.main:app --port 8000

# Or add Python to PATH:
# Control Panel → System → Advanced System Settings → Environment Variables
# Add Python installation directory to PATH
```

### Issue: Import errors after adding new modules

**Solution:**
```bash
# Restart the kernel/environment
pip install --force-reinstall -r requirements.txt

# Clear Python cache
find . -type d -name __pycache__ -exec rm -rf {} +  # macOS/Linux
for /d /r . %d in (__pycache__) do @if exist "%d" rd /s /q "%d"  # Windows
```

---

## Development Tips

### 1. Enable Auto-Reload
```bash
# Backend will auto-reload on code changes
python -m uvicorn backend.main:app --port 8000 --reload
```

### 2. View API Documentation
Once backend is running:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 3. Debug Mode
```bash
# Run with verbose output
python -m uvicorn backend.main:app --port 8000 --log-level debug
```

### 4. Run Specific Analysis
```python
# Create a test script (test_analysis.py)
from utils.nsf_rules import NSFRuleEngine
from utils.scoring import TrustScoreCalculator

params = {
    'chlorine_reduction_pct': 85,
    'lead_reduction_pct': 95,
    'arsenic_reduction_pct': 92,
    'cyst_log_reduction': 3.2
}

compliance = NSFRuleEngine.comprehensive_evaluation(params)
print(f"NSF 42: {compliance['nsf_42']['status']}")
print(f"NSF 53: {compliance['nsf_53']['status']}")
```

---

## Next Steps

1. **Complete Setup**: Follow Installation Steps (sections 1-5)
2. **Start Backend**: Use Option 1 from "Running the Application"
3. **Open Web UI**: Navigate to `http://localhost:8000`
4. **Load Sample**: Click "📊 Load Sample" button
5. **Analyze**: Click "✅ Analyze" to see results
6. **Custom Data**: Enter your own water quality parameters

---

## Additional Resources

- **README.md** - Project overview and features
- **QUICKSTART.md** - Quick start guide
- **AGENTS.md** - Detailed agent documentation
- **UI_SETUP.md** - Frontend setup and customization
- **NSF Standards** - Check `knowledge/NSF_standards/` for compliance details

---

## Support

For issues or questions:
1. Check the **Troubleshooting** section above
2. Review relevant markdown files (README.md, AGENTS.md, etc.)
3. Check `.env` configuration is correct
4. Verify all dependencies are installed: `pip list`
5. Check backend logs for error messages

---

## Quick Start Command Summary

**Windows PowerShell:**
```powershell
# Setup (one-time)
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Configure .env with your GROQ_API_KEY

# Run
python -m uvicorn backend.main:app --port 8000 --reload
# Then open http://localhost:8000
```

**macOS/Linux:**
```bash
# Setup (one-time)
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure .env with your GROQ_API_KEY

# Run
python -m uvicorn backend.main:app --port 8000 --reload
# Then open http://localhost:8000
```

---

**Last Updated:** April 7, 2026  
**Version:** 1.0  
**Python Requirement:** 3.9+
