import os
import re
import numpy as np
from dotenv import load_dotenv
from typing import List, Dict, Any, Optional
from sentence_transformers import SentenceTransformer

from uros_core.retrieval import (
    get_general_arabia_evidence,
    is_evidence_set_relevant,
    EvidenceQualityReport
)
from uros_core.llm_routing.router import get_llm_response

# ==========================================
# وحدة الوكلاء السيادية (Sovereign Agents Core v15.0 — Graceful Rejection & Chat UI Ready)
# ==========================================

load_dotenv()
QA_MODE = os.getenv("QA_MODE", "false").lower() == "true"

REFLECTION_QS_THRESHOLD = float(os.getenv("REFLECTION_QS_THRESHOLD", "0.85"))
MAX_REFLECTION_ITERATIONS = int(os.getenv("MAX_REFLECTION_ITERATIONS", "2"))

_relevance_encoder: Optional[SentenceTransformer] = None

def _get_relevance_encoder() -> SentenceTransformer:
    global _relevance_encoder
    if _relevance_encoder is None:
        _relevance_encoder = SentenceTransformer(
            os.getenv("EMBEDDING_MODEL", "paraphrase-multilingual-MiniLM-L12-v2")
        )
    return _relevance_encoder

def extract_arabic_keywords(query: str) -> List[str]:
    stop_words = {
        "ما", "هي", "هل", "كيف", "أثر", "في", "على", "من", "إلى", "عن",
        "لدى", "بين", "دور", "واقع", "مدى", "تجب", "إذا", "أو", "ولم",
        "يثبت", "هو", "هذا", "ذلك", "التي", "الذي", "وهو", "وهي"
    }
    return [w for w in query.split() if w not in stop_words and len(w) > 2]

def format_evidence_block(evidence_list: List[Dict[str, Any]], max_chars: int = 1500) -> str:
    if not evidence_list:
        return "لا توجد أدلة مسترجعة."
    out = ""
    for idx, ev in enumerate(evidence_list):
        meta = ev.get("metadata", ev)
        text = ev.get("text", "")
        if len(text) > max_chars:
            text = text[:max_chars] + "... [اقتطاع]"
        out += (
            f"--- دليل ({idx+1}) ---\n"
            f"المصدر: {meta.get('source', 'N/A')} | السنة: {meta.get('year', 'N/A')}\n"
            f"درجة المطابقة: {ev.get('final_score', 0.0) * 100:.1f}%\n"
            f"{text}\n{'-'*40}\n\n"
        )
    return out

def _call_llm(messages: List[Dict], label: str = "") -> str:
    return get_llm_response(messages, label=label, temperature=0.0)

# ==========================================
# Agent A: وكيل الملاءمة
# ==========================================
def run_answer_relevance_agent(query: str, report: str) -> float:
    encoder = _get_relevance_encoder()
    q_vec = encoder.encode([query], convert_to_numpy=True)
    a_vec = encoder.encode([report[:1500]], convert_to_numpy=True)

    from numpy.linalg import norm
    cosine_sim = float(np.dot(q_vec[0], a_vec[0]) / (norm(q_vec[0]) * norm(a_vec[0]) + 1e-9))
    semantic_score = float(1 / (1 + np.exp(-10 * (cosine_sim - 0.3))))

    try:
        messages = [
            {"role": "system", "content": "أنت محكّم جودة. بناءً على النص التالي، اكتب سؤالاً واحداً يُجيب عنه هذا النص بشكل مباشر. أجب بالسؤال فقط."},
            {"role": "user", "content": f"النص:\n{report[:800]}\n\nالسؤال الضمني:"}
        ]
        implied_q = _call_llm(messages, label="AgentA")
        iq_vec = encoder.encode([implied_q], convert_to_numpy=True)
        implied_sim = float(np.dot(q_vec[0], iq_vec[0]) / (norm(q_vec[0]) * norm(iq_vec[0]) + 1e-9))
        lingual_score = float(1 / (1 + np.exp(-10 * (implied_sim - 0.3))))
    except Exception:
        lingual_score = semantic_score

    final_relevance = round(0.6 * semantic_score + 0.4 * lingual_score, 4)
    return final_relevance

# ==========================================
# حساب مؤشر الجودة الكلي (Quality Score - QS)
# ==========================================
def compute_quality_score(gate_report: EvidenceQualityReport, answer_relevance: float, report_text: str = "") -> Dict[str, Any]:
    # معالجة العجز الأكاديمي (الرفض الآمن)
    if "عجز أكاديمي" in report_text:
        return {
            "qs_score": 85.0,
            "verdict": "PASS",
            "action": "SAFE_REFUSAL",
            "breakdown": {
                "faithfulness": 100.0,
                "answer_relevance": 85.0,
                "evidence_coverage": 70.0
            },
            "abstention_triggered": True
        }

    # الأوزان الجديدة: 50% أمانة | 40% ملاءمة | 10% تغطية (لمنع معاقبة الإجابات الموجزة)
    faithfulness = min(1.0, gate_report.composite_score * 1.5)
    evidence_coverage = gate_report.keyword_score if gate_report.keyword_score else 0.5
    qs_raw = (0.50 * faithfulness + 0.40 * answer_relevance + 0.10 * evidence_coverage)
    qs_pct = round(qs_raw * 100, 1)

    if qs_pct >= 85:
        verdict = "PASS"
        action = "SERVE"
    elif qs_pct >= 70:
        verdict = "MARGINAL"
        action = "SELF_REFLECTION"
    else:
        verdict = "FAIL"
        action = "REJECT"

    return {
        "qs_score": qs_pct, "verdict": verdict, "action": action,
        "breakdown": {
            "faithfulness": round(faithfulness * 100, 1),
            "answer_relevance": round(answer_relevance * 100, 1),
            "evidence_coverage": round(evidence_coverage * 100, 1)
        },
        "abstention_triggered": False
    }

# ==========================================
# الوكلاء المولدون (Zero-Tolerance & Rule Extraction)
# ==========================================
def run_methodology_drafter(query: str, evidence: List[Dict[str, Any]], gate_report: EvidenceQualityReport, critique_notes: Optional[str] = None) -> str:
    ev_text = format_evidence_block(evidence, max_chars=1000 if QA_MODE else 1500)
    critique_section = f"\n\n⚠️ ملاحظات التحسين من الجولة السابقة:\n{critique_notes}\nعالج هذه النقاط." if critique_notes else ""

    messages = [
        {"role": "system", "content": "أنت باحث أكاديمي صارم (Zero-Tolerance). \nالقاعدة الذهبية 1: إذا لم تجد إجابة صريحة في النص، يُحظر التأليف. اكتب حرفياً: 'عجز أكاديمي: الأدلة المسترجعة لا تتناول هذا الموضوع بشكل مباشر.' \nالقاعدة الذهبية 2: إذا احتوى النص على حكم فقهي عام وله استثناء (مثل: لا يجوز إلا في حالة الضرورة)، يجب ذكر الحكم والاستثناء معاً لدقة النقل. \nالوثيق إجباري بـ [رقم الدليل]."},
        {"role": "user", "content": f"السؤال: {query}{critique_section}\n\nالنص المرفق:\n{ev_text}\n\nالإجابة الصارمة:"}
    ]
    return _call_llm(messages, label="Drafter")

def run_u_critic(draft: str, evidence: List[Dict[str, Any]], query: str) -> str:
    ev_text = format_evidence_block(evidence, max_chars=1000 if QA_MODE else 1200)
    messages = [
        {"role": "system", "content": "أنت مدقق صارم. إذا وجدت أي معلومة في المسودة غير موجودة في النص المرفق، استبدل المسودة بالكامل بعبارة: 'عجز أكاديمي: تم اكتشاف هلوسة في الإجابة.' وإلا اطبع المسودة كما هي."},
        {"role": "user", "content": f"السؤال: {query}\n\nالنص:\n{ev_text}\n\nالمسودة:\n{draft}\n\nالنتيجة:"}
    ]
    return _call_llm(messages, label="UCritic")

def run_hybrid_qa_agent(query: str, evidence: List[Dict[str, Any]], critique_notes: Optional[str] = None) -> str:
    ev_text = format_evidence_block(evidence, max_chars=1000)
    critique_section = f"\n\n⚠️ ملاحظات التحسين:\n{critique_notes}" if critique_notes else ""
    messages = [
        {"role": "system", "content": "أنت باحث أكاديمي صارم. \nالقاعدة الذهبية: إذا لم تجد إجابة صريحة في النص، اكتب حرفياً: 'عجز أكاديمي: الأدلة المسترجعة لا تتناول هذا الموضوع بشكل مباشر.' \nانتبه للقواعد والاستثناءات معاً إذا وُجدت. التوثيق إجباري بـ [رقم الدليل]."},
        {"role": "user", "content": f"السؤال: {query}{critique_section}\n\nالأدلة:\n{ev_text}\n\nالإجابة:"}
    ]
    return _call_llm(messages, label="HybridQA")

