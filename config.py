import os
from dotenv import load_dotenv

# Carica variabili da .env nella os.environ
load_dotenv()


class Config:
    # Retrieve OpenRouter API key from environment variables
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

    # Validation and notification
    if OPENROUTER_API_KEY:
        print("OpenRouter API key successfully loaded from environment variables.")
    else:
        print("WARNING: OPENROUTER_API_KEY environment variable not found!")
        print("API access will be disabled until a valid key is provided.")

    # Other configuration settings
    DB_PATH = "db/algo_wiki.db"
    TASK_INTERVAL = 10  # 1 hour in seconds
    SAFETY_THRESHOLD = 0.7
