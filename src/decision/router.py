import os
import sys
import logging
from typing import Optional

from openai import OpenAI

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stdout,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("LLMRouter")


class LLMRouter:
    def __init__(self):
        self.api_key = os.environ.get("GROQ_API_KEY", "").strip()
        self.base_url = os.environ.get("OPENAI_BASE_URL", "https://api.groq.com/openai/v1").strip()
        self.model_name = os.environ.get("UROS_MODEL", "llama-3.3-70b-versatile").strip()
        self.client: Optional[OpenAI] = None

        logger.info(
            "Initializing LLMRouter | base_url=%s | model=%s | api_key_present=%s",
            self.base_url,
            self.model_name,
            bool(self.api_key),
        )

        if self.api_key:
            try:
                self.client = OpenAI(
                    api_key=self.api_key,
                    base_url=self.base_url,
                )
                logger.info("LLMRouter initialized successfully with model=%s", self.model_name)
            except Exception as e:
                logger.error("Failed to initialize LLMRouter client: %s", e, exc_info=True)
                self.client = None
        else:
            logger.warning("GROQ_API_KEY is missing. LLMRouter will run in fallback mode.")

    def is_available(self) -> bool:
        return self.client is not None

    def route_and_generate(self, prompt: str) -> str:
        prompt = (prompt or "").strip()
        if not prompt:
            logger.warning("Empty prompt received in route_and_generate.")
            return ""

        if self.client is None:
            logger.warning("LLM client is unavailable; returning empty generation result.")
            return ""

        try:
            logger.info(
                "LLM generate start | model=%s | prompt_chars=%s",
                self.model_name,
                len(prompt),
            )

            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "أنت مساعد بحثي أكاديمي عربي دقيق. "
                            "أجب فقط اعتمادًا على الأدلة المقدمة داخل الرسالة. "
                            "لا تُعد صياغة السؤال، ولا تُعد طباعة التعليمات، ولا تُرجع نص التلقين. "
                            "إذا لم تكف الأدلة، فأجب بعبارة: لا توجد معلومات كافية."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                temperature=0.1,
                max_tokens=700,
            )

            if not response:
                logger.warning("LLM response object is empty.")
                return ""

            if not getattr(response, "choices", None):
                logger.warning("LLM response has no choices. response=%r", response)
                return ""

            choice0 = response.choices[0]
            message = getattr(choice0, "message", None)
            finish_reason = getattr(choice0, "finish_reason", None)
            text = (getattr(message, "content", None) or "").strip()

            logger.info(
                "LLM raw content | finish_reason=%s | text_chars=%s | preview=%r",
                finish_reason,
                len(text),
                text[:500],
            )

            if not text:
                logger.warning("LLM returned empty content.")
                return ""

            if text == prompt:
                logger.warning("LLM returned the original prompt instead of an answer.")
                return ""

            if text.startswith("أنت مساعد بحثي أكاديمي"):
                logger.warning("LLM returned prompt-like content instead of final answer.")
                return ""

            if len(text) < 20:
                logger.warning("LLM text too short to accept.")
                return ""

            logger.info("LLM generate accepted | text_chars=%s", len(text))
            return text

        except Exception as e:
            logger.error("LLM generation failed: %s", e, exc_info=True)
            return ""