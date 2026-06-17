import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from groq import Groq

# ==========================================
# 1. إعدادات المفاتيح والنماذج
# ==========================================
# ⚠️ ضع مفتاح Groq الخاص بك هنا بين علامتي التنصيص
GROQ_API_KEY = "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" 

# تهيئة عميل Groq
client = Groq(api_key=GROQ_API_KEY)

print("⏳ جاري تهيئة نموذج التضمين العربي المحلي (FAISS)...")
embedding_model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

document_store = []
metadata_store = []
faiss_index = None

# ==========================================
# 2. محرك الحقن والفهرسة (Local OCR Data)
# ==========================================
def ingest_data(chunks_file_path):
    global faiss_index, document_store, metadata_store
    
    with open(chunks_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    raw_chunks = content.split("--- Chunk")
    
    for idx, chunk in enumerate(raw_chunks):
        clean_text = chunk.split("---\n")[-1].strip()
        if clean_text:
            document_store.append(clean_text)
            metadata_store.append({"chunk_id": idx})
            
    if not document_store: return False

    embeddings = embedding_model.encode(document_store, convert_to_numpy=True)
    faiss_index = faiss.IndexFlatL2(embeddings.shape[1])
    faiss_index.add(embeddings)
    return True

# ==========================================
# 3. محرك الاسترجاع والتوليد (RAG Engine)
# ==========================================
def ask_academic_question(query, top_k=2):
    print(f"\n🔍 [1] جاري البحث في الفضاء الدلالي عن الأدلة...")
    query_vector = embedding_model.encode([query], convert_to_numpy=True)
    distances, indices = faiss_index.search(query_vector, top_k)
    
    retrieved_contexts = []
    print("-" * 50)
    for i in range(top_k):
        idx = indices[0][i]
        doc = document_store[idx]
        retrieved_contexts.append(f"--- دليل رقم {i+1} ---\n{doc}")
        print(f"📄 تم استرجاع دليل (مقطع {metadata_store[idx]['chunk_id']})")
    
    context_block = "\n\n".join(retrieved_contexts)
    
    # هندسة الموجه (Prompt Engineering) لفرض هوية U-ROS
    system_prompt = """أنت 'مدير أبحاث أكاديمي' خبير. مهمتك الإجابة على سؤال الباحث بناءً على 'الأدلة' المرفقة فقط.
    قواعد صارمة:
    1. استخدم لغة أكاديمية عربية رصينة وخالية من الحشو.
    2. لا تخترع أي معلومات من خارج الأدلة (لا تهلوس).
    3. وثق إجابتك بالإشارة للأدلة (مثال: كما ورد في الدليل الأول...).
    4. إذا كانت الأدلة لا تحتوي على الإجابة، قل بوضوح: "لا توجد بيانات كافية في المصادر المرفقة للإجابة"."""
    
    print(f"\n🧠 [2] جاري إرسال الأدلة للدماغ السحابي (Groq - Llama3) للصياغة...")
    
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"الأدلة المستخرجة:\n{context_block}\n\nالسؤال الأكاديمي: {query}"}
            ],
            model="llama-3.3-70b-versatile", # أحدث وأقوى نموذج من Llama
            temperature=0.2, # حرارة منخفضة لضمان الدقة ومنع الخيال
        )
        
        final_answer = chat_completion.choices[0].message.content
        print("\n🎓 [الإجابة الأكاديمية الموثقة]:")
        print("=" * 70)
        print(final_answer)
        print("=" * 70)
        
    except Exception as e:
        print(f"❌ حدث خطأ في الاتصال السحابي: {e}")

# ==========================================
# 4. الإطلاق (System Ignition)
# ==========================================
if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    chunks_file = os.path.join(current_dir, "extracted_chunks_log.txt")
    
    if os.path.exists(chunks_file):
        if ingest_data(chunks_file):
            print("✅ تم تجهيز الفضاء الدلالي المحلي بنجاح.")
            
            # السؤال الذي سيتم توجيهه للنظام
            test_question = "كيف أثر الحجر الصحي ووباء كورونا على العملية التعليمية؟"
            
            print(f"\n❓ السؤال: {test_question}")
            ask_academic_question(test_question)
    else:
        print(f"⚠️ ملف المقاطع غير موجود: {chunks_file}")