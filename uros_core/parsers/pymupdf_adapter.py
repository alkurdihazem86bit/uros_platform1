from typing import List
from .base_parser import DocumentParserAdapter
from uros_core.evidence_schema import SemanticEvidenceUnit, ParserProvenance, HierarchicalContext, SpatialGrounding, EvidenceContent
from .hybrid_parser import UROSHybridParser

class UROSHybridAdapter(DocumentParserAdapter):
    """
    محول (Adapter) يقوم بتغليف المحرك الحالي ليخرج بيانات تتطابق مع SemanticEvidenceUnit.
    """
    def __init__(self):
        super().__init__(parser_name="UROS_Legacy_Hybrid", version="1.0")
        self.internal_parser = UROSHybridParser()

    def parse(self, file_path: str, document_id: str) -> List[SemanticEvidenceUnit]:
        evidence_units = []
        # استخدام المحرك الحالي لجلب البيانات
        parsed_doc = self.internal_parser.parse_pdf(file_path)

        global_chunk_index = 0

        for page in parsed_doc.pages:
            for element in page.elements:
                global_chunk_index += 1

                # بناء العقد الجديد من البيانات المتاحة حالياً
                unit = SemanticEvidenceUnit(
                    chunk_id=f"{document_id}_ch{global_chunk_index}",
                    document_id=document_id,
                    provenance=ParserProvenance(
                        engine=self.parser_name,
                        layout_confidence=0.5, # قيمة افتراضية لحين تفعيل Surya بالكامل
                        is_fallback=(element.source_engine == "tesseract_ocr")
                    ),
                    context=HierarchicalContext(
                        section_path=[], # سيتم بناؤها لاحقاً بخوارزمية متقدمة
                        parent_heading=None
                    ),
                    spatial=SpatialGrounding(
                        logical_page=page.pdf_page_index,
                        printed_page=page.printed_page_number,
                        reading_order_index=element.reading_order_index,
                        bbox=(element.bbox.x0, element.bbox.y0, element.bbox.x1, element.bbox.y1)
                    ),
                    content=EvidenceContent(
                        type=element.type,
                        text=element.text,
                        linked_entities=[]
                    )
                )
                evidence_units.append(unit)

        return evidence_units

    def get_confidence_score(self) -> float:
        return 0.7 # تقدير مبدئي لنجاح التشغيل