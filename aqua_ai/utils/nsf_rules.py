"""
NSF Standards Rule Engine for Water Filter Compliance Evaluation
"""

class NSFRuleEngine:
    """Evaluates water quality parameters against NSF 42 and NSF 53 standards"""
    
    # NSF 42 - Aesthetic Effects Thresholds
    NSF_42_CHLORINE_REDUCTION_MIN = 50  # Percentage
    NSF_42_TURBIDITY_MAX = 0.5  # NTU
    NSF_42_PARTICULATE_REDUCTION_MIN = 85  # Percentage
    
    # NSF 53 - Health Effects Thresholds
    NSF_53_LEAD_MCL = 15  # µg/L - Maximum Contamination Level
    NSF_53_LEAD_REDUCTION_MIN = 90  # Percentage
    NSF_53_ARSENIC_MCL = 10  # µg/L
    NSF_53_ARSENIC_REDUCTION_MIN = 90  # Percentage
    NSF_53_CYST_LOG_REDUCTION_MIN = 3.0  # 99.9% removal
    NSF_53_TURBIDITY_MAX = 0.5  # NTU
    NSF_53_VOC_REDUCTION_MIN = 90  # Percentage
    
    @staticmethod
    def evaluate_nsf_42(parameters: dict) -> dict:
        """
        Evaluate water quality against NSF 42 (Aesthetic) standards
        
        Args:
            parameters: Dict with keys like 'chlorine_reduction_pct', 'turbidity_ntu'
            
        Returns:
            dict with 'status', 'failed_parameters', 'details'
        """
        failed_params = []
        details = {}
        
        # Check chlorine reduction
        if 'chlorine_reduction_pct' in parameters:
            chlorine = parameters['chlorine_reduction_pct']
            if chlorine < NSFRuleEngine.NSF_42_CHLORINE_REDUCTION_MIN:
                failed_params.append('chlorine_reduction')
                details['chlorine'] = f"Failed: {chlorine}% < {NSFRuleEngine.NSF_42_CHLORINE_REDUCTION_MIN}% required"
            else:
                details['chlorine'] = f"Passed: {chlorine}% >= {NSFRuleEngine.NSF_42_CHLORINE_REDUCTION_MIN}%"
        
        # Check turbidity
        if 'turbidity_ntu' in parameters:
            turbidity = parameters['turbidity_ntu']
            if turbidity > NSFRuleEngine.NSF_42_TURBIDITY_MAX:
                failed_params.append('turbidity')
                details['turbidity'] = f"Failed: {turbidity} NTU > {NSFRuleEngine.NSF_42_TURBIDITY_MAX} NTU max"
            else:
                details['turbidity'] = f"Passed: {turbidity} NTU <= {NSFRuleEngine.NSF_42_TURBIDITY_MAX} NTU"
        
        status = "PASS" if not failed_params else "FAIL"
        
        return {
            'status': status,
            'failed_parameters': failed_params,
            'details': details
        }
    
    @staticmethod
    def evaluate_nsf_53(parameters: dict) -> dict:
        """
        Evaluate water quality against NSF 53 (Health Effects) standards
        
        Args:
            parameters: Dict with keys like 'lead_reduction_pct', 'lead_ppb', 'arsenic_ppb', etc.
            
        Returns:
            dict with 'status', 'failed_parameters', 'details'
        """
        failed_params = []
        details = {}
        
        # Check lead reduction and MCL
        if 'lead_ppb' in parameters:
            lead = parameters['lead_ppb']
            if lead > NSFRuleEngine.NSF_53_LEAD_MCL:
                failed_params.append('lead')
                details['lead'] = f"Failed: {lead} µg/L > {NSFRuleEngine.NSF_53_LEAD_MCL} µg/L MCL"
            else:
                details['lead'] = f"Passed: {lead} µg/L <= {NSFRuleEngine.NSF_53_LEAD_MCL} µg/L MCL"
        
        if 'lead_reduction_pct' in parameters:
            lead_reduction = parameters['lead_reduction_pct']
            if lead_reduction < NSFRuleEngine.NSF_53_LEAD_REDUCTION_MIN:
                failed_params.append('lead_reduction')
                details['lead_reduction'] = f"Failed: {lead_reduction}% < {NSFRuleEngine.NSF_53_LEAD_REDUCTION_MIN}%"
        
        # Check arsenic reduction and MCL
        if 'arsenic_ppb' in parameters:
            arsenic = parameters['arsenic_ppb']
            if arsenic > NSFRuleEngine.NSF_53_ARSENIC_MCL:
                failed_params.append('arsenic')
                details['arsenic'] = f"Failed: {arsenic} µg/L > {NSFRuleEngine.NSF_53_ARSENIC_MCL} µg/L MCL"
            else:
                details['arsenic'] = f"Passed: {arsenic} µg/L <= {NSFRuleEngine.NSF_53_ARSENIC_MCL} µg/L MCL"
        
        if 'arsenic_reduction_pct' in parameters:
            arsenic_reduction = parameters['arsenic_reduction_pct']
            if arsenic_reduction < NSFRuleEngine.NSF_53_ARSENIC_REDUCTION_MIN:
                failed_params.append('arsenic_reduction')
                details['arsenic_reduction'] = f"Failed: {arsenic_reduction}% < {NSFRuleEngine.NSF_53_ARSENIC_REDUCTION_MIN}%"
        
        # Check cyst log reduction
        if 'cyst_log_reduction' in parameters:
            cyst_log = parameters['cyst_log_reduction']
            if cyst_log < NSFRuleEngine.NSF_53_CYST_LOG_REDUCTION_MIN:
                failed_params.append('cyst_removal')
                details['cyst_log_reduction'] = f"Failed: {cyst_log} < {NSFRuleEngine.NSF_53_CYST_LOG_REDUCTION_MIN} required"
            else:
                pct_removal = (1 - (10 ** -cyst_log)) * 100
                details['cyst_log_reduction'] = f"Passed: {cyst_log} log ({pct_removal:.2f}% removal)"
        
        # Check turbidity
        if 'turbidity_ntu' in parameters:
            turbidity = parameters['turbidity_ntu']
            if turbidity > NSFRuleEngine.NSF_53_TURBIDITY_MAX:
                failed_params.append('turbidity')
                details['turbidity'] = f"Failed: {turbidity} NTU > {NSFRuleEngine.NSF_53_TURBIDITY_MAX} NTU max"
            else:
                details['turbidity'] = f"Passed: {turbidity} NTU <= {NSFRuleEngine.NSF_53_TURBIDITY_MAX} NTU"
        
        status = "PASS" if not failed_params else "FAIL"
        
        return {
            'status': status,
            'failed_parameters': failed_params,
            'details': details
        }
    
    @staticmethod
    def comprehensive_evaluation(parameters: dict) -> dict:
        """
        Perform both NSF 42 and NSF 53 evaluations
        
        Returns:
            dict combining both evaluations
        """
        nsf_42_result = NSFRuleEngine.evaluate_nsf_42(parameters)
        nsf_53_result = NSFRuleEngine.evaluate_nsf_53(parameters)
        
        return {
            'nsf_42': nsf_42_result,
            'nsf_53': nsf_53_result,
            'overall_status': 'PASS' if nsf_42_result['status'] == 'PASS' and nsf_53_result['status'] == 'PASS' else 'FAIL'
        }
