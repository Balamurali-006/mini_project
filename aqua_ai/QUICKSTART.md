# AQUA-AI Quick Start Guide

## 📋 Installation (5 minutes)

### 1. Clone & Activate Environment
```bash
cd aqua_ai
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables
```bash
# The .env file is already configured with sample API keys
# You can customize it with your own keys
cat .env
```

---

## 🚀 Run Your First Analysis (1 minute)

### Option A: Run Test Analysis
```bash
python -m aqua_ai.main test
```

You'll see the crew execute all 7 agents in sequence:
1. Document Agent → Extracts parameters
2. Compliance Agent → Checks NSF 42/53
3. Fraud Agent → Detects anomalies
4. Prediction Agent → Forecasts risk
5. Trust Score Agent → Calculates score
6. Explanation Agent → Generates summary
7. Memory Agent → Stores results

### Option B: Analyze Your Own Report
```python
from aqua_ai.crew import AquaAiCrew

# Your water test data
your_report = {
    'filter_model': 'Your-Filter-123',
    'chlorine_reduction_pct': 85,
    'lead_ppb': 10,
    'lead_reduction_pct': 92,
    'arsenic_ppb': 6,
    'cyst_log_reduction': 3.5,
    'turbidity_ntu': 0.25
}

crew = AquaAiCrew()
result = crew.crew().kickoff(inputs={
    'report_data': your_report,
    'current_date': '2024-01-15'
})

print(result)
```

---

## 📊 Understanding the Output

AQUA-AI produces a comprehensive analysis:

```
✅ NSF 42 Status: PASS/FAIL
✅ NSF 53 Status: PASS/FAIL
⚠️ Fraud Score: 0-100 (0=trusted, 100=fraud)
📈 Risk Level: Safe / Moderate / High
🏆 Trust Score: 0-100 (higher=more trustworthy)
💬 Explanation: Human-readable summary
```

---

## 🔍 Key Features

### 1. NSF Compliance Checking
Auto-validates against:
- **NSF 42**: Aesthetic effects (chlorine, taste, odor)
- **NSF 53**: Health effects (lead, arsenic, cysts)

### 2. Multi-Agent AI System
Seven specialized agents working together:
- Parse PDFs accurately
- Detect duplicate reports
- Predict filter failure
- Generate explainable insights

### 3. Fraud Detection
Identifies suspicious patterns:
- All parameters at exactly 90%
- Unrealistic service life claims
- Missing quality assurance docs
- Statistical outliers

### 4. Trust Scoring Formula
```
Trust Score = (Compliance × 50%) + (Credibility × 30%) + (Prediction × 20%)
```

---

## 📚 Example Scenarios

### Scenario 1: Perfect Filter (PASS Both Standards)
```python
perfect_filter = {
    'filter_model': 'Premium-500',
    'chlorine_reduction_pct': 92,
    'lead_reduction_pct': 95,
    'arsenic_ppb': 5,
    'cyst_log_reduction': 4.0,
    'turbidity_ntu': 0.15
}
# Result: Trust Score 95/100 ✅
```

### Scenario 2: Failed Lead Reduction (FAIL NSF 53)
```python
failed_filter = {
    'filter_model': 'Budget-100',
    'chlorine_reduction_pct': 78,
    'lead_reduction_pct': 82,  # ❌ < 90% required
    'arsenic_ppb': 8.2,
    'cyst_log_reduction': 2.5,
    'turbidity_ntu': 0.3
}
# Result: Trust Score 58/100 ⚠️
```

### Scenario 3: Suspicious Report (Possible Fraud)
```python
suspicious = {
    'filter_model': 'MagicFilter-999',
    'chlorine_reduction_pct': 90.0,
    'lead_reduction_pct': 90.0,   # 🚩 Suspiciously perfect
    'arsenic_reduction_pct': 90.0,  # 🚩
    'service_gallons': 50000  # 🚩 Exceeds capacity
}
# Result: Fraud Alert, Trust Score 25/100 🚨
```

---

## 🛠️ Customization

### Add New NSF Standards
Edit files in `knowledge/NSF_standards/`:
- `NSF42_Aesthetic_Standards.md`
- `NSF53_Health_Effects_Standards.md`
- `NSF_Best_Practices.md`

### Modify Compliance Rules
Edit `utils/nsf_rules.py`:
```python
NSF_42_CHLORINE_REDUCTION_MIN = 50  # Change threshold
NSF_53_LEAD_REDUCTION_MIN = 90       # Change requirement
```

### Adjust Trust Score Weights
Edit `utils/scoring.py`:
```python
COMPLIANCE_WEIGHT = 0.5      # Weight for compliance
FRAUD_CREDIBILITY_WEIGHT = 0.3  # Weight for fraud score
PREDICTION_WEIGHT = 0.2     # Weight for prediction
```

---

## 📖 Documentation

- **Full README**: See [README.md](README.md)
- **Architecture**: See [AGENTS.md](AGENTS.md)
- **NSF Standards**: `knowledge/NSF_standards/`
- **Sample Reports**: `data/processed/SAMPLE_REPORTS.md`

---

## ⚙️ Configuration

### Environment Variables (.env)
```env
# LLM Configuration
OPENAI_API_KEY=your_groq_key
OPENAI_API_BASE=https://api.groq.com/openai/v1
OPENAI_MODEL_NAME=llama-3.1-8b-instant

# Search API
SERPER_API_KEY=your_serper_key

# Database (optional)
DATABASE_URL=postgresql://user:password@localhost:5432/aqua_ai

# Tracing
CREWAI_TRACING_ENABLED=true
```

---

## 🧪 Testing

### Run Unit Tests
```bash
pytest tests/
```

### Run Sample Analysis
```bash
python -m aqua_ai.main test
```

### Test Individual Components
```python
# Test NSF rules
from aqua_ai.utils.nsf_rules import NSFRuleEngine
result = NSFRuleEngine.evaluate_nsf_53({...})

# Test scoring
from aqua_ai.utils.scoring import TrustScoreCalculator
score = TrustScoreCalculator.calculate_trust_score(85, 90, 75)
```

---

## 🚀 Next Steps

1. **Prepare Your Report**: Get a water quality test report PDF
2. **Extract Data**: Use Document Agent to parse it
3. **Run Analysis**: Execute the full crew
4. **Review Results**: Check NSF compliance and trust score
5. **Take Action**: Follow recommendations for filter use/replacement

---

## 🆘 Troubleshooting

### Issue: "API Key not found"
**Solution**: Check `.env` file has valid API keys

### Issue: "Crew not executing"
**Solution**: Run `python -m aqua_ai.main test` first to verify setup

### Issue: "Module not found"
**Solution**: Reinstall with `pip install -e .`

---

## 📞 Support

- Docs: [docs.crewai.com](https://docs.crewai.com)
- NSF: [nsf.org](https://www.nsf.org)
- Groq: [groq.com](https://groq.com)

---

**Questions? Start with**: `python -m aqua_ai.main test`
