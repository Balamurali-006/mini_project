# Sample water quality test report data for testing AQUA-AI

## Sample Report 1: PASS both NSF 42 and NSF 53

```json
{
  "report_id": "LAB-2024-001",
  "filter_model": "Premium-500",
  "lab_name": "Certified Water Testing Lab",
  "test_date": "2024-01-15",
  "parameters": {
    "chlorine_reduction_pct": 92.5,
    "lead_ppb": 8.2,
    "lead_reduction_pct": 95.3,
    "arsenic_ppb": 4.8,
    "arsenic_reduction_pct": 92.0,
    "cyst_log_reduction": 4.2,
    "turbidity_ntu": 0.15,
    "voc_reduction_pct": 94.5,
    "service_gallons": 5000
  },
  "status": "PASS-BOTH"
}
```

**Expected Output**:
- ✅ NSF 42: PASS (chlorine 92.5% > 50%)
- ✅ NSF 53: PASS (lead reduction 95.3% > 90%, cyst log 4.2 > 3.0)
- 🟢 Risk: Safe
- 💯 Trust: 95/100

---

## Sample Report 2: FAIL NSF 53 (lead reduction insufficient)

```json
{
  "report_id": "LAB-2024-002",
  "filter_model": "Budget-100",
  "lab_name": "Quick Water Lab",
  "test_date": "2024-01-16",
  "parameters": {
    "chlorine_reduction_pct": 78.0,
    "lead_ppb": 18.5,
    "lead_reduction_pct": 82.3,
    "arsenic_ppb": 8.2,
    "arsenic_reduction_pct": 85.0,
    "cyst_log_reduction": 2.5,
    "turbidity_ntu": 0.8,
    "voc_reduction_pct": 75.0,
    "service_gallons": 2000
  },
  "status": "FAIL-NSF53"
}
```

**Expected Output**:
- ✅ NSF 42: PASS (chlorine 78% > 50%)
- ❌ NSF 53: FAIL
  - Lead reduction 82.3% < required 90% ⚠️
  - Lead outlet 18.5 ppb > MCL 15 ppb ⚠️
  - Cyst log 2.5 < required 3.0 ⚠️
- 🟡 Risk: Moderate
- 📊 Trust: 58/100

---

## Sample Report 3: Fraudulent Report (all parameters suspiciously perfect)

```json
{
  "report_id": "LAB-2024-FRAUD-001",
  "filter_model": "MagicFilter-999",
  "lab_name": "Unknown Lab",
  "test_date": "2024-01-17",
  "parameters": {
    "chlorine_reduction_pct": 90.0,
    "lead_reduction_pct": 90.0,
    "arsenic_reduction_pct": 90.0,
    "taste_odor_reduction_pct": 90.0,
    "cyst_log_reduction": 4.0,
    "turbidity_ntu": 0.5,
    "voc_reduction_pct": 90.0,
    "service_gallons": 50000
  },
  "status": "SUSPICIOUS"
}
```

**Red Flags 🚩**:
1. All parameters at exactly 90% - unrealistic precision
2. 50,000 gallon service life - exceeds most technology limits
3. Perfect performance across all contaminant types - technology mismatch
4. Missing specific concentration values (only percentages)

**Expected Output**:
- 🚨 Fraud Score: 85/100 (HIGH SUSPICION)
- ❌ Duplicate matches: None found
- ⚠️ Anomaly flags:
  - All reduction metrics at exactly 90% threshold
  - Service life exceeds documented capacity by 5x
  - Exceeds physical capability of passive filters
- 💼 Trust: 25/100 (DO NOT TRUST)

---

## Sample Report 4: Real Lab Data (Mixed Results)

```json
{
  "report_id": "CERTIFIEDLAB-2024-Q1-087",
  "filter_model": "Standard-250",
  "lab_name": "Independent Water Certification Lab",
  "test_date": "2024-01-20",
  "certification": "NSF Certified Lab",
  "parameters": {
    "chlorine_reduction_pct": 86.7,
    "lead_ppb": 9.3,
    "lead_reduction_pct": 93.8,
    "arsenic_ppb": 6.2,
    "arsenic_reduction_pct": 88.5,
    "cyst_log_reduction": 3.7,
    "turbidity_ntu": 0.28,
    "microbial_cfu_ml_reduction_pct": 99.2,
    "service_gallons": 4500,
    "test_duration_days": 45,
    "quality_assurance": "Multiple replicas run"
  },
  "status": "MIXED"
}
```

**Analysis**:
- ✅ NSF 42: PASS (chlorine 86.7% > 50%)
- 🟡 NSF 53: MARGINAL PASS
  - Lead reduction 93.8% > 90% ✓
  - Arsenic reduction 88.5% < 90% ✗ (JUST BELOW)
  - Cyst log 3.7 > 3.0 ✓
- 🟡 Risk: Moderate (arsenic close to threshold)
- 📊 Trust: 72/100

---

## How to Use These Samples

### 1. Test the Full Pipeline
```bash
python -m aqua_ai.main test
```

### 2. Test Individual Components
```python
from aqua_ai.utils.nsf_rules import NSFRuleEngine

# Test Report 1 (should pass)
result = NSFRuleEngine.comprehensive_evaluation({
    'chlorine_reduction_pct': 92.5,
    'lead_ppb': 8.2,
    'lead_reduction_pct': 95.3,
    'arsenic_ppb': 4.8,
    'cyst_log_reduction': 4.2,
    'turbidity_ntu': 0.15
})
print(result)  # Should show PASS for both
```

### 3. Test Fraud Detection
```python
from aqua_ai.utils.parser import WaterQualityReportParser

# Create sample with all parameters at 90%
fraud_sample = {
    'chlorine_reduction_pct': 90.0,
    'lead_reduction_pct': 90.0,
    'arsenic_reduction_pct': 90.0,
    'service_gallons': 50000
}

# Anomaly detection would flag this
```

---

## Expected Behavior by Report Type

| Report | NSF 42 | NSF 53 | Fraud Score | Risk | Trust Score | Action |
|--------|--------|--------|-------------|------|-------------|--------|
| Sample 1 (Perfect) | ✅ PASS | ✅ PASS | 5 | Safe | 95 | ✅ Use |
| Sample 2 (Fail Lead) | ✅ PASS | ❌ FAIL | 10 | High | 58 | ⚠️ Replace |
| Sample 3 (Fraud) | ✅ PASS | ✅ PASS | 85 | - | 25 | 🚫 Reject |
| Sample 4 (Marginal) | ✅ PASS | 🟡 MARGINAL | 8 | Moderate | 72 | 📊 Monitor |

---

**Created**: 2024-01-15  
**For Testing**: AQUA-AI Water Filter Quality System
