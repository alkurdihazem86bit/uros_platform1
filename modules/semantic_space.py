import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. تهيئة نموذج التضمين (يُحمل لمرة واحدة فقط)
print("⏳ جاري تهيئة نموذج التضمين العربي...")
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

# 2. مستودعات الذاكرة (لتخزين النصوص والبيانات الوصفية)
document_store = []
metadata_store = []
faiss_index = None

def ingest_chunks_to_faiss(chunks_file_path, paper_name="sample.pdf"):
    global faiss_index, document_store, metadata_store
    
    print(f"\n🚀 بدء حقن البيانات من {os.path.basename(chunks_file_path)}...")
    
    with open(chunks_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    raw_chunks = content.split("--- Chunk")
    
    for idx, chunk in enumerate(raw_chunks):
        chunk = chunk.strip()
        if not chunk: continue
            
        clean_text = chunk.split("---\n")[-1].strip()
        if not clean_text: continue
            
        document_store.append(clean_text)
        metadata_store.append({"source": paper_name, "chunk_id": idx})
        
    if not document_store:
        print("⚠️ لم يتم العثور على مقاطع صالحة.")
        return

    print("🧠 جاري تحويل النصوص إلى متجهات رياضية (Embeddings)...")
    # تحويل النصوص إلى مصفوفات أرقام يفهمها الذكاء الاصطناعي
    embeddings = model.encode(document_store, convert_to_numpy=True)
    
    # 3. بناء الفضاء الدلالي (FAISS Index)
    dimension = embeddings.shape[1]
    faiss_index = faiss.IndexFlatL2(dimension)
    faiss_index.add(embeddings)
    
    print(f"✅ تم بناء الفضاء الدلالي بنجاح! يحتوي على {faiss_index.ntotal} متجه.")

def search_semantic_space(query, top_k=2):
    global faiss_index
    if faiss_index is None:
        print("⚠️ الفضاء الدلالي فارغ. يجب حقن البيانات أولاً.")
        return
        
    print(f"\n🔍 جاري البحث الدلالي عن: '{query}'...")
    
    # تحويل الاستعلام إلى متجه والبحث
    query_vector = model.encode([query], convert_to_numpy=True)
    distances, indices = faiss_index.search(query_vector, top_k)
    
    print("\n📊 النتائج المسترجعة (الأقرب دلالياً للاستعلام):")
    print("-" * 70)
    
    for i in range(top_k):
        idx = indices[0][i]
        dist = distances[0][i]
        meta = metadata_store[idx]
        doc = document_store[idx]
        
        print(f"📄 [النتيجة {i+1} | مسافة L2: {dist:.4f} | المقطع: {meta['chunk_id']}]")
        print(f"💬 النص المسترجع:\n{doc[:300]}...\n")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    chunks_file = os.path.join(current_dir, "extracted_chunks_log.txt")
    
    if os.path.exists(chunks_file):
        ingest_chunks_to_faiss(chunks_file)
        
        # اختبار الذكاء الدلالي باستعلام معقد ومباشر
        test_query = "كيف أثر الحجر الصحي على مسيرة الطلاب التعليمية؟"
        search_semantic_space(test_query)
    else:
        print(f"⚠️ ملف المقاطع غير موجود في المسار: {chunks_file}")