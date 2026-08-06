import os
import requests
import json
from typing import List, Dict
from uros_core.llm_routing.base_provider import BaseLLMProvider

class OllamaProvider(BaseLLMProvider):
    def __init__(self):
        self.url = os.getenv("LOCAL_LLM_URL", "http://localhost:11434/api/chat")
        self.model = os.getenv("LOCAL_LLM_MODEL", "llama3")

    @property
    def provider_name(self) -> str:
        return f"Ollama (Local: {self.model})"

    def generate_response(self, messages: List[Dict[str, str]], temperature: float = 0.0) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature
            }
        }

        try:
            response = requests.post(self.url, json=payload, timeout=120)
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "")
        except requests.exceptions.ConnectionError:
            raise RuntimeError("⚠️ تعذر الاتصال بالخادم المحلي. تأكد من تشغيل Ollama أو LM Studio.")
        except Exception as e:
            raise RuntimeError(f"⚠️ خطأ في الاستجابة المحلية: {str(e)}")