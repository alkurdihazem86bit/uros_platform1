from pydantic import BaseModel, Field
from typing import List, Tuple, Optional

class ParserProvenance(BaseModel):
    engine: str = Field(description="اسم محرك الاستخراج (مثال: UROS_Hybrid, Docling)")
    layout_confidence: float = Field(description="درجة الثقة في البنية الهيكلية (0.0 إلى 1.0)")
    is_fallback: bool = Field(description="True إذا تم الاستخراج عبر خطة طوارئ (Fallback)")

class HierarchicalContext(BaseModel):
    section_path: List[str] = Field(default_factory=list, description="مسار العنصر في شجرة الوثيقة ['الفصل الأول', 'المقدمة']")
    parent_heading: Optional[str] = Field(None, description="العنوان المباشر الذي يسبق هذه القطعة")

class SpatialGrounding(BaseModel):
    logical_page: int = Field(description="رقم الصفحة المنطقي للـ PDF")
    printed_page: Optional[str] = Field(None, description="رقم الصفحة المطبوع كما يراه الإنسان (مثال: IV, 15)")
    reading_order_index: int = Field(description="الترتيب التسلسلي للقراءة")
    bbox: Tuple[float, float, float, float] = Field(description="الإحداثيات المطلقة [x0, y0, x1, y1]")

class EvidenceContent(BaseModel):
    type: str = Field(description="نوع المحتوى: 'paragraph', 'table', 'figure', 'heading'")
    text: str = Field(description="المحتوى النصي الفعلي")
    linked_entities: List[str] = Field(default_factory=list, description="معرفات العناصر المرتبطة (مثال: ربط شرح بجدول)")

class SemanticEvidenceUnit(BaseModel):
    chunk_id: str = Field(description="معرف فريد لهذه الوحدة")
    document_id: str = Field(description="معرف الوثيقة الأم")
    provenance: ParserProvenance
    context: HierarchicalContext
    spatial: SpatialGrounding
    content: EvidenceContent