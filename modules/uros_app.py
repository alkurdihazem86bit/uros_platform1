import streamlit as st
import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from groq import Groq

# 1. إعدادات الصفحة البصرية
st.set_page_config(page_title="U-ROS | نظام البحث السيادي", page_icon="🎓", layout="wide")

# 2. إعدادات المفاتيح والنماذج
GROQ_API_KEY = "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" 
client = Groq(api_key=GROQ_API_KEY)

# استخدام @st.cache_resource لمنع تحميل النموذج في كل مرة نضغط فيها على زر
@st.cache_resource
def load_embedding_model():
    return SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

embedding_model = load_embedding_model()

# تهيئة الذاكرة المؤقتة للواجهة
if "document_store" not in st.session_state:
    st.session_state.document_store = []
    st.session_state.metadata_store = []
    st.session_state.faiss_index = None

# 3. دالة تحميل المكتبة (تعمل بضغطة زر)
def load_library():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    chunks_file = os.path.join(current_dir, "master_corpus.txt")
    
    if not os.path.exists(chunks_file):
        return False, "⚠️ ملف master_corpus.txt غير موجود. يرجى تشغيل batch_processor.py لحصاد الأبحاث أولاً."
        
    with open(chunks_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    raw_chunks = content.split("--- Chunk ---")
    docs = []
    metas = []
    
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
            docs.append(clean_text)
            metas.append({"source": source_name, "chunk_id": idx})
            
    if not docs: return False, "⚠️ ملف المكتبة فارغ."

    embeddings = embedding_model.encode(docs, convert_to_numpy=True)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)
    
    st.session_state.document_store = docs
    st.session_state.metadata_store = metas
    st.session_state.faiss_index = index
    
    return True, f"✅ تم تحميل {len(docs)} مقطع دلالي في الذاكرة الحية بنجاح!"

# ==========================================
# 4. بناء الواجهة الرسومية (UI Build)
# ==========================================
st.title("🎓 U-ROS: نظام التشغيل البحثي الذكي (v4.5)")
st.markdown("**محرك الاسترجاع الموثق (ERAG) + نظام الوكلاء المتعددين (Multi-Agent System)**")

# الشريط الجانبي (Sidebar)
with st.sidebar:
    st.header("⚙️ لوحة التحكم السيادية")
    if st.button("🔄 تحميل/تحديث مكتبة الأبحاث"):
        with st.spinner("جاري بناء الفضاء الدلالي..."):
            success, msg = load_library()
            if success:
                st.success(msg)
            else:
                st.error(msg)
    
    st.info("💡 ملاحظة: إذا قمت بإضافة ملفات PDF جديدة لمجلد library، يجب عليك إغلاق هذه الواجهة وتشغيل `batch_processor.py` من الشاشة السوداء أولاً، ثم العودة إلى هنا.")

# منطقة الدردشة (Chat Area)
st.markdown("---")
query = st.text_area("❓ اطرح سؤالك البحثي هنا ليقوم النظام بتحليله ومقارنة الأبحاث:", height=100)

if st.button("🚀 بدء التحليل الأكاديمي الصارم"):
    if not query:
        st.warning("الرجاء كتابة سؤال بحثي أولاً.")
    elif st.session_state.faiss_index is None:
        st.error("⚠️ يرجى الضغط على زر 'تحميل/تحديث مكتبة الأبحاث' من القائمة الجانبية أولاً.")
    else:
        # مرحلة الاسترجاع
        with st.spinner("🔍 جاري البحث واستخراج الأدلة السيادية..."):
            query_vector = embedding_model.encode([query], convert_to_numpy=True)
            distances, indices = st.session_state.faiss_index.search(query_vector, 4)
            
            retrieved_contexts = []
            for i in range(4):
                idx = indices[0][i]
                doc = st.session_state.document_store[idx]
                source = st.session_state.metadata_store[idx]['source']
                retrieved_contexts.append(f"--- دليل من بحث: [{source}] ---\n{doc}")
            
            evidence_block = "\n\n".join(retrieved_contexts)
            
            # تطبيق أخلاقيات UNESCO: الشفافية وقابلية التدقيق
            with st.expander("👁️ عرض الأدلة المستخرجة (Reasoning Trace) - اضغط للمراجعة البشرية"):
                st.info("هذه هي النصوص الحرفية التي سيستند إليها الذكاء الاصطناعي. يمكنك تدقيقها لمنع الانتحال.")
                st.text(evidence_block)

        # مرحلة الوكيل الأول
        with st.spinner("👨‍🔬 [الوكيل الأول] الباحث المساعد يكتب المسودة الأولى..."):
            drafter_prompt = "أنت 'باحث أكاديمي مساعد'. مهمتك كتابة إطار نظري للإجابة على سؤال المستخدم بناءً على الأدلة. اذكر أسماء المصادر بوضوح."
            drafter_response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": drafter_prompt},
                    {"role": "user", "content": f"الأدلة:\n{evidence_block}\n\nالسؤال: {query}"}
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.3,
            ).choices[0].message.content
            
        # مرحلة الوكيل الناقد
        with st.spinner("🧛‍♂️ [الوكيل الثاني] U-Critic يراجع المسودة ويطبق معيار Zero-Tolerance..."):
            critic_prompt = "أنت 'U-Critic'، مدير أبحاث أكاديمي شرس. قيم مسودة الباحث، تأكد من عدم وجود هلوسة نهائياً، وأن كل ادعاء موثق بالمصدر الموجود في الأدلة. قم بإعادة الصياغة لتكون إطاراً نظرياً احترافياً وموثقاً. في النهاية أضف فقرة إفصاح منهجي تفيد باستخدام U-ROS في التحليل."
            critic_response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": critic_prompt},
                    {"role": "user", "content": f"الأدلة:\n{evidence_block}\n\nالمسودة المبدئية:\n{drafter_response}\n\nالسؤال الأصلي: {query}"}
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.1,
            ).choices[0].message.content
            
        # عرض النتيجة النهائية
        st.success("✅ اكتملت عملية التوليد المعزز بتقييم الأدلة (ERAG)!")
        st.subheader("🏆 التقرير الأكاديمي النهائي (معتمد من U-Critic)")
        st.markdown(f"> {critic_response}")