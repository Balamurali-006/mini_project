# AQUA-AI 💧
### Agentic NSF-Based Water Filter Quality Intelligence System

A multi-agent AI system that reads water filter test reports (PDFs), evaluates compliance with NSF 42 & NSF 53 standards, detects fraud, predicts future failure, and generates a trust score with explainable insights.

---

## Features

- **🔍 PDF Ingestion** — Upload lab test reports; Docling parses and extracts structured data
- **✅ NSF Compliance** — Rule-based evaluation against NSF 42 (chlorine, taste, odor) and NSF 53 (lead, arsenic, cysts)
- **🚨 Fraud Detection** — Cosine similarity for duplicate detection + Isolation Forest for anomalies
- **⚠️ Risk Prediction** — XGBoost/Random Forest model classifies risk as Safe / Moderate / High
- **🏆 Trust Scoring** — Weighted formula combining compliance, fraud, and prediction signals
- **📊 Explainable Output** — Human-readable insights generated per report
- **📈 Knowledge Base** — NSF standards integrated for automatic compliance checking
- **💾 Memory System** — Persistent database storage of all test reports and analyses

---

## System Architecture

```
Frontend (React / Streamlit)
        ↓
Backend API (FastAPI)
        ↓
Agentic Layer (CrewAI - 7 Agents)
        ↓
┌─────────────────────────────────────┐
│  1. Document Agent     (Docling)    │  Extract & parse PDF
│  2. Compliance Agent   (NSF Rules)  │  Check NSF 42/53 standards
│  3. Fraud Agent        (Anomaly)    │  Detect duplicates/outliers
│  4. Prediction Agent   (ML Model)   │  Forecast filter life
│  5. Trust Score Agent  (Weighting)  │  Aggregate signals
│  6. Explanation Agent  (HR Text)    │  Generate insights
│  7. Memory Agent       (DB)         │  Store & retrieve
└─────────────────────────────────────┘
        ↓
┌─────────────────────────────────────┐
│  NSF Standards Knowledge Base        │
│  ├─ NSF 42: Aesthetic standards     │
│  ├─ NSF 53: Health effects          │
│  └─ Best Practices & Red Flags      │
└─────────────────────────────────────┘
        ↓
Database (PostgreSQL / MongoDB)
```

---

## Project Structure

```
aqua_ai/
├── .env                              # Environment variables
├── .gitignore
├── pyproject.toml                    # Dependencies
├── README.md                         # This file
├── AGENTS.md                         # CrewAI reference
│
├── src/aqua_ai/
│   ├── __init__.py
│   ├── main.py                       # Entry point & CLI
│   ├── crew.py                       # Agent orchestration
│   │
│   ├── config/
│   │   ├── agents.yaml               # 7 agent definitions
│   │   └── tasks.yaml                # Sequential task pipeline
│   │
│   └── tools/
│       ├── __init__.py
│       └── custom_tool.py            # Custom CrewAI tools
│
├── knowledge/
│   └── NSF_standards/
│       ├── NSF42_Aesthetic_Standards.md       # Chlorine, taste, odor
│       ├── NSF53_Health_Effects_Standards.md  # Lead, arsenic, cysts
│       └── NSF_Best_Practices.md               # Fraud red flags
│
├── utils/
│   ├── __init__.py
│   ├── nsf_rules.py                  # Compliance rule engine
│   ├── scoring.py                    # Trust score calculator
│   └── parser.py                     # PDF/document parser
│
├── models/                           # ML models storage
│   └── prediction_model.pkl          # Trained XGBoost model
│
├── data/
│   ├── raw/                          # Original test reports (PDFs)
│   ├── processed/                    # Extracted JSON data
│   └── synthetic_reports/            # Test datasets
│
├── backend/                          # FastAPI backend (future)
│   ├── main.py
│   ├── routes/
│   └── services/
│
├── frontend/                         # Streamlit dashboard (future)
│   └── dashboard/
│       └── app.py
│
└── tests/                            # Unit/integration tests
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Agent Framework** | [CrewAI](https://crewai.com) |
| **LLM Provider** | Groq (llama-3.1-8b-instant) via OpenAI API |
| **Document AI** | Docling |
| **ML Models** | Scikit-learn, XGBoost |
| **Backend API** | FastAPI (future phase) |
| **Frontend** | Streamlit (future phase) |
| **Database** | PostgreSQL or MongoDB |
| **Utilities** | pandas, numpy, Python 3.10+ |

---

## Installation & Setup

### 1. Clone & Setup Environment

```bash
# Navigate to project
cd aqua_ai

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
# OR
pip install crewai[tools]==1.13.0 docling fastapi streamlit pandas scikit-learn xgboost
```

### 2. Configure Environment

```bash
# Copy .env template
cp .env.example .env

# Edit .env with your API keys
# OPENAI_API_KEY=your_groq_key
# SERPER_API_KEY=your_serper_key
# DATABASE_URL=your_database_url
```

### 3. Prepare NSF Knowledge Base

The NSF standards documentation is pre-loaded in `knowledge/NSF_standards/`. The crew automatically references this when evaluating reports.

---

## Quick Start

### Run Sample Analysis

```bash
# From project root
python -m aqua_ai.main test

# Or use CLI
aqua_ai test
```

### Analyze Your Report

```python
from aqua_ai.crew import AquaAiCrew
from aqua_ai.utils.parser import WaterQualityReportParser

# Parse your water test data
test_data = {
    'filter_model': 'Premium-500',
    'chlorine_reduction_pct': 78.5,
    'lead_ppb': 8.2,
    'lead_reduction_pct': 92.3,
    'arsenic_ppb': 5.1,
    'cyst_log_reduction': 3.8,
    'turbidity_ntu': 0.2
}

# Run crew
result = AquaAiCrew().crew().kickoff(inputs={
    'report_data': test_data,
    'current_date': '2024-01-15'
})

print(result)
```

---

## Agent Pipeline (Sequential Execution)

```
1️⃣  Document Agent
    Input:   PDF file path
    Output:  Extracted parameters JSON

2️⃣  Compliance Agent
    Input:   Extracted parameters
    Output:  NSF 42/53 PASS/FAIL status

3️⃣  Fraud Agent
    Input:   Extracted parameters
    Output:  Fraud score & anomaly flags

4️⃣  Prediction Agent
    Input:   Current parameters & history
    Output:  Risk classification (Safe/Moderate/High)

5️⃣  Trust Score Agent
    Input:   Compliance, fraud, prediction signals
    Output:  Trust score 0-100

6️⃣  Explanation Agent
    Input:   All previous outputs
    Output:  Human-readable summary

7️⃣  Memory Agent
    Input:   Complete analysis
    Output:  Stored in database with ID
```

---

## NSF Standards Reference

### NSF 42 - Aesthetic Effects
- **Chlorine Reduction**: ≥ 50%
- **Turbidity**: < 0.5 NTU
- **Particulate**: ≥ 85% reduction
- **Scope**: Taste, odor, appearance

### NSF 53 - Health Effects
- **Lead**: ≤ 15 µg/L (≥ 90% reduction)
- **Arsenic**: ≤ 10 µg/L (≥ 90% reduction)
- **Cysts**: Log reduction ≥ 3.0 (99.9% removal)
- **VOCs**: ≥ 90% reduction
- **Turbidity**: ≤ 0.5 NTU
- **Scope**: Reproductive, developmental, neurological protection

### Fraud Detection Red Flags

```python
# Suspiciously perfect reductions
❌ All parameters at exactly 90%

# Exceeding physical limits
❌ 99.9% reduction for every contaminant type

# Inconsistent performance
❌ Lead: 95% vs Chlorine: 30% (technology mismatch)

