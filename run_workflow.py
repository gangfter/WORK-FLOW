import subprocess
import sys

steps = [
    "ingestion/binance_ingest.py",
    "ingestion/coinbase_premium.py",
    "engine/signal_engine.py",
]

for step in steps:
    result = subprocess.run(["python", step])
    if result.returncode != 0:
        print(f"[ERROR] {step} failed (returncode={result.returncode}). Aborting.")
        sys.exit(result.returncode)
                
