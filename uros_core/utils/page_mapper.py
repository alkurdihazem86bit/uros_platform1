class PageMapper:
    """طبقة مركزية لترجمة أرقام الصفحات المطبوعة إلى أرقام نظامية بناءً على الإزاحة (Offset)"""
    def __init__(self):
        # قاموس يحفظ الإزاحة لكل وثيقة (doc_id)
        # بالنسبة لـ RESEARCH_001، اكتشفنا أن الإزاحة هي +15
        self.offsets = {
            "RESEARCH_001": 15
        }

    def printed_to_logical(self, doc_id: str, printed_pages: list) -> list:
        """تحويل مصفوفة صفحات مطبوعة إلى صفحات نظام (Logical)"""
        if not printed_pages:
            return []
        offset = self.offsets.get(doc_id, 0)
        return [page + offset for page in printed_pages]