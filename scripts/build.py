"""Build the manual and run content checks."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
env = dict(os.environ, NO_MKDOCS_2_WARNING="1")
subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict"], cwd=ROOT, env=env, check=True)
subprocess.run([sys.executable, "scripts/check_content.py"], cwd=ROOT, check=True)
subprocess.run([sys.executable, "scripts/check_identifiers.py"], cwd=ROOT, check=False)
