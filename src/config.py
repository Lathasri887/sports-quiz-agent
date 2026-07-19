import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-3.5-flash")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_FILE_PATH = os.path.join(BASE_DIR, "data", "sports_facts.json")
CHROMA_DB_PATH = os.path.join(BASE_DIR, "chroma_db")

SUPPORTED_SPORTS = [
    "Cricket",
    "Football",
    "Badminton",
    "Tennis",
    "Basketball",
    "Hockey",
]

DIFFICULTY_LEVELS = [
    "Easy",
    "Medium",
    "Hard",
]