from abc import ABC, abstractmethod
from typing import List
from uros_core.evidence_schema import SemanticEvidenceUnit

class DocumentParserAdapter(ABC):
    """
    الواجهة الموحدة لجميع محركات استخراج النصوص في المنصة السيادية.
    """
    def __init__(self, parser_name: str, version: str):
        self.parser_name = parser_name
        self.version = version

    @abstractmethod
    def parse(self, file_path: str, document_id: str) -> List[SemanticEvidenceUnit]:
        """
        يجب أن تعيد قائمة من وحدات الأدلة الدلالية المتوافقة مع العقد الصارم.
        """
        pass

    @abstractmethod
    def get_confidence_score(self) -> float:
        """
        يُرجع درجة ثقة المحرك في قدرته على فهم هيكل هذه الوثيقة تحديداً.
        """
        pass