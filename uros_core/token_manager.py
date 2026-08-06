import os
import time
import json
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# طبقة حوكمة التوكنز (Token Budget Manager v1.0)
# ==========================================

DAILY_LIMIT = int(os.getenv("DAILY_TOKEN_LIMIT", 100000))
SAFETY_THRESHOLD = float(os.getenv("TOKEN_SAFETY_THRESHOLD", 0.85))
BUDGET_FILE = os.path.join(os.path.dirname(__file__), "data", "uros_token_budget.json")

def _load_budget() -> dict:
    os.makedirs(os.path.dirname(BUDGET_FILE), exist_ok=True)
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if time.time() - data.get("last_reset", 0) > 86400:
            return _reset_budget()
        return data
    return _reset_budget()

def _save_budget(data: dict):
    os.makedirs(os.path.dirname(BUDGET_FILE), exist_ok=True)
    with open(BUDGET_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)

def _reset_budget() -> dict:
    data = {"used_tokens": 0, "last_reset": time.time(), "calls_count": 0}
    _save_budget(data)
    return data

def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 3)

def check_budget(estimated_tokens: int) -> dict:
    budget = _load_budget()
    used = budget["used_tokens"]
    used_percent = used / DAILY_LIMIT
    remaining = DAILY_LIMIT - used

    if used_percent >= 1.0:
        return {
            "allowed": False,
            "status": "DAILY_LIMIT_EXCEEDED",
            "used_percent": used_percent,
            "remaining": 0,
            "message": f"⛔ تم استنفاد الحصة اليومية الكاملة ({DAILY_LIMIT:,} رمز). تُستأنف الخدمة بعد 24 ساعة."
        }
    if used_percent >= SAFETY_THRESHOLD:
        if estimated_tokens > remaining:
            return {
                "allowed": False,
                "status": "BUDGET_EXCEEDED",
                "used_percent": used_percent,
                "remaining": remaining,
                "message": f"⚠️ تجاوز الطلب الحد الآمن. المتبقي: {remaining:,} | المطلوب: {estimated_tokens:,}."
            }
        return {
            "allowed": True, "status": "WARNING", "used_percent": used_percent, "remaining": remaining,
            "message": f"🟡 تحذير: استهلاك {used_percent*100:.1f}%. المتبقي: {remaining:,} رمز."
        }
    return {
        "allowed": True, "status": "OK", "used_percent": used_percent, "remaining": remaining,
        "message": f"✅ الميزانية سليمة."
    }

def record_usage(tokens_used: int):
    budget = _load_budget()
    budget["used_tokens"] += tokens_used
    budget["calls_count"] += 1
    _save_budget(budget)

def get_budget_status() -> dict:
    budget = _load_budget()
    used = budget["used_tokens"]
    used_percent = used / DAILY_LIMIT
    hours_since_reset = (time.time() - budget["last_reset"]) / 3600
    return {
        "used_tokens": used,
        "remaining_tokens": max(0, DAILY_LIMIT - used),
        "daily_limit": DAILY_LIMIT,
        "used_percent": round(used_percent * 100, 1),
        "calls_count": budget["calls_count"],
        "hours_since_reset": round(hours_since_reset, 1),
        "health": "CRITICAL" if used_percent >= 1.0 else "WARNING" if used_percent >= SAFETY_THRESHOLD else "OK"
    }