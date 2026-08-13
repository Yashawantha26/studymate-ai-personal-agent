import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Model used by StudyMate AI
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-5.6")

# Study notes location
NOTES_FILE = "data/notes.txt"

# Basic agent settings
MAX_NOTES_LENGTH = 12000