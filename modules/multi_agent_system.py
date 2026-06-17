import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from groq import Groq

# ==========================================
# 1. إعدادات النظام السيادي
# ==========================================
GROQ_API_KEY = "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" 
client = Groq(api_key=GROQ_API_KEY)

print("⏳ جاري تهيئة الفضاء الدلالي المحلي (FAISS)...")
embedding_model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

document_store = []
metadata_store = []
faiss_index = None

# ==========================================
# 2. استيعاب المكتبة (Document Ingestion)
# ==========================================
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

# ==========================================
# 3. نظام الوكلاء المتعددين (Multi-Agent ERAG)
# ==========================================
def multi_agent_research(query, top_k=4):
    print(f"\n🔍 [مرحلة الاسترجاع] جاري استخراج الأدلة من المكتبة السيادية...")
    query_vector = embedding_model.encode([query], convert_to_numpy=True)
    distances, indices = faiss_index.search(query_vector, top_k)
    
    retrieved_contexts = []
    for i in range(top_k):
        idx = indices[0][i]
        doc = document_store[idx]
        source = metadata_store[idx]['source']
        retrieved_contexts.append(f"--- دليل من [{source}] ---\n{doc}")
    
    evidence_block = "\n\n".join(retrieved_contexts)
    print("✅ تم استخراج الأدلة الجوهرية وتمريرها لغرفة الوكلاء.\n")
    
    # ---------------------------------------------------------
    # الوكيل الأول: الباحث المبدئي (The Drafter Agent)
    # ---------------------------------------------------------
    drafter_prompt = """أنت 'باحث أكاديمي مساعد'. مهمتك كتابة إطار نظري مبدئي للإجابة على سؤال المستخدم بناءً على الأدلة المرفقة فقط.
    قواعدك:
    1. ادمج المعلومات وصغها بأسلوب أكاديمي.
    2. اذكر أسماء المصادر كما هي واردة في الأدلة.
    3. إذا وجدت تعارضاً بين الأدلة، اذكره."""
    
    print("👨‍🔬 [الوكيل 1: الباحث] يكتب المسودة الأولى...")
    drafter_response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": drafter_prompt},
            {"role": "user", "content": f"الأدلة:\n{evidence_block}\n\nالسؤال: {query}"}
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.3,
    ).choices[0].message.content

    # ---------------------------------------------------------
    # الوكيل الثاني: الناقد الشرس (U-Critic Agent) - Zero Tolerance
    # ---------------------------------------------------------
    critic_prompt = """أنت 'U-Critic'، مدير أبحاث أكاديمي شرس وقاسٍ جداً، تطبق معيار (Zero-Tolerance Provenance).
    مهمتك تقييم المسودة التي كتبها 'الباحث المساعد' ومقارنتها بـ 'الأدلة الأصلية'.
    خطوات التقييم (Evidence-Bounded Reasoning):
    1. فحص الهلوسة: هل أضاف الباحث أي معلومة غير موجودة حرفياً في الأدلة؟ (إذا نعم، قم بتمزيق المسودة).
    2. فحص التوثيق: هل ربط كل ادعاء باسم المصدر بدقة؟
    3. التناقضات (Contradiction): هل تجاهل الباحث أي تعارض بين الأبحاث؟
    
    طريقة ردك الصارمة:
    - ابدأ بتقييم نقدي لاذع للمسودة المبدئية (اكتشف الثغرات).
    - ثم قم بـ "إعادة كتابة المسودة بالكامل" لتصبح إطاراً نظرياً مثالياً (Scopus Q1 level)، خالياً من الهلوسة، وموثقاً توثيقاً حديدياً بأسماء المصادر الموجودة في الأدلة فقط."""

    print("🧛‍♂️ [الوكيل 2: U-Critic] يراجع المسودة ويطبق معايير Zero-Tolerance...\n")
    critic_response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": critic_prompt},
            {"role": "user", "content": f"الأدلة الأصلية:\n{evidence_block}\n\nالمسودة المبدئية للباحث:\n{drafter_response}\n\nالسؤال الأصلي: {query}"}
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.1, # حرارة شبه معدومة لمنع الخيال تماماً
    ).choices[0].message.content

    print("=" * 80)
    print("🏆 [التقرير النهائي بعد فلترة U-Critic]:")
    print("=" * 80)
    print(critic_response)
    print("=" * 80)

# ==========================================
# 4. الإطلاق (System Ignition)
# ==========================================
if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    chunks_file = os.path.join(current_dir, "master_corpus.txt") # نعتمد على حصاد المكتبة السابق
    
    if os.path.exists(chunks_file):
        if ingest_library(chunks_file):
            
            # سؤال بحثي معقد يتطلب تحليلاً
            test_question = "بناءً على الأبحاث المرفقة، ما هي أبرز التحديات التي واجهت المنظومة التعليمية، وهل هناك اتفاق أو تعارض بين المصادر في تحديد حجم الأزمة؟"
            
            print(f"❓ السؤال البحثي: {test_question}")
            multi_agent_research(test_question)
    else:
        print(f"⚠️ ملف المكتبة الشامل غير موجود: {chunks_file}\nيرجى تشغيل batch_processor.py أولاً.")