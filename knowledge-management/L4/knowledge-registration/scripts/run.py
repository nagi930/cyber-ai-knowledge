#!/usr/bin/env python3
"""Run the knowledge-registration task from any working directory."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
    from runner import run

    run(__file__, "KM-REGISTER", "compare", "compare_claims")