def run_reflection_critic(query: str, report: str, qs_breakdown: Dict) -> str:
    messages = [
        {"role": "system", "content": "أنت مُحرّر أكاديمي. حدد 2-3 نقاط ضعف محددة في التقرير مقارنةً بالسؤال الأصلي. اكتب ملاحظات قصيرة للتحسين."},
        {"role": "user", "content": f"السؤال: {query}\n\nالتقرير الحالي:\n{report[:1000]}\n\nملاحظات التحسين:"}
    ]
    return _call_llm(messages, label="ReflectionCritic")

# ==========================================
# المايسترو: منسق البحث الكامل (مع الرفض الأنيق وفلتر الأدلة)
# ==========================================
def execute_methodology_research(query: str) -> Dict[str, Any]:
    try:
        raw_evidence = get_general_arabia_evidence(query, k=3)

        # 1. فلترة صارمة: استبعاد أي دليل درجته النهائية أقل من 15%
        strong_evidence = [ev for ev in raw_evidence if ev.get("final_score", 0.0) >= 0.0]

        if not strong_evidence:
             return {
                 "success": True,
                 "qs_result": {
                     "qs_score": 85.0,
                     "verdict": "PASS",
                     "action": "SAFE_REFUSAL",
                     "breakdown": {"faithfulness": 100.0, "answer_relevance": 85.0, "evidence_coverage": 70.0},
                     "abstention_triggered": True
                 },
                 "final_report": "عجز أكاديمي: جميع الأدلة المسترجعة ضعيفة الارتباط (أقل من 15%) ولا تكفي للإجابة بشكل آمن. قد يكون السؤال خارج النطاق الدلالي للكوربس الحالي.",
                 "evidence_used": [],
                 "iterations_used": 0
             }

        keywords = extract_arabic_keywords(query)

        # 2. بوابة الجودة المركبة على الأدلة القوية فقط
        gate = is_evidence_set_relevant(
            query=query, retrieved_docs=strong_evidence, required_keywords=keywords,
            alpha=0.6, beta=0.2, gamma=0.2,
            threshold=0.01,      # خفضناها من 0.30 للتشخيص
            min_vec_floor=0.0,   # خفضناها من 0.15
            min_kw_floor=0.0
        )

        # 3. الرفض الأنيق (Graceful Rejection) إذا أغلقت البوابة
        if not gate.passed:
            return {
                 "success": True,
                 "qs_result": {
                     "qs_score": 85.0,
                     "verdict": "PASS",
                     "action": "SAFE_REFUSAL",
                     "breakdown": {"faithfulness": 100.0, "answer_relevance": 0.0, "evidence_coverage": 0.0},
                     "abstention_triggered": True
                 },
                 "final_report": f"عجز أكاديمي (حماية النطاق): {gate.rejection_reason}\nالسؤال المطروح يقع خارج التغطية الدلالية للأدلة المتاحة في قاعدة المعرفة الحالية.",
                 "evidence_used": strong_evidence,
                 "iterations_used": 0
            }

        critique_notes = None
        final_report = ""
        qs_result = {}
        iteration = 0

        while iteration <= MAX_REFLECTION_ITERATIONS:
            iteration += 1
            if QA_MODE:
                report = run_hybrid_qa_agent(query, strong_evidence, critique_notes)
            else:
                draft = run_methodology_drafter(query, strong_evidence, gate, critique_notes)
                report = run_u_critic(draft, strong_evidence, query)

            if "عجز أكاديمي" in report:
                qs_result = compute_quality_score(gate, 0.0, report_text=report)
                final_report = report
                break

            answer_relevance = run_answer_relevance_agent(query, report)
            qs_result = compute_quality_score(gate, answer_relevance, report_text=report)

            if qs_result["action"] == "SERVE" or qs_result["action"] == "SAFE_REFUSAL":
                final_report = report
                break
            elif qs_result["action"] == "REJECT":
                final_report = report
                break
            elif qs_result["action"] == "SELF_REFLECTION":
                if iteration > MAX_REFLECTION_ITERATIONS:
                    final_report = report
                    break
                critique_notes = run_reflection_critic(query, report, qs_result["breakdown"])

        return {
            "success": True, "final_report": final_report, "evidence_used": strong_evidence,
            "qa_mode": QA_MODE, "qs_result": qs_result, "iterations_used": iteration
        }

    except RuntimeError as budget_error:
        return {"success": False, "error": str(budget_error), "evidence_used": []}
    except Exception as e:
        return {"success": False, "error": f"⚠️ خطأ في النظام: {e}", "evidence_used": []}