import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent.parent
load_dotenv(BASE_DIR / ".env")

class Config:
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
    OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")
    
    LMSTUDIO_BASE_URL = "http://localhost:1234/v1"
    USE_LMSTUDIO = os.getenv("USE_LMSTUDIO", "false").lower() == "true"
    
    @property
    def base_url(self) -> str:
        if self.USE_LMSTUDIO:
            return self.LMSTUDIO_BASE_URL
        return self.OPENROUTER_BASE_URL
    
    @property
    def api_key(self) -> str:
        if self.USE_LMSTUDIO:
            return "lm-studio"
        return self.OPENROUTER_API_KEY

config = Config()