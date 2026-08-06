from typing import Dict, Any, Tuple

def evaluate_decision_gate(
    retrieval_score: float,     # R_score: درجة الاسترجاع السياقي
    faithfulness_score: float,  # F_score: درجة الإخلاص وعدم الهلوسة
    relevance_score: float,     # Rel_score: درجة صلة الإجابة بالسؤال
    citation_coverage: float,   # C_coverage: نسبة تغطية الاستشهادات
    contradiction_score: float, # Cont_score: درجة التناقض بين الأدلة
    weights: Dict[str, float] = None,
    thresholds: Dict[str, float] = None
) -> Tuple[str, float, Dict[str, Any]]:
    """
    محرك القرار المعماري لحساب درجة الجودة الشاملة (QS) وتحديد مسار التقرير البحثي.
    تطبق الدالة سياسة الفشل السريع (Fail-Fast) بناءً على أوزان مرنة قابلة للضبط حسب المجال.
    """

    # 1. تعيين الأوزان الافتراضية للمجالات الحساسة (تشديد أوزان الموثوقية والتناقض)
    default_weights = {
        "w1_retrieval": 0.20,
        "w2_faithfulness": 0.30,
        "w3_relevance": 0.20,
        "w4_citation": 0.20,
        "w5_contradiction": 0.10
    }
    w = weights or default_weights

    # 2. تعيين عتبات القبول والرفض المحددة في الوثيقة
    default_thresholds = {
        "accept": 0.85,
        "reflect": 0.70
    }
    t = thresholds or default_thresholds

    # 3. تطبيق المعادلة الرياضية للمنصة
    # QS = w1*R + w2*F + w3*Rel + w4*C - w5*Cont
    qs = (
        w["w1_retrieval"] * retrieval_score +
        w["w2_faithfulness"] * faithfulness_score +
        w["w3_relevance"] * relevance_score +
        w["w4_citation"] * citation_coverage -
        w["w5_contradiction"] * contradiction_score
    )

    # حصر النتيجة رياضياً بين 0.0 و 1.0
    qs = max(0.0, min(1.0, qs))

    # 4. آلية اتخاذ القرار بناءً على النتيجة التراكمية
    if qs >= t["accept"]:
        action = "ACCEPT"
        reason = "تجاوز حد القبول الصارم. المخرجات موثوقة منهجياً وصالحة للاعتماد."
    elif qs >= t["reflect"]:
        action = "SELF_REFLECTION"
        reason = "وقوع النتيجة في منطقة الشك التكيفية. تفعيل حلقة التفكير الذاتي (Iteration Loop) للتصحيح."
    else:
        action = "FAIL_FAST_REJECT"
        reason = "انخفاض النتيجة عن الحد الأدنى للجودة. رفض آلي ومنع التوليد لحماية النواة من الهلوسة."

    # 5. تجميع البيانات التشخيصية لمسار التدقيق (Audit Trail)
    diagnostics = {
        "retrieval_contribution": round(w["w1_retrieval"] * retrieval_score, 3),
        "faithfulness_contribution": round(w["w2_faithfulness"] * faithfulness_score, 3),
        "relevance_contribution": round(w["w3_relevance"] * relevance_score, 3),
        "citation_contribution": round(w["w4_citation"] * citation_coverage, 3),
        "contradiction_penalty": round(w["w5_contradiction"] * contradiction_score, 3),
        "rejection_reason": reason if action != "ACCEPT" else None
    }

    return action, round(qs, 4), diagnostics