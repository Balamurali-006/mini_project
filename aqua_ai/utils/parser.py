"""
PDF and Document Parser for Water Quality Test Reports
"""

import json
from typing import Dict, List, Any

class WaterQualityReportParser:
    """Parses water quality test data from various document formats"""
    
    # Common parameter names and their variations
    PARAMETER_MAPPINGS = {
        'chlorine': ['chlorine', 'cl2', 'residual chlorine', 'free chlorine'],
        'lead': ['lead', 'pb', 'lead content', 'lead concentration'],
        'arsenic': ['arsenic', 'as', 'arsenic content', 'arsenic concentration'],
        'cyst': ['cyst', 'giardia', 'cryptosporidium', 'protozoa'],
        'turbidity': ['turbidity', 'ntu', 'haze', 'cloudiness'],
        'microbial': ['bacteria', 'cfu', 'microbial count', 'colony forming units'],
        'taste_odor': ['taste', 'odor', 'flavor', 'smell', 'toc']
    }
    
    @staticmethod
    def normalize_parameter_name(param_str: str) -> str:
        """
        Normalize various parameter name formats to standard names
        
        Args:
            param_str: Raw parameter string from document
            
        Returns:
            Normalized parameter name
        """
        param_lower = param_str.lower().strip()
        
        for standard_name, variations in WaterQualityReportParser.PARAMETER_MAPPINGS.items():
            if any(var in param_lower for var in variations):
                return standard_name
        
        return param_lower  # Return original if no match
    
    @staticmethod
    def extract_numeric_value(value_str: str) -> tuple[float, str]:
        """
        Extract numeric value and unit from string
        
        Args:
            value_str: String like "45.2 %", "150 µg/L", "2.5 ppm"
            
        Returns:
            tuple (numeric_value, unit)
        """
        import re
        
        # Pattern: number with optional decimals, optional unit
        pattern = r'([\d.]+)\s*(%|mg/L|µg/L|ppb|ppm|NTU|CFU/mL|log)?'
        match = re.search(pattern, str(value_str))
        
        if match:
            value = float(match.group(1))
            unit = match.group(2) or ''
            return value, unit
        
        return None, None
    
    @staticmethod
    def parse_test_report_json(report_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse structured JSON report data
        
        Args:
            report_data: Dictionary with test parameters
            
        Returns:
            Standardized parameter dictionary
        """
        extracted_params = {}
        data_quality_flags = []
        
        for param, values in report_data.items():
            std_param = WaterQualityReportParser.normalize_parameter_name(param)
            
            # Handle percentage reduction values
            if isinstance(values, dict) and 'reduction_pct' in values:
                extracted_params[f'{std_param}_reduction_pct'] = values['reduction_pct']
            
            # Handle absolute concentration values
            elif isinstance(values, dict) and 'concentration' in values:
                value, unit = WaterQualityReportParser.extract_numeric_value(
                    f"{values['concentration']} {values.get('unit', '')}"
                )
                if value is not None:
                    extracted_params[f'{std_param}_ppb'] = value
            
            # Handle simple numeric values
            elif isinstance(values, (int, float)):
                extracted_params[f'{std_param}_value'] = values
            
            # Flag ambiguous data
            elif values is None or values == '':
                data_quality_flags.append(f'Missing value for {param}')
        
        return {
            'extracted_parameters': extracted_params,
            'data_quality_flags': data_quality_flags,
            'extraction_method': 'json_parse'
        }
    
    @staticmethod
    def validate_extracted_data(params: Dict[str, float]) -> Dict[str, bool]:
        """
        Validate extracted parameters are in reasonable ranges
        
        Args:
            params: Dictionary of extracted parameters
            
        Returns:
            Dictionary of validation results
        """
        validation_results = {}
        
        # Validate percentage values (0-100)
        percentage_params = [k for k in params.keys() if 'pct' in k or 'reduction' in k]
        for param in percentage_params:
            if 0 <= params.get(param, 0) <= 100:
                validation_results[f'{param}_valid'] = True
            else:
                validation_results[f'{param}_valid'] = False
        
        # Validate concentration values (must be positive)
        concentration_params = [k for k in params.keys() if 'ppb' in k or 'concentration' in k]
        for param in concentration_params:
            if params.get(param, 0) >= 0:
                validation_results[f'{param}_valid'] = True
            else:
                validation_results[f'{param}_valid'] = False
        
        return validation_results
    
    @staticmethod
    def create_sample_report() -> Dict[str, Any]:
        """
        Create sample test report for testing
        
        Returns:
            Sample report dictionary
        """
        return {
            'report_id': 'SAMPLE-2024-001',
            'date': '2024-01-15',
            'lab_name': 'Sample Water Lab',
            'filter_model': 'CF-1000',
            'parameters': {
                'chlorine_reduction_pct': 78.5,
                'lead_ppb': 8.2,
                'lead_reduction_pct': 92.3,
                'arsenic_ppb': 5.1,
                'arsenic_reduction_pct': 89.5,
                'cyst_log_reduction': 3.8,
                'turbidity_ntu': 0.2,
                'taste_odor_reduction_pct': 95.0
            },
            'service_gallons': 5000,
            'test_duration_days': 30
        }
