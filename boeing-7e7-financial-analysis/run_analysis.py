"""Run with: python run_analysis.py --output-dir outputs"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from boeing_7e7.__main__ import main

if __name__ == "__main__":
    main()
