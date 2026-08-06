from typing import List
from uros_core.evidence_schema import SemanticEvidenceUnit

class QualityGateException(Exception):
    pass

class EvidenceQualityGate:
    """بوابة الجودة: تمنع مرور أي بيانات لا تستوفي المعايير الدلالية"""

    def __init__(self, min_confidence=0.4, max_chunk_length=3000):
        self.min_confidence = min_confidence
        self.max_chunk_length = max_chunk_length

    def validate(self, units: List[SemanticEvidenceUnit]) -> bool:
        if not units:
            raise QualityGateException("فشل البوابة: لا يوجد وحدات أدلة تم استخراجها.")

        # التحقق من أن المحرك لم يخرج "قطعة واحدة" ضخمة للصفحة (Page-sized chunk)
        if len(units) == 1 and len(units[0].content.text) > self.max_chunk_length:
            raise QualityGateException("فشل البوابة: المحرك أخرج صفحة كاملة كقطعة واحدة، وهذا سيدمر دقة الـ RAG.")

        invalid_units = []
        for unit in units:
            if unit.provenance.layout_confidence < self.min_confidence:
                invalid_units.append(unit.chunk_id)

        if len(invalid_units) > (len(units) * 0.5): # إذا كان أكثر من نصف الوثيقة مشوه
            raise QualityGateException(f"فشل البوابة: جودة الهيكل منخفضة جداً في {len(invalid_units)} وحدة.")

        print("✅ اجتياز بوابة الجودة: البيانات مهيكلة وصالحة للإدخال الدلالي.")
        return True