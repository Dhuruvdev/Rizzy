import httpx
import os
import json

class GrokClient:
    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"

    async def generate(self, system_prompt: str, user_prompt: str, temperature: float = 0.9) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://replit.com", # Optional for OpenRouter
            "X-Title": "Rizz Bot" # Optional for OpenRouter
        }
        
        payload = {
            "model": "x-ai/grok-beta", # OpenRouter format for Grok Beta
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": temperature
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(self.base_url, headers=headers, json=payload, timeout=30.0)
                if response.status_code != 200:
                    print(f"DEBUG: Status: {response.status_code} | Body: {response.text}")
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"OpenRouter API Error: {e}")
                return "Error: Could not reach the rizz gods. Try again later."
