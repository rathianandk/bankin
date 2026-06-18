# Banking System (Levels 1-4) — Python

This small project contains four levels of a simple banking system and pytest unit tests for each level.

Files:
- level1.py
- level2.py
- level3.py
- level4.py
- tests/test_level1.py
- tests/test_level2.py
- tests/test_level3.py
- tests/test_level4.py

Run tests:
1. Install pytest:
   pip install pytest

2. From project root run:
   pytest -q

Notes:
- Tests assume timestamps are numeric and use the same time unit consistently.
- Cashback is scheduled with a 86400000 offset (1 day in milliseconds) to match the provided logic.
