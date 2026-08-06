import re
from typing import List, Dict

class AcademicQueryRouter:
    def __init__(self):
        # القاموس الموسع (Alias Expansion) مبني على الجذر بدون همزات لتطابق دالة التطبيع
        self.section_mapping = {
            r"(نتائج|مخرجات|توصلت|استنتج|خلصت|اظهرت|بينت)": ["النتائج والمناقشة", "الخاتمة والتوصيات"],
            r"(منهج|عينه|ادوات|اجراءات|طريقه|تصميم|مجتمع|حدود)": ["المنهجية والإجراءات"],
            r"(دراسات سابقه|اطار نظري|ادبيات|سياق نظري|تراث)": ["الدراسات السابقة", "الإطار النظري"],
            r"(اهداف|مشكله|تساؤل|سؤال|اسئله|غرض|اهميه|مبررات)": ["المقدمة والأهداف"]
        }

    def normalize_query(self, query: str) -> str:
        """
        تطبيع النص العربي لتقليل تأثير الاختلافات الإملائية والتشكيل.
        """
        q = query.strip()
        # إزالة التشكيل العربي بالكامل
        q = re.sub(r"[\u0617-\u061A\u064B-\u0652]", "", q)
        # توحيد أشكال الألف (أ، إ، آ) إلى ألف مجردة (ا)
        q = re.sub(r"[إأآ]", "ا", q)
        # توحيد التاء المربوطة إلى هاء لزيادة مرونة البحث (اختياري وفعال)
        q = re.sub(r"ة", "ه", q)
        # توحيد المسافات المتعددة
        q = re.sub(r"\s+", " ", q)
        return q

    def detect_target_sections(self, query: str) -> List[str]:
        normalized_q = self.normalize_query(query)
        target_sections = []

        for pattern, sections in self.section_mapping.items():
            if re.search(pattern, normalized_q, re.IGNORECASE):
                target_sections.extend(sections)

        # إزالة التكرار مع الحفاظ على الترتيب الأصلي
        return list(dict.fromkeys(target_sections))

    def build_chroma_filter(self, query: str) -> Dict:
        sections = self.detect_target_sections(query)
        if not sections:
            return {}

        if len(sections) == 1:
            return {"section_type": sections[0]}

        return {"section_type": {"$in": sections}}