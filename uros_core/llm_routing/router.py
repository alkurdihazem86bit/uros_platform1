import os
from typing import List, Dict
from uros_core.llm_routing.groq_provider import GroqProvider
from uros_core.llm_routing.ollama_provider import OllamaProvider

def get_llm_response(messages: List[Dict[str, str]], label: str = "", temperature: float = 0.0) -> str:
    """
    الموجه المعماري للنماذج (Model Router).
    يقوم بتوجيه الطلب للمزود المناسب ويدعم التحويل التلقائي (Fallback) للنموذج المحلي.
    """
    routing_policy = os.getenv("ACTIVE_LLM_PROVIDER", "auto").lower()

    # 1. حالة التشغيل المحلي الصرف
    if routing_policy == "local":
        print(f"🖥️ [{label}] توجيه محلي...")
        return OllamaProvider().generate_response(messages, temperature)

    # 2. حالة السحابة الصرفة
    elif routing_policy == "groq":
        print(f"☁️ [{label}] توجيه سحابي...")
        return GroqProvider().generate_response(messages, temperature)

    # 3. حالة التوجيه التلقائي (الخيار الأذكى: السحابة أولاً، ثم المحلي عند نفاذ الرصيد)
    else:
        try:
            return GroqProvider().generate_response(messages, temperature)
        except RuntimeError as e:
            error_msg = str(e)
            if "BUDGET_EXHAUSTED" in error_msg:
                print(f"🔄 [{label}] نفاذ الرصيد السحابي! تحويل تلقائي (Fallback) للنموذج المحلي...")
                return OllamaProvider().generate_response(messages, temperature)
            else:
                raise e