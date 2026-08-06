import fitz  # PyMuPDF
from PIL import Image

try:
    from surya.layout import LayoutPredictor
    from surya.model.detection.model import load_model, load_processor
except Exception as e:
    try:
        from surya.model.layout.model import load_model
        from surya.model.layout.processor import load_processor
        from surya.layout import LayoutPredictor
    except Exception as e2:
        print(f"⚠️ تحذير: فشل استيراد مكتبة Surya نهائياً. السبب: {e2}")

class PyMuPDF_Native:
    def open(self, file_path: str):
        return fitz.open(file_path)

    def extract_bbox(self, page_idx: int, bbox, doc) -> str:
        page = doc[page_idx]
        rect = fitz.Rect(bbox.x0, bbox.y0, bbox.x1, bbox.y1)
        return page.get_text("text", clip=rect)

class LayoutAnalyzer:
    def __init__(self):
        try:
            self.model = load_model()
            self.processor = load_processor()
            self.predictor = LayoutPredictor()
        except Exception as e:
            print(f"⚠️ لم يتم تحميل نموذج Surya. السبب: {e}")
            self.model = None

    def detect(self, file_path: str, page_idx: int):
        if not self.model:
            return []

        doc = fitz.open(file_path)
        page = doc[page_idx]
        pix = page.get_pixmap()
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

        predictions = self.predictor(img, self.model, self.processor)

        layout_boxes = []
        for pred in predictions.bboxes:
            # استخدام نصوص مباشرة هنا بدلاً من ElementType المحذوف
            element_type = "paragraph"
            if pred.label == "Title": element_type = "heading"
            elif pred.label == "Table": element_type = "table"
            elif pred.label == "Picture": element_type = "figure"

            class Box:
                def __init__(self, t, coords):
                    self.type = t
                    self.x0, self.y0, self.x1, self.y1 = coords
                    self.bbox = self

            layout_boxes.append(Box(element_type, pred.bbox))

        return layout_boxes

class TesseractOCR:
    def __init__(self, lang="ara"):
        self.lang = lang

    def extract(self, file_path: str, page_idx: int, bbox) -> str:
        return "[تم استخراج النص عبر OCR]"