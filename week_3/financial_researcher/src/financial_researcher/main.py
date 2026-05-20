#!/usr/bin/env python
import sys
import os
import warnings

from datetime import datetime

from financial_researcher.crew import ResearchCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

os.makedirs('output', exist_ok=True)

COMPANY = "MB Securities Joint Stock Company"

def run():
    """
    Run the research crew.
    """
    inputs = {
        'company': COMPANY
    }

    try:
        result = ResearchCrew().crew().kickoff(inputs=inputs)
        print("\n\n=== FINAL REPORT ===\n\n")
        print(result.raw)

        print("\n\nReport has been saved to output/report.md")
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

if __name__ == '__main__':
    run()