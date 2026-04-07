"""
Trust Score Calculation Engine for Water Quality Assessment
"""

class TrustScoreCalculator:
    """Calculates comprehensive trust score from multiple signals"""
    
    # Weighting factors
    COMPLIANCE_WEIGHT = 0.5      # 50% - Most important
    FRAUD_CREDIBILITY_WEIGHT = 0.3  # 30% - (1 - fraud_score)
    PREDICTION_WEIGHT = 0.2     # 20% - Prediction confidence
    
    @staticmethod
    def calculate_compliance_component(nsf_42_pass: bool, nsf_53_pass: bool) -> float:
        """
        Calculate compliance component (0-100)
        
        Args:
            nsf_42_pass: Boolean - passed NSF 42 standard
            nsf_53_pass: Boolean - passed NSF 53 standard
            
        Returns:
            float 0-100
        """
        if nsf_42_pass and nsf_53_pass:
            return 100.0  # Both standards passed
        elif nsf_42_pass or nsf_53_pass:
            return 50.0   # One standard passed
        else:
            return 0.0    # No standards passed
    
    @staticmethod
    def calculate_fraud_credibility(fraud_score: float) -> float:
        """
        Calculate credibility component based on fraud score
        
        Args:
            fraud_score: float 0-100 (0=trusted, 100=likely fraud)
            
        Returns:
            float 0-100 (0=not credible, 100=highly credible)
        """
        # Invert fraud score: high fraud = low credibility
        return 100.0 - fraud_score
    
    @staticmethod
    def calculate_prediction_confidence(risk_level: str, degradation_rate: float) -> float:
        """
        Calculate prediction confidence based on risk assessment
        
        Args:
            risk_level: str - 'Safe', 'Moderate', or 'High'
            degradation_rate: float - monthly degradation percentage
            
        Returns:
            float 0-100
        """
        risk_to_confidence = {
            'Safe': 100.0,
            'Moderate': 60.0,
            'High': 20.0
        }
        
        base_confidence = risk_to_confidence.get(risk_level, 50.0)
        
        # Adjust based on degradation rate
        if degradation_rate > 10:
            base_confidence *= 0.8  # Reduce confidence for high degradation
        elif degradation_rate < 2:
            base_confidence *= 1.1  # Boost confidence for stable performance
        
        return min(100.0, base_confidence)  # Cap at 100
    
    @staticmethod
    def calculate_trust_score(
        compliance_component: float,
        fraud_credibility: float,
        prediction_confidence: float
    ) -> float:
        """
        Calculate final trust score using weighted formula
        
        Trust Score = (Compliance × 0.5) + (Credibility × 0.3) + (Prediction × 0.2)
        
        Args:
            compliance_component: float 0-100
            fraud_credibility: float 0-100
            prediction_confidence: float 0-100
            
        Returns:
            float 0-100
        """
        trust_score = (
            (compliance_component * TrustScoreCalculator.COMPLIANCE_WEIGHT) +
            (fraud_credibility * TrustScoreCalculator.FRAUD_CREDIBILITY_WEIGHT) +
            (prediction_confidence * TrustScoreCalculator.PREDICTION_WEIGHT)
        )
        
        return round(trust_score, 1)
    
    @staticmethod
    def get_trust_level(trust_score: float) -> str:
        """
        Convert numeric score to human-readable trust level
        
        Args:
            trust_score: float 0-100
            
        Returns:
            str - 'Critical', 'Low', 'Moderate', 'High', 'Very High'
        """
        if trust_score < 20:
            return 'Critical'
        elif trust_score < 40:
            return 'Low'
        elif trust_score < 60:
            return 'Moderate'
        elif trust_score < 80:
            return 'High'
        else:
            return 'Very High'
    
    @staticmethod
    def get_recommendation(trust_score: float, risk_level: str) -> str:
        """
        Get actionable recommendation based on trust score and risk
        
        Args:
            trust_score: float 0-100
            risk_level: str - 'Safe', 'Moderate', 'High'
            
        Returns:
            str - recommendation text
        """
        if trust_score >= 80 and risk_level == 'Safe':
            return 'Safe to Use - Continue normal operation'
        elif trust_score >= 70 and risk_level == 'Moderate':
            return 'Monitor - Test again in 3 months'
        elif trust_score >= 60:
            return 'Monitor - Increased testing frequency recommended'
        elif risk_level == 'High':
            return 'Replace Filter - High failure risk detected'
        else:
            return 'Investigate - Potential data quality issues'
    
    @staticmethod
    def generate_full_report(
        nsf_42_pass: bool,
        nsf_53_pass: bool,
        fraud_score: float,
        risk_level: str,
        degradation_rate: float
    ) -> dict:
        """
        Generate complete trust score report
        
        Returns:
            dict with all components and final score
        """
        compliance_comp = TrustScoreCalculator.calculate_compliance_component(nsf_42_pass, nsf_53_pass)
        credibility_comp = TrustScoreCalculator.calculate_fraud_credibility(fraud_score)
        prediction_comp = TrustScoreCalculator.calculate_prediction_confidence(risk_level, degradation_rate)
        
        trust_score = TrustScoreCalculator.calculate_trust_score(
            compliance_comp, credibility_comp, prediction_comp
        )
        
        return {
            'trust_score': trust_score,
            'trust_level': TrustScoreCalculator.get_trust_level(trust_score),
            'recommendation': TrustScoreCalculator.get_recommendation(trust_score, risk_level),
            'component_breakdown': {
                'compliance': round(compliance_comp, 1),
                'credibility': round(credibility_comp, 1),
                'prediction': round(prediction_comp, 1)
            },
            'weighting': {
                'compliance_weight': TrustScoreCalculator.COMPLIANCE_WEIGHT,
                'fraud_weight': TrustScoreCalculator.FRAUD_CREDIBILITY_WEIGHT,
                'prediction_weight': TrustScoreCalculator.PREDICTION_WEIGHT
            }
        }
