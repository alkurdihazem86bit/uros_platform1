from typing import List
import uuid
import os
import gc
import fitz  # PyMuPDF لتقطيع الملف
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.datamodel.base_models import InputFormat

from uros_core.parsers.base_parser import DocumentParserAdapter
from uros_core.evidence_schema import SemanticEvidenceUnit, ParserProvenance, HierarchicalContext, SpatialGrounding, EvidenceContent

class DoclingParserAdapter(DocumentParserAdapter):
    """محرك الفهم البصري بوضعية (Micro-Batching) لتفادي انهيار الذاكرة"""
    def __init__(self):
        super().__init__(parser_name="IBM_Docling_MicroBatched", version="3.0")

        # إعدادات تخفيف الحمل
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_ocr = False
        pipeline_options.generate_page_images = False
        self.converter = DocumentConverter(
            allowed_formats=[InputFormat.PDF],
            format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)}
        )

    def parse(self, file_path: str, document_id: str) -> List[SemanticEvidenceUnit]:
        print("⚙️ جاري التحليل البصري بنظام الدفعات (Batch Processing) لحماية الذاكرة...")
        evidence_units = []

        # 1. فتح الملف الأصلي لتقسيمه
        original_doc = fitz.open(file_path)
        total_pages = len(original_doc)
        batch_size = 5  # ⚡ معالجة 5 صفحات فقط في كل دفعة لمنع امتلاء الـ RAM

        temp_dir = "data/temp_batches"
        os.makedirs(temp_dir, exist_ok=True)

        for start_page in range(0, total_pages, batch_size):
            end_page = min(start_page + batch_size - 1, total_pages - 1)
            print(f"🔄 جاري معالجة الدفعة: الصفحات {start_page + 1} إلى {end_page + 1} من أصل {total_pages}...")

            temp_pdf_path = os.path.join(temp_dir, "current_batch.pdf")

            # 2. استقطاع الـ 5 صفحات وحفظها في ملف مؤقت
            temp_doc = fitz.open()
            temp_doc.insert_pdf(original_doc, from_page=start_page, to_page=end_page)
            temp_doc.save(temp_pdf_path)
            temp_doc.close()

            try:
                # 3. تمرير الملف الصغير للمحرك الثقيل
                result = self.converter.convert(temp_pdf_path)
                doc = result.document

                for element in doc.texts + doc.tables:
                    if hasattr(element, 'text'):
                        text_content = element.text
                        elem_type = element.label.name if hasattr(element.label, 'name') else "paragraph"
                    elif hasattr(element, 'export_to_markdown'):
                        text_content = element.export_to_markdown()
                        elem_type = "table"
                    else:
                        continue

                    if not text_content.strip():
                        continue

                    # 4. حساب رقم الصفحة الحقيقي
                    bbox_coords = (0.0, 0.0, 0.0, 0.0)
                    actual_page_num = start_page + 1
                    if element.prov and len(element.prov) > 0:
                        prov = element.prov[0]
                        actual_page_num = start_page + prov.page_no
                        if prov.bbox:
                            bbox_coords = (prov.bbox.l, prov.bbox.t, prov.bbox.r, prov.bbox.b)

                    # استخراج العناوين الحقيقية!
                    parent_heading = "بدون عنوان"
                    if hasattr(element, 'heading') and element.heading:
                        parent_heading = element.heading

                    unit = SemanticEvidenceUnit(
                        chunk_id=f"{document_id}_{uuid.uuid4().hex[:8]}",
                        document_id=document_id,
                        provenance=ParserProvenance(
                            engine=self.parser_name,
                            layout_confidence=0.9,
                            is_fallback=False
                        ),
                        context=HierarchicalContext(
                            section_path=[parent_heading] if parent_heading != "بدون عنوان" else [],
                            parent_heading=parent_heading
                        ),
                        spatial=SpatialGrounding(
                            logical_page=actual_page_num,
                            reading_order_index=0,
                            bbox=bbox_coords
                        ),
                        content=EvidenceContent(
                            type=elem_type,
                            text=text_content
                        )
                    )
                    evidence_units.append(unit)
            except Exception as e:
                print(f"⚠️ حدث خطأ في معالجة هذه الدفعة: {e}")
            finally:
                # 5. تنظيف الذاكرة بالقوة بعد كل دفعة
                if os.path.exists(temp_pdf_path):
                    try: os.remove(temp_pdf_path)
                    except: pass
                gc.collect()  # أمر تفريغ الـ RAM

        original_doc.close()
        return evidence_units

    def get_confidence_score(self) -> float:
        return 0.95