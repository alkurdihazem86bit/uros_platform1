from typing import List
from dataclasses import dataclass
from .ml_wrappers import LayoutAnalyzer, TesseractOCR, PyMuPDF_Native

# 1. هياكل بيانات داخلية خفيفة جداً (بديل للملفات المحذوفة)
@dataclass
class BBox:
    x0: float
    y0: float
    x1: float
    y1: float

@dataclass
class DocumentElement:
    element_id: str
    type: str
    text: str
    bbox: BBox
    source_engine: str
    reading_order_index: int

@dataclass
class Page:
    pdf_page_index: int
    printed_page_number: str
    elements: List[DocumentElement]

@dataclass
class ParsedDocument:
    document_id: str
    metadata: dict
    pages: List[Page]

# 2. المحرك الداخلي (بدون الاعتماد على أي واجهات خارجية)
class UROSHybridParser:
    def __init__(self):
        self.layout_analyzer = LayoutAnalyzer()
        self.ocr_engine = TesseractOCR(lang="ara")
        self.native_engine = PyMuPDF_Native()

    def _is_text_layer_corrupted(self, native_text: str) -> bool:
        bad_chars = sum(1 for c in native_text if c == '\ufffd' or not c.isprintable())
        return len(native_text) > 0 and bad_chars > (len(native_text) * 0.1)

    def parse_pdf(self, file_path: str) -> ParsedDocument:
        parsed_pages = []
        doc = self.native_engine.open(file_path)

        for page_idx in range(len(doc)):
            layout_boxes = self.layout_analyzer.detect(file_path, page_idx)

            if not layout_boxes:
                page_rect = doc[page_idx].rect
                class DummyBox:
                    def __init__(self):
                        self.type = "paragraph"
                        self.x0, self.y0, self.x1, self.y1 = page_rect.x0, page_rect.y0, page_rect.x1, page_rect.y1
                        self.bbox = self
                layout_boxes = [DummyBox()]

            elements = []
            for idx, box in enumerate(layout_boxes):
                native_text = self.native_engine.extract_bbox(page_idx, box.bbox, doc)

                if not native_text or self._is_text_layer_corrupted(native_text):
                    text = self.ocr_engine.extract(file_path, page_idx, box.bbox)
                    engine_used = "tesseract_ocr"
                else:
                    text = native_text
                    engine_used = "pymupdf_native"

                if text.strip():
                    elements.append(DocumentElement(
                        element_id=f"p{page_idx}_e{idx}",
                        type=box.type,
                        text=text.strip(),
                        bbox=BBox(x0=box.x0, y0=box.y0, x1=box.x1, y1=box.y1),
                        source_engine=engine_used,
                        reading_order_index=0
                    ))

            sorted_elements = self._sort_reading_order_rtl(elements)
            body_elements, printed_page_num = self._filter_headers_footers(sorted_elements)

            parsed_pages.append(Page(
                pdf_page_index=page_idx,
                printed_page_number=printed_page_num,
                elements=body_elements
            ))

        return ParsedDocument(document_id=file_path, metadata={}, pages=parsed_pages)

    def _sort_reading_order_rtl(self, elements: List[DocumentElement]) -> List[DocumentElement]:
        sorted_elems = sorted(elements, key=lambda e: (e.bbox.y0, -e.bbox.x1))
        for i, el in enumerate(sorted_elems):
            el.reading_order_index = i
        return sorted_elems

    def _filter_headers_footers(self, elements: List[DocumentElement]):
        return elements, None