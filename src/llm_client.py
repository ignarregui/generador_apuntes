from openai import OpenAI
from typing import Optional
from .config import config


class LLMClient:
    def __init__(self, model: Optional[str] = None, base_url: Optional[str] = None, api_key: Optional[str] = None):
        self.model = model or config.DEFAULT_MODEL
        self.base_url = base_url or config.base_url
        self.api_key = api_key or config.api_key
        
        self.client = OpenAI(
            base_url=self.base_url,
            api_key=self.api_key
        )

    def chat(self, system: str, user: str, temperature: float = 0.7) -> str:
        """Hace una llamada al LLM."""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user}
            ],
            temperature=temperature
        )
        return response.choices[0].message.content

    def chat_simple(self, prompt: str, temperature: float = 0.7) -> str:
        """Hace una llamada simple al LLM sin system prompt."""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature
        )
        return response.choices[0].message.content