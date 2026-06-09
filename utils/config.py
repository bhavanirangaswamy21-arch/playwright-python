from dotenv import load_dotenv
from pathlib import Path
import os

# Get project root path
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env file
load_dotenv(BASE_DIR / ".env")

# Read variables
BASE_URL = os.getenv("BASE_URL")
USERNAME = os.getenv("SAUCE_USERNAME")
PASSWORD = os.getenv("SAUCE_PASSWORD")

print("BASE_URL =", BASE_URL)
print("USERNAME =", USERNAME)
print("PASSWORD =", PASSWORD)