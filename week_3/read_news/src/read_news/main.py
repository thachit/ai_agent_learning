#!/usr/bin/env python
import sys
import os
import warnings

from datetime import datetime

from read_news.crew import ReadNews

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

os.makedirs('output', exist_ok=True)

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'country': 'Vietnam',
        'current_year': str(datetime.now().year)
    }

    try:
        result = ReadNews().crew().kickoff(inputs=inputs)
        print(result.raw)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {str(e)}")

if __name__ == '__main__':
    run()
