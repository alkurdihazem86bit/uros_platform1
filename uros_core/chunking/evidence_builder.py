from typing import List
import uuid
from uros_core.evidence_schema import SemanticEvidenceUnit, EvidenceContent, HierarchicalContext, SpatialGrounding

class SemanticEvidenceBuilder:
    """يقوم بتجميع القطع المتناثرة إلى فقرات أكاديمية متماسكة (Chunking) مع دمج العناوين"""

    def build_units(self, raw_elements: List[SemanticEvidenceUnit]) -> List[SemanticEvidenceUnit]:
        grouped_units = []
        current_heading = "بدون عنوان"
        buffer_text = ""
        start_page = 1

        for element in raw_elements:
            elem_type = element.content.type.upper()
            is_heading = elem_type in ["SECTION_HEADER", "PAGE_HEADER", "TITLE", "HEADING"]
            text = element.content.text.strip()

            if not text: continue

            if is_heading:
                # إذا كان لدينا نص سابق مخزن، نحفظه كوحدة متكاملة
                if buffer_text.strip():
                    grouped_units.append(self._create_unit(buffer_text, current_heading, start_page, element))
                    buffer_text = ""

                current_heading = text
                start_page = element.spatial.logical_page
                buffer_text += f"[{current_heading}]\n"
            else:
                if not buffer_text:
                     start_page = element.spatial.logical_page
                buffer_text += text + " "

                # إذا زاد الحجم عن 800 حرف، نقطعه ونبدأ جزءاً جديداً
                if len(buffer_text) > 800:
                    grouped_units.append(self._create_unit(buffer_text, current_heading, start_page, element))
                    buffer_text = f"[تابع - {current_heading}]\n"

        # حفظ آخر مخزن
        if buffer_text.strip() and not buffer_text.strip().startswith("[تابع"):
            grouped_units.append(self._create_unit(buffer_text, current_heading, start_page, raw_elements[-1]))

        print(f"🧩 تم ضغط ودمج {len(raw_elements)} قطعة متناثرة إلى {len(grouped_units)} فقرة أكاديمية متماسكة.")
        return grouped_units

    def _create_unit(self, text: str, heading: str, page: int, ref_element: SemanticEvidenceUnit) -> SemanticEvidenceUnit:
        return SemanticEvidenceUnit(
            chunk_id=f"grp_{uuid.uuid4().hex[:8]}",
            document_id=ref_element.document_id,
            provenance=ref_element.provenance,
            context=HierarchicalContext(parent_heading=heading, section_path=[heading]),
            spatial=SpatialGrounding(logical_page=page, reading_order_index=0, bbox=(0.0, 0.0, 0.0, 0.0)),
            content=EvidenceContent(type="paragraph", text=text.strip())
        )