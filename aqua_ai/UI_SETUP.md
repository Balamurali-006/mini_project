# Quick Start Commands for AQUA-AI UI

## 🚀 Run Backend (API Server)

```powershell
cd c:\Users\balam\Desktop\mini_project\aqua_ai

# Start the FastAPI backend
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

The backend will start on **http://localhost:8000**

## 🌐 Access Frontend UI

Once the backend is running, open in your browser:
```
http://localhost:8000
```

Or directly access:
```
http://localhost:8000/static/index.html
```

## 🧪 Test Full Stack (Backend + Frontend)

Run the integration test:
```powershell
cd c:\Users\balam\Desktop\mini_project\aqua_ai
python test_integration.py
```

This will:
1. ✅ Check frontend files exist
2. ✅ Start the backend automatically
3. ✅ Test API endpoints
4. ✅ Test PASS scenario
5. ✅ Test FAIL scenario
6. ✅ Test fraud detection
7. ✅ Display results

## 📋 Available Endpoints

### Health Check
```bash
GET http://localhost:8000/api/health
```

### Get Sample Report
```bash
GET http://localhost:8000/api/sample-report
```

### Analyze Water Quality
```bash
POST http://localhost:8000/api/analyze
Content-Type: application/json

{
  "filter_model": "Premium-500",
  "chlorine_reduction_pct": 92.5,
  "lead_ppb": 8.2,
  "lead_reduction_pct": 95.3,
  "arsenic_ppb": 4.8,
  "arsenic_reduction_pct": 92.0,
  "cyst_log_reduction": 4.2,
  "turbidity_ntu": 0.15
}
```

## 🧩 Project Structure

```
aqua_ai/
├── backend/
│   ├── __init__.py
│   └── main.py              ← FastAPI app
│
├── frontend/
│   ├── index.html           ← UI (Beautiful design)
│   └── app.js               ← JavaScript logic
│
├── utils/
│   ├── nsf_rules.py         ← NSF compliance engine
│   ├── scoring.py           ← Trust score calculator
│   └── parser.py            ← Data parser
│
├── test_quick.py            ← Quick unit tests
└── test_integration.py      ← Full stack test
```

## 🎯 Features

✅ **Beautiful Web UI** - Modern, responsive design  
✅ **Real-time Analysis** - Instant results  
✅ **NSF Compliance** - Checks NSF 42 & 53 standards  
✅ **Fraud Detection** - Identifies suspicious patterns  
✅ **Trust Scoring** - 0-100 trust score with recommendation  
✅ **Sample Data** - Load test data with one click  
✅ **Mobile Friendly** - Works on phones & tablets  

## 📊 UI Features

- 📋 Input form for all water quality parameters
- 📊 Real-time result display with color coding
- 🎨 Beautiful gradient design (purple/blue theme)
- 📱 Fully responsive (works on mobile/tablet)
- 🚀 Loading animation during analysis
- ✅ Sample data loader for quick testing
- 🔄 Reset button to clear form

## 🐛 Troubleshooting

**"Cannot connect to API"**
- Make sure backend is running: `python -m uvicorn backend.main:app --port 8000`
- Check http://localhost:8000/api/health

**"CORS Error"**
- Backend automatically handles CORS for localhost

**"Port 8000 already in use"**
- Change port: `--port 8001`
- Then access: `http://localhost:8001`

## 📚 Testing

Quick tests:
```powershell
python test_quick.py
```

Full integration test (recommended):
```powershell
python test_integration.py
```

This will show you exactly what's working and what needs attention!