# Missing documentation
❌ Unsigned reports, missing service life data
```

---

## Sample Output

```json
{
  "report_id": "LAB-2024-001",
  "filter_model": "Premium-500",
  "analysis_date": "2024-01-15",
  
  "compliance": {
    "nsf_42_status": "PASS",
    "nsf_53_status": "FAIL",
    "failed_parameters": ["lead_reduction"],
    "details": "Lead reduction 84% < required 90%"
  },
  
  "fraud_assessment": {
    "fraud_score": 0.12,
    "duplicate_matches": [],
    "anomaly_flags": []
  },
  
  "risk_prediction": {
    "risk_classification": "Moderate",
    "failure_probability": 35,
    "degradation_timeline": "8 months"
  },
  
  "trust_score": {
    "overall_score": 72,
    "trust_level": "High",
    "breakdown": {
      "compliance": 50,
      "credibility": 85,
      "prediction": 70
    },
    "recommendation": "Monitor - Test again in 3 months"
  },
  
  "explanation": "This filter passes NSF 42 aesthetic standards but fails NSF 53 lead reduction requirements. The lead reduction measured at 84%, below the critical 90% threshold. Recommend either replacement or enhanced pre-treatment.",
  
  "memory_id": "report_2024_abc123"
}
```

---

## Development Roadmap

### ✅ Phase 1 — MVP (Current)
- [x] Document Agent (JSON parsing)
- [x] Compliance Agent (NSF 42 & 53 rules)
- [x] Explanation Agent (human output)
- [x] NSF Knowledge Base
- [x] Rule engine & scoring

### 🔄 Phase 2 — Intelligence
- [ ] Fraud Detection Agent (cosine similarity)
- [ ] Prediction Agent (XGBoost model)
- [ ] Trust Score Agent (weighted aggregation)
- [ ] Memory Agent (PostgreSQL backend)
- [ ] Duplicate detection system

### 🚀 Phase 3 — Extensions
- [ ] FastAPI backend
- [ ] React/Streamlit dashboard
- [ ] IoT sensor integration (live pH, TDS)
- [ ] Blockchain audit log
- [ ] Historical trend analysis

---

## Usage Examples

### Example 1: Check NSF 53 Compliance

```python
from aqua_ai.utils.nsf_rules import NSFRuleEngine

parameters = {
    'lead_ppb': 12,
    'arsenic_ppb': 8,
    'cyst_log_reduction': 3.5,
    'turbidity_ntu': 0.3,
    'lead_reduction_pct': 93,
    'arsenic_reduction_pct': 91
}

result = NSFRuleEngine.evaluate_nsf_53(parameters)
print(f"NSF 53 Status: {result['status']}")
# Output: NSF 53 Status: PASS
```

### Example 2: Generate Trust Score

```python
from aqua_ai.utils.scoring import TrustScoreCalculator

report = TrustScoreCalculator.generate_full_report(
    nsf_42_pass=True,
    nsf_53_pass=False,
    fraud_score=15,
    risk_level='Moderate',
    degradation_rate=3.5
)

print(f"Trust Score: {report['trust_score']}")
print(f"Recommendation: {report['recommendation']}")
# Output: 
# Trust Score: 72.5
# Recommendation: Monitor - Increased testing frequency recommended
```

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit changes: `git commit -m "Add feature"`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

---

## Support & Documentation

- [CrewAI Docs](https://docs.crewai.com)
- [NSF International](https://www.nsf.org)
- [EPA Drinking Water Standards](https://www.epa.gov/dwstandardsregulations)
- [Groq API Docs](https://console.groq.com)

---

## License

MIT License — see LICENSE for details

---

## Acknowledgements

- [Docling](https://github.com/DS4SD/docling) — PDF intelligence
- [CrewAI](https://crewai.com) — Multi-agent orchestration
- [NSF International](https://www.nsf.org) — Water filter certification standards
- [Groq](https://groq.com) — Fast LLM inference

---

**Built with ❤️ for clean, safe drinking water**
