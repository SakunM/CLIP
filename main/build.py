import subprocess
import sys

subprocess.run([
    sys.executable,
    "-m",
    "PyInstaller",
    "--onefile",
    "--noconsole",
    "main.py"
])

