#!/usr/bin/env python
"""
AQUA-AI Main Entry Point - Water Filter Quality Intelligence System

This script provides the main interface for running AQUA-AI analysis on water quality test reports.
Supports local execution, API mode, and CLI operations.
"""

import sys
import os
import warnings
from datetime import datetime
import json

# Add src to path for local execution
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from aqua_ai.crew import AquaAiCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run(report_path: str = None, report_data: dict = None):
    """
    Run the AQUA-AI crew to analyze a water quality test report
    
    Args:
        report_path: Path to PDF test report file
        report_data: Dictionary containing test parameters
    """
    
    # Use sample data if none provided (for testing)
    if not report_data:
        report_data = {
            'filter_model': 'Premium-500',
            'report_date': str(datetime.now().date()),
            'chlorine_reduction_pct': 78.5,
            'lead_ppb': 8.2,
            'lead_reduction_pct': 92.3,
            'arsenic_ppb': 5.1,
            'arsenic_reduction_pct': 89.5,
            'cyst_log_reduction': 3.8,
            'turbidity_ntu': 0.2
        }
    
    inputs = {
        'report_path': report_path or 'water_test_report.pdf',
        'report_data': json.dumps(report_data),
        'current_date': str(datetime.now().date())
    }
    
    try:
        print("\n" + "="*60)
        print("🌊 AQUA-AI Water Filter Quality Assessment")
        print("="*60)
        print(f"Analysis Date: {inputs['current_date']}")
        print(f"Report: {inputs['report_path']}")
        print("="*60 + "\n")
        
        crew = AquaAiCrew()
        result = crew.crew().kickoff(inputs=inputs)
        
        print("\n" + "="*60)
        print("✅ Analysis Complete")
        print("="*60)
        print(result)
        
        return result
    
    except Exception as e:
        raise Exception(f"❌ Error during analysis: {e}")


def train():
    """
    Train the AQUA-AI crew for improved performance
    
    Usage: aqua_ai train <iterations> <filename>
    """
    if len(sys.argv) < 3:
        print("Usage: aqua_ai train <iterations> <filename>")
        sys.exit(1)
    
    iterations = int(sys.argv[1])
    filename = sys.argv[2]
    
    sample_data = {
        'filter_model': 'Premium-500',
        'chlorine_reduction_pct': 85.0,
        'lead_ppb': 10.0,
        'lead_reduction_pct': 95.0
    }
    
    inputs = {
        'report_data': json.dumps(sample_data),
        'current_date': str(datetime.now().date())
    }
    
    try:
        print(f"Training AQUA-AI for {iterations} iterations...")
        crew = AquaAiCrew()
        crew.crew().train(n_iterations=iterations, filename=filename, inputs=inputs)
        print(f"✅ Training complete. Model saved to {filename}")
    
    except Exception as e:
        raise Exception(f"❌ Error during training: {e}")


def replay():
    """
    Replay a previous crew execution from a specific task
    
    Usage: aqua_ai replay <task_id>
    """
    if len(sys.argv) < 2:
        print("Usage: aqua_ai replay <task_id>")
        sys.exit(1)
    
    task_id = sys.argv[1]
    
    try:
        print(f"Replaying task {task_id}...")
        crew = AquaAiCrew()
        crew.crew().replay(task_id=task_id)
        print(f"✅ Replay complete")
    
    except Exception as e:
        raise Exception(f"❌ Error during replay: {e}")


def test():
    """
    Run test analysis with sample water quality data
    """
    print("Running AQUA-AI test analysis...")
    
    test_data = {
        'filter_model': 'Test-100',
        'lab': 'Test Lab',
        'chlorine_reduction_pct': 92.0,
        'lead_ppb': 12.0,
        'lead_reduction_pct': 93.0,
        'arsenic_ppb': 8.0,
        'arsenic_reduction_pct': 91.0,
        'cyst_log_reduction': 3.5,
        'turbidity_ntu': 0.3
    }
    
    result = run(report_data=test_data)
    return result


if __name__ == "__main__":
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "train":
            train()
        elif command == "replay":
            replay()
        elif command == "test":
            test()
        else:
            run()
    else:
        run()
