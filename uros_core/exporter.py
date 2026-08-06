import os
from datetime import datetime
from io import BytesIO
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from typing import List, Dict, Any

def generate_docx_report(query: str, report_text: str, evidence_list: List[Dict[str, Any]], qs_score: float) -> BytesIO:
    """
    يقوم بتوليد ملف Word منسق للتقرير الأكاديمي شامل مسار التدقيق.
    """
    doc = Document()

    # 1. عنوان الوثيقة
    title = doc.add_heading('تقرير البحث السيادي (U-ROS)', 0)
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    # 2. بيانات وصفية
    meta_p = doc.add_paragraph(f"تاريخ الإصدار: {datetime.now().strftime('%Y-%m-%d %H:%M')} | مؤشر الجودة (QS): %{qs_score}")
    meta_p.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT

    # 3. السؤال البحثي
    doc.add_heading('السؤال البحثي:', level=1)
    q_p = doc.add_paragraph(query)
    q_p.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT

    # 4. التقرير المعتمد
    doc.add_heading('الإجابة المنهجية المعتمدة:', level=1)
    r_p = doc.add_paragraph(report_text)
    r_p.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
    r_p.paragraph_format.space_after = Pt(12)

    # 5. مسار التدقيق (الأدلة)
    doc.add_heading('مسار التدقيق والشفافية (الأدلة المسترجعة):', level=1)

    if not evidence_list:
        doc.add_paragraph("لم يتم استخدام أدلة نصية مباشرة.").alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
    else:
        for idx, ev in enumerate(evidence_list):
            meta = ev.get("metadata", ev)
            source_name = meta.get('source', 'غير محدد')
            year = meta.get('year', 'غير محدد')
            score = ev.get('final_score', 0.0) * 100

            doc.add_heading(f"دليل رقم ({idx+1}): {source_name} [{year}]", level=2)

            score_p = doc.add_paragraph(f"درجة المطابقة: {score:.1f}%")
            score_p.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT

            ev_text_p = doc.add_paragraph(ev.get('text', ''))
            ev_text_p.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
            ev_text_p.paragraph_format.left_indent = Inches(0.5)
            ev_text_p.paragraph_format.right_indent = Inches(0.5)

    # حفظ الملف في الذاكرة لتمريره للمستخدم مباشرة
    file_stream = BytesIO()
    doc.save(file_stream)
    file_stream.seek(0)

    return file_stream