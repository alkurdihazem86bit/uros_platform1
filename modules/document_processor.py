import os
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io

# 1. تعريف مسار محرك Tesseract السيادي الذي قمنا بتثبيته
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text_with_tesseract(pdf_path, max_pages=20):
    print(f"🚀 [U-ROS Local Vision] بدء تحليل الملف: {pdf_path} محلياً عبر Tesseract...")
    
    extracted_text = ""
    
    try:
        doc = fitz.open(pdf_path)
        num_pages = min(max_pages, doc.page_count)
        
        for page_num in range(num_pages):
            print(f"📸 جاري مسح الصفحة {page_num + 1}/{num_pages} وقراءتها...")
            page = doc[page_num]
            
            # تحويل الصفحة إلى صورة عالية الدقة 
            zoom = 2.0  
            mat = fitz.Matrix(zoom, zoom)
            pix = page.get_pixmap(matrix=mat, alpha=False)
            
            # تحويل مخرجات PyMuPDF إلى صورة متوافقة
            img_bytes = pix.tobytes("png")
            img = Image.open(io.BytesIO(img_bytes))
            
            # استخراج النص باللغة العربية (ara) التي قمنا بحقنها
            custom_config = r'-l ara --psm 3'
            page_text = pytesseract.image_to_string(img, config=custom_config)
            
            extracted_text += f"\n--- [الصفحة {page_num + 1}] ---\n{page_text}\n"
                
        doc.close()
        print("✅ تم استخراج النص بنجاح وبسرية تامة على جهازك المحلي!")
        return extracted_text
        
    except Exception as e:
        print(f"❌ حدث خطأ أثناء المعالجة: {e}")
        return ""

def chunk_text(text, chunk_size=800, overlap=150):
    """تقطيع النص دلالياً استعداداً للفضاء الدلالي"""
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks

def process_and_save(pdf_path, output_log="extracted_chunks_log.txt"):
    full_text = extract_text_with_tesseract(pdf_path)
    
    if not full_text.strip():
        print("⚠️ لم يتم استخراج أي نص. تأكد من تثبيت Tesseract واختيار اللغة العربية.")
        return
        
    chunks = chunk_text(full_text)
    
    try:
        # حفظ الملف في نفس مسار التشغيل الحالي
        output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), output_log)
        with open(output_path, "w", encoding="utf-8") as f:
            for idx, chunk in enumerate(chunks):
                f.write(f"--- Chunk {idx + 1} ---\n{chunk}\n\n")
        print(f"💾 تم حفظ {len(chunks)} مقطع دلالي في ملف {output_path} بترميز UTF-8.")
    except Exception as e:
        print(f"❌ خطأ في حفظ الملف: {e}")

if __name__ == "__main__":
    # 1. استخدام حرف 'r' قبل النص (Raw String) يمنع بايثون من إساءة فهم مسارات ويندوز
    # 2. تأكد من إضافة اسم ملف الـ PDF في نهاية المسار (مثال: paper.pdf)
    target_pdf_path = r"E:\uros_platform\sample_papers\test_research.pdf" 
    
    # التحقق من وجود الملف فعلياً قبل محاولة معالجته
    if os.path.exists(target_pdf_path):
        print(f"✅ تم العثور على الملف في: {target_pdf_path}")
        process_and_save(target_pdf_path)
    else:
        print(f"⚠️ خطأ: لم يتم العثور على أي ملف PDF في المسار المكتوب.")
        print(f"المسار الذي تم البحث فيه: {target_pdf_path}")