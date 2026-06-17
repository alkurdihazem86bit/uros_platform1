import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from groq import Groq

# ⚠️ ضع مفتاحك هنا
GROQ_API_KEY = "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" 
client = Groq(api_key=GROQ_API_KEY)

print("⏳ جاري تهيئة الفضاء الدلالي المحلي (FAISS)...")
embedding_model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

document_store = []
metadata_store = []
faiss_index = None

def ingest_library(chunks_file_path):
    global faiss_index, document_store, metadata_store
    
    with open(chunks_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    raw_chunks = content.split("--- Chunk ---")
    
    for idx, chunk in enumerate(raw_chunks):
        chunk = chunk.strip()
        if not chunk: continue
            
        lines = chunk.split('\n')
        source_name = "مجهول"
        
        # استخراج اسم البحث من النص
        if lines[0].startswith("[المصدر:"):
            source_name = lines[0].replace("[المصدر:", "").replace("]", "").strip()
            clean_text = "\n".join(lines[1:]).strip()
        else:
            clean_text = chunk
            
        if clean_text:
            document_store.append(clean_text)
            metadata_store.append({"source": source_name, "chunk_id": idx})
            
    if not document_store: return False

    embeddings = embedding_model.encode(document_store, convert_to_numpy=True)
    faiss_index = faiss.IndexFlatL2(embeddings.shape[1])
    faiss_index.add(embeddings)
    return True

def ask_academic_question(query, top_k=3): # سحبنا 3 أدلة من أبحاث مختلفة
    print(f"\n🔍 [1] جاري البحث في مكتبة الأبحاث...")
    query_vector = embedding_model.encode([query], convert_to_numpy=True)
    distances, indices = faiss_index.search(query_vector, top_k)
    
    retrieved_contexts = []
    print("-" * 50)
    for i in range(top_k):
        idx = indices[0][i]
        doc = document_store[idx]
        source = metadata_store[idx]['source']
        retrieved_contexts.append(f"--- دليل من بحث: {source} ---\n{doc}")
        print(f"📄 تم استرجاع دليل من بحث: {source}")
    
    context_block = "\n\n".join(retrieved_contexts)
    
    system_prompt = """أنت 'مدير أبحاث أكاديمي' خبير. مهمتك الإجابة على سؤال الباحث بناءً على 'الأدلة' المرفقة.
    قواعد صارمة:
    1. لغة أكاديمية رصينة وموضوعية.
    2. وثق إجابتك بذكر (اسم البحث) الذي استقيت منه المعلومة (مثال: كما أشار بحث كذا...).
    3. قارن بين الأبحاث إذا وجدت توافقاً أو اختلافاً.
    4. لا تهلوس بمعلومات من خارج الأدلة."""
    
    print(f"\n🧠 [2] جاري إرسال الأدلة للدماغ السحابي (Llama-3.3) للصياغة المجمعة...")
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"الأدلة المستخرجة:\n{context_block}\n\nالسؤال الأكاديمي: {query}"}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.2, 
        )
        print("\n🎓 [الإطار النظري / الإجابة الموثقة]:")
        print("=" * 70)
        print(chat_completion.choices[0].message.content)
        print("=" * 70)
    except Exception as e:
        print(f"❌ حدث خطأ: {e}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    chunks_file = os.path.join(current_dir, "master_corpus.txt")
    
    if os.path.exists(chunks_file):
        if ingest_library(chunks_file):
            print(f"✅ تم استيعاب {len(document_store)} مقطع من مكتبة الأبحاث بنجاح.")
            
            # سؤال اختبار المقارنة بين الأبحاث المرفقة
            test_question = "بناءً على الأبحاث المرفقة، ما هي أبرز التحديات التي واجهت المنظومة التعليمية، وكيف اختلفت الأبحاث في طرحها؟"
            
            print(f"\n❓ السؤال: {test_question}")
            ask_academic_question(test_question)
    else:
        print(f"⚠️ ملف المكتبة الشامل غير موجود: {chunks_file}\nيرجى تشغيل batch_processor.py أولاً.")