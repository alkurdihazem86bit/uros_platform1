import os
from typing import List, Dict
from groq import Groq
from uros_core.llm_routing.base_provider import BaseLLMProvider
from uros_core.token_manager import estimate_tokens, check_budget, record_usage

class GroqProvider(BaseLLMProvider):
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("DEFAULT_MODEL", "llama-3.3-70b-versatile")
        if not self.api_key:
            raise ValueError("⚠️ مفتاح GROQ_API_KEY غير موجود في إعدادات البيئة.")
        self.client = Groq(api_key=self.api_key)

    @property
    def provider_name(self) -> str:
        return "Groq (Cloud)"

    def generate_response(self, messages: List[Dict[str, str]], temperature: float = 0.0) -> str:
        full_prompt = " ".join(m.get("content", "") for m in messages)
        est = estimate_tokens(full_prompt)
        budget_check = check_budget(est)

        if not budget_check["allowed"]:
            raise RuntimeError(f"BUDGET_EXHAUSTED: {budget_check['message']}")

        response = self.client.chat.completions.create(
            messages=messages,
            model=self.model,
            temperature=temperature
        )

        actual_tokens = response.usage.total_tokens if response.usage else est
        record_usage(actual_tokens)
        return response.choices[0].message.content