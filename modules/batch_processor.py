import os
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io

# مسار محرك Tesseract السيادي
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def process_pdf(pdf_path):
    print(f"\n📄 جاري المسح الضوئي لبحث: {os.path.basename(pdf_path)} ...")
    extracted_text = ""
    try:
        doc = fitz.open(pdf_path)
        # لتسريع الاختبار، حددنا القراءة لأول 20 صفحة من كل بحث (يمكنك زيادتها لاحقاً)
        num_pages = min(20, doc.page_count) 
        for page_num in range(num_pages):
            page = doc[page_num]
            mat = fitz.Matrix(2.0, 2.0)
            pix = page.get_pixmap(matrix=mat, alpha=False)
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            
            custom_config = r'-l ara --psm 3'
            text = pytesseract.image_to_string(img, config=custom_config)
            extracted_text += text + "\n"
        doc.close()
        return extracted_text
    except Exception as e:
        print(f"❌ خطأ في قراءة {os.path.basename(pdf_path)}: {e}")
        return ""

def chunk_text(text, chunk_size=800, overlap=150):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunks.append(" ".join(words[i:i + chunk_size]))
    return chunks

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    library_dir = os.path.join(current_dir, "library")
    output_file = os.path.join(current_dir, "master_corpus.txt")
    
    # التأكد من وجود مجلد المكتبة
    if not os.path.exists(library_dir):
        os.makedirs(library_dir)
        print(f"📁 تم إنشاء مجلد المكتبة في: {library_dir}")
        print("⚠️ المجلد فارغ! يرجى وضع أبحاث PDF بداخله ثم إعادة التشغيل.")
        exit()
        
    pdf_files = [f for f in os.listdir(library_dir) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print(f"⚠️ لم يتم العثور على أي أبحاث في مجلد {library_dir}. يرجى إضافة ملفات.")
        exit()
        
    print(f"📚 تم العثور على {len(pdf_files)} أبحاث في المكتبة. بدء الاستيعاب...")
    
    total_chunks = 0
    with open(output_file, "w", encoding="utf-8") as f:
        for pdf_name in pdf_files:
            pdf_path = os.path.join(library_dir, pdf_name)
            full_text = process_pdf(pdf_path)
            
            if full_text.strip():
                chunks = chunk_text(full_text)
                for idx, chunk in enumerate(chunks):
                    # بصمة التوثيق: ربط النص باسم ملف البحث
                    f.write(f"--- Chunk ---\n[المصدر: {pdf_name}]\n{chunk}\n\n")
                total_chunks += len(chunks)
                print(f"✅ تم استخراج {len(chunks)} مقطع من {pdf_name}")
                
    print(f"\n🎉 تمت العملية بنجاح! تم حفظ إجمالي {total_chunks} مقطع في {output_file}")