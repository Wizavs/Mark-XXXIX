import subprocess
import sys


def run(command: list[str]) -> None:
    subprocess.run(command, check=True)


print("Installing requirements...")
run([
    sys.executable,
    "-m",
    "pip",
    "install",
    "--disable-pip-version-check",
    "-r",
    "requirements.txt",
])

print("Installing Playwright browsers...")
run([sys.executable, "-m", "playwright", "install"])

print("\nSetup complete! Run 'python main.py' to start MARK XXXIX-OR.")
