import os
from uros_core.indexing.vector_writer import VectorIndexWriter

class DummyContent:
    def __init__(self, text):
        self.text = text
        self.type = 'text'
class DummyProvenance:
    engine = 'manual_seed'
class DummyContext:
    parent_heading = 'المبحث الثاني'
class DummySpatial:
    logical_page = 15
class DummyUnit:
    def __init__(self, c_id, text):
        self.chunk_id = c_id
        self.document_id = 'thesis_01'
        self.content = DummyContent(text)
        self.provenance = DummyProvenance()
        self.context = DummyContext()
        self.spatial = DummySpatial()

sample_texts = [
    'تعتبر الآثار النفسية للأزمات الاجتماعية على المرأة من أهم التحديات التي تواجه المجتمعات، حيث تؤدي العزلة إلى زيادة معدلات القلق والضغط النفسي المضاعف.',
    'تشمل السياسات الحكومية المقترحة لدعم المرأة توفير مراكز دعم نفسي متخصصة، وتقديم إعانات مالية ومرونة في ساعات العمل للأمهات المعيلات في أوقات الأزمات.',
    'أثبتت منهجيات البحث الأكاديمي أن الدعم النفسي والاجتماعي الاستباقي يساهم بنسبة 70% في تحسين مرونة المرأة وقدرتها على تجاوز الصدمات الاقتصادية والاجتماعية.'
]

units = [DummyUnit(f'test_chunk_{i}', text) for i, text in enumerate(sample_texts)]

db = os.getenv('CHROMA_DB_DIR', '/app/data/chroma')
col = os.getenv('CHROMA_COLLECTION_NAME', 'uros_collection')

print(f'🚀 يتم الآن الضخ في مجموعة: {col}')
writer = VectorIndexWriter(db_path=db, collection_name=col)
writer.write(units)
