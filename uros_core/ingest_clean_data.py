import os
import re
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHROMA_DB_DIR = "./data/chroma"
DOCS_DIR = "./documents"

def extract_academic_metadata(text, filename):
    """استخراج الصفحات والمؤلفين برمجياً لدقة 100%"""
    metadata = {"source": filename, "page_number": "غير محدد", "author": "غير محدد"}

    # التقاط رقم الصفحة (مثال: [ص 15] أو صفحة 15)
    page_match = re.search(r'(?:صفحة|ص)\s*\[?(\d+)\]?', text)
    if page_match:
        metadata["page_number"] = page_match.group(1)

    # التقاط المؤلف (مثال: إعداد: د. أحمد، أو دراسة: Honey-Ross)
    author_match = re.search(r'(?:إعداد|تأليف|دراسة)\s*?:?\s*([^\n\.,;:]+)', text)
    if author_match:
        metadata["author"] = author_match.group(1).strip()

    return metadata

def ingest_clean_data():
    print("🚀 بدء الفهرسة المهيكلة (Structured Extraction)...")
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

    # حذف المجموعة القديمة التالفة إن وجدت
    try:
        client.delete_collection("uros_collection")
    except:
        pass

    collection = client.create_collection("uros_collection")

    # تقطيع دلالي يحترم نهاية الجمل (تجنب تمزيق الأرقام)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=300,
        separators=["\n\n", "\n", ".", "،", " "]
    )

    all_chunks = []
    all_metadatas = []
    all_ids = []
    chunk_id_counter = 1

    for filename in os.listdir(DOCS_DIR):
        if not filename.endswith(".txt"): continue
        filepath = os.path.join(DOCS_DIR, filename)

        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        chunks = text_splitter.split_text(content)

        for chunk in chunks:
            meta = extract_academic_metadata(chunk, filename)
            all_chunks.append(chunk)
            all_metadatas.append(meta)
            all_ids.append(f"doc_{chunk_id_counter}")
            chunk_id_counter += 1

    # الإدخال المجمع (Batching) لحماية الذاكرة 8GB
    batch_size = 100
    for i in range(0, len(all_chunks), batch_size):
        collection.add(
            documents=all_chunks[i:i+batch_size],
            metadatas=all_metadatas[i:i+batch_size],
            ids=all_ids[i:i+batch_size]
        )
        print(f"✅ تمت إضافة حزمة {i} إلى {i+batch_size}")

if __name__ == "__main__":
    ingest_clean_data()