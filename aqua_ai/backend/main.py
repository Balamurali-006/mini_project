"""
AQUA-AI FastAPI Backend
Water Filter Quality Intelligence System REST API
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import json

from utils.nsf_rules import NSFRuleEngine
from utils.scoring import TrustScoreCalculator
from utils.parser import WaterQualityReportParser

app = FastAPI(
    title="AQUA-AI API",
    description="Water Filter Quality Intelligence System",
    version="0.1.0"
)

# Add CORS middleware to allow frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class WaterQualityReport(BaseModel):
    """Water quality test report data model"""
    filter_model: str
    chlorine_reduction_pct: Optional[float] = None
    lead_ppb: Optional[float] = None
    lead_reduction_pct: Optional[float] = None
    arsenic_ppb: Optional[float] = None
    arsenic_reduction_pct: Optional[float] = None
    cyst_log_reduction: Optional[float] = None
    turbidity_ntu: Optional[float] = None
    taste_odor_reduction_pct: Optional[float] = None


class AnalysisResponse(BaseModel):
    """Complete analysis response"""
    filter_model: str
    nsf_42_status: str
    nsf_53_status: str
    failed_parameters: list
    fraud_score: float
    risk_level: str
    trust_score: float
    trust_level: str
    recommendation: str
    explanation: str


@app.get("/")
async def root():
    """Serve the main UI"""
    try:
        return FileResponse("frontend/index.html", media_type="text/html")
    except FileNotFoundError:
        return {
            "message": "AQUA-AI API is running",
            "service": "Water Filter Quality Intelligence System",
            "endpoints": {
                "health": "/api/health",
                "sample": "/api/sample-report",
                "analyze": "/api/analyze"
            }
        }


# Try to mount static files directory if it exists
try:
    app.mount("/static", StaticFiles(directory="frontend"), name="static")
except Exception as e:
    print(f"Note: Could not mount static files - {e}")


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "AQUA-AI Water Filter Quality System",
        "version": "0.1.0"
    }


@app.post("/api/analyze")
async def analyze_report(report: WaterQualityReport) -> AnalysisResponse:
    """
    Analyze a water quality test report
    
    Evaluates against NSF 42 & 53 standards, detects fraud, calculates trust score
    """
    try:
        # Prepare parameters
        params = {}
        
        if report.chlorine_reduction_pct is not None:
            params['chlorine_reduction_pct'] = report.chlorine_reduction_pct
        if report.lead_ppb is not None:
            params['lead_ppb'] = report.lead_ppb
        if report.lead_reduction_pct is not None:
            params['lead_reduction_pct'] = report.lead_reduction_pct
        if report.arsenic_ppb is not None:
            params['arsenic_ppb'] = report.arsenic_ppb
        if report.arsenic_reduction_pct is not None:
            params['arsenic_reduction_pct'] = report.arsenic_reduction_pct
        if report.cyst_log_reduction is not None:
            params['cyst_log_reduction'] = report.cyst_log_reduction
        if report.turbidity_ntu is not None:
            params['turbidity_ntu'] = report.turbidity_ntu
        if report.taste_odor_reduction_pct is not None:
            params['taste_odor_reduction_pct'] = report.taste_odor_reduction_pct
        
        # Evaluate NSF compliance
        compliance_result = NSFRuleEngine.comprehensive_evaluation(params)
        nsf_42_pass = compliance_result['nsf_42']['status'] == 'PASS'
        nsf_53_pass = compliance_result['nsf_53']['status'] == 'PASS'
        
        # Combine failed parameters
        failed_parameters = (
            compliance_result['nsf_42']['failed_parameters'] +
            compliance_result['nsf_53']['failed_parameters']
        )
        
        # Determine fraud score (simple heuristic)
        fraud_score = calculate_fraud_score(params)
        
        # Determine risk level (simple heuristic)
        risk_level = determine_risk_level(params)
        
        # Calculate trust score
        trust_report = TrustScoreCalculator.generate_full_report(
            nsf_42_pass=nsf_42_pass,
            nsf_53_pass=nsf_53_pass,
            fraud_score=fraud_score,
            risk_level=risk_level,
            degradation_rate=calculate_degradation_rate(params)
        )
        
        # Generate explanation
        explanation = generate_explanation(
            nsf_42_pass, nsf_53_pass, fraud_score, risk_level, failed_parameters
        )
        
        return AnalysisResponse(
            filter_model=report.filter_model,
            nsf_42_status="PASS" if nsf_42_pass else "FAIL",
            nsf_53_status="PASS" if nsf_53_pass else "FAIL",
            failed_parameters=failed_parameters,
            fraud_score=float(fraud_score),
            risk_level=risk_level,
            trust_score=float(trust_report['trust_score']),
            trust_level=trust_report['trust_level'],
            recommendation=trust_report['recommendation'],
            explanation=explanation
        )
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Analysis failed: {str(e)}")


@app.get("/api/sample-report")
async def get_sample_report():
    """Get a sample water quality report for testing"""
    sample = WaterQualityReportParser.create_sample_report()
    return {
        "filter_model": sample['filter_model'],
        "parameters": sample['parameters']
    }


def calculate_fraud_score(params: dict) -> float:
    """
    Calculate fraud score based on suspicious patterns
    Returns 0-100 (0=trusted, 100=fraud)
    """
    fraud_score = 0
    
    # Check for suspiciously perfect numbers
    perfect_count = 0
    for key, value in params.items():
        if isinstance(value, float):
            if value == 90.0 or value == 95.0 or value == 100.0:
                perfect_count += 1
    
    if perfect_count >= 3:
        fraud_score += 30
    
    # Check for inconsistencies
    if 'lead_reduction_pct' in params and 'chlorine_reduction_pct' in params:
        lead_red = params['lead_reduction_pct']
        chlor_red = params['chlorine_reduction_pct']
        # Lead reduction typically higher than chlorine with modern filters
        if lead_red > chlor_red + 20:
            fraud_score += 10
    
    return min(100.0, fraud_score + 5)  # Add baseline trust


def determine_risk_level(params: dict) -> str:
    """Determine risk level: Safe, Moderate, or High"""
    
    # Check for critical failures
    if params.get('lead_ppb', 0) > 20 or params.get('arsenic_ppb', 0) > 15:
        return 'High'
    
    # Check for parameter degradation indicators
    degradation_indicators = 0
    
    if params.get('turbidity_ntu', 0) > 0.4:
        degradation_indicators += 1
    
    if params.get('lead_reduction_pct', 100) < 85:
        degradation_indicators += 1
    
    if params.get('arsenic_reduction_pct', 100) < 85:
        degradation_indicators += 1
    
    if degradation_indicators >= 2:
        return 'High'
    elif degradation_indicators == 1:
        return 'Moderate'
    else:
        return 'Safe'


def calculate_degradation_rate(params: dict) -> float:
    """Calculate estimated monthly degradation rate"""
    
    # Higher turbidity or lower reductions = higher degradation
    degradation = 0.5
    
    if params.get('turbidity_ntu', 0) > 0.3:
        degradation += (params.get('turbidity_ntu', 0) - 0.3) * 5
    
    # If reductions are dropping below ideal
    if params.get('lead_reduction_pct', 100) < 90:
        degradation += (90 - params.get('lead_reduction_pct', 100)) * 0.5
    
    return min(10.0, degradation)


def generate_explanation(nsf_42: bool, nsf_53: bool, fraud: float, risk: str, failed: list) -> str:
    """Generate human-readable explanation"""
    
    parts = []
    
    # Compliance summary
    if nsf_42 and nsf_53:
        parts.append("✅ This filter PASSES both NSF 42 and NSF 53 standards.")
    elif nsf_42:
        parts.append("⚠️ This filter PASSES NSF 42 aesthetic standards but FAILS NSF 53 health standards.")
    elif nsf_53:
        parts.append("⚠️ This filter PASSES NSF 53 health standards but FAILS NSF 42 aesthetic standards.")
    else:
        parts.append("❌ This filter FAILS both NSF standards.")
    
    # Failed parameters
    if failed:
        parts.append(f"Failed parameters: {', '.join(failed)}")
    
    # Fraud indication
    if fraud > 50:
        parts.append("🚨 WARNING: Fraud indicators detected in this report.")
    elif fraud > 30:
        parts.append("⚠️ This report has some unusual patterns.")
    
    # Risk assessment
    if risk == 'Safe':
        parts.append("✅ Predicted filter life: Good condition, safe to use.")
    elif risk == 'Moderate':
        parts.append("⚠️ Predicted filter life: Moderate condition, monitor performance.")
    else:
        parts.append("🔴 Predicted filter life: Poor condition, consider replacement.")
    
    return " ".join(parts)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
