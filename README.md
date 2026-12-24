# Day 28 - Pytest + Pandas EDA Finance Tracker
Handles 80,000 messy records.

## Design
- Task 1: pytest suites, edge cases, fixtures, >85% coverage with pytest-cov
- Task 2: Pandas EDA, null cleaning, duplicates, groupby analytics

## Run (One Command)
python generate_data.py && python pandas_eda.py && pytest tests/ -v --cov=finance

## Trade-offs
Pytest: simple, powerful fixtures vs unittest verbose. Pandas: fast vectorized cleaning vs manual loops slow for 80k.

## Security
No hardcoded secrets, config.json outside code, input validation, negative/null checks.
