#!/usr/bin/env python
import os
import sys
import warnings

from datetime import datetime

from stock_vn_analyzer.crew import StockVnAnalyzer

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

os.makedirs('output', exist_ok=True)

if __name__ == '__main__':
    symbol = input("Enter symbol: ")
    if not symbol:
        exit()

    cost_basis = input("Enter cost basis: ")
    quantity = input("Enter holding quantity: ")
    time_term = int(input("Select term: 1 for short-term, 2 for medium-term, 3 for long-term: "))
    if time_term == 1:
        time_term = "short-term"
    elif time_term == 2:
        time_term = "medium-term"
    elif time_term == 3:
        time_term = "long-term"

    inputs = {
        'symbol': symbol.upper(),
        'cost_basis': int(cost_basis),
        'quantity': int(quantity),
        'time_term': time_term,
        'current_year': str(datetime.now().year)
    }

    try:
        result = StockVnAnalyzer().crew().kickoff(inputs=inputs)
        print("\n\n=== FINAL REPORT ===\n\n")
        print(result.raw)
        print("\n\nReport has been saved to output/report.md")
    except Exception as e:
            raise Exception(f"An error occurred while running the crew: {e}")

    # run(symbol, cost_basis, quantity, time_term)


