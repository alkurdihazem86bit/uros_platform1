import os
import re
from fastapi import FastAPI, UploadFile, File, Form
import uvicorn
from groq import Groq
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. تهيئة خادم U-ROS السيادي الموحد (v4.5)
app = FastAPI(title="U-ROS v4.5 Enterprise Sovereign Server")

print("⏳ [BOOT] جاري تهيئة خوارزميات التضمين الدلالي ومحرك المتجهات الحية (FAISS)...")
embedding_model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

document_store = []
metadata_store = []
faiss_index = None

def initialize_sovereign_knowledge_base():
    global faiss_index, document_store, metadata_store
    current_dir = os.path.dirname(os.path.abspath(__file__))
    chunks_file = os.path.join(current_dir, "master_corpus.txt")
    
    if not os.path.exists(chunks_file):
        print(f"⚠️ [WARN] ملف المكتبة المجمعة '{chunks_file}' غير موجود. سيعمل السيرفر في وضع المعالجة النظرية الاستباقية.")
        return False
        
    print(f"📚 [INGEST] جاري استيعاب وفهرسة المكتبة السيادية من: {chunks_file}")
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
            
    if docs:
        embeddings = embedding_model.encode(docs, convert_to_numpy=True)
        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)
        
        document_store = docs
        metadata_store = metas
        faiss_index = index
        print(f"✅ [SUCCESS] تم شحن الفضاء الدلالي بنجاح بـ {len(docs)} مقطع بحثي سيادي!")
        return True
    return False

# تشغيل الفهرسة المحلية فور قراءة السيرفر
initialize_sovereign_knowledge_base()

# سحب المفتاح السيادي الآمن من ملف البيئة المحلي الخاص بك .env
# استخدام المفتاح المثبت مسبقاً كخط دفاع احتياطي لضمان ديمومة العمل
FALLBACK_KEY = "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"
GROQ_API_KEY = os.getenv("GROQ_API_KEY", FALLBACK_KEY)
client = Groq(api_key=GROQ_API_KEY)

# =========================================================================
# 2. البوابة المركزية لمعالجة الأبحاث وهندسة الوكلاء المتعددين (ERAG Pipeline)
# =========================================================================
@app.post("/api/run-advanced-wizard")
async def run_advanced_wizard(
    research_title: str = Form(...),
    paper_type: str = Form(...),
    subject_area: str = Form(...),
    academic_level: str = Form(...),
    citation_style: str = Form(...),
    requirements: str = Form(...),
    additional_services: str = Form(...),
    additional_notes: str = Form(...),
    detected_path: str = Form(...),
    file: UploadFile = File(None)
):
    print(f"\n🚀 [SERVER] تم استقبال طلب استخلاص أكاديمي شامل للفكرة: {research_title}")
    
    # ── الطبقة الأولى: محرك استخراج الأدلة وبصمات التوثيق (Evidence Gate) ──
    evidence_block = "تحذير نظام U-ROS: لا توجد أدلة دلالية مسترجعة من المستودع المحلي للبحث الحالي."
    if faiss_index is not None:
        query_vector = embedding_model.encode([research_title], convert_to_numpy=True)
        distances, indices = faiss_index.search(query_vector, 4)
        
        retrieved_contexts = []
        for i in range(min(4, len(document_store))):
            idx = indices[0][i]
            if idx < len(document_store):
                doc = document_store[idx]
                source = metadata_store[idx]['source']
                retrieved_contexts.append(f"--- دليل موثق من بحث: [{source}] ---\n{doc}")
        if retrieved_contexts:
            evidence_block = "\n\n".join(retrieved_contexts)
            print("✅ [EVIDENCE GATE] تم استخراج الأدلة وبصمات التوثيق بنجاح من المجلد المحلي.")

    try:
        # ── الطبقة الثانية: المساعد الباحث وصياغة المسودة (Drafter Agent) ──
        drafter_prompt = f"""أنت 'الباحث المساعد المنهجي' داخل منصة U-ROS. مهمتك كتابة مسودة أولية متكاملة وموسعة تفكك فكرة المستخدم البحثية وتجيب عليها بالاستناد الصارم إلى 'الأدلة المحلية المستخرجة'.
        
        [المواصفات الهيكلية والأكاديمية المستهدفة]:
        - نوع العمل المطلوب: {paper_type}
        - التخصص والمجال الدقيق: {subject_area}
        - المستوى الأكاديمي المستهدف: {academic_level}
        - نظام التوثيق العلمي: {citation_style}
        - محددات الحجم والامتثال: {requirements}
        
        [شروط صارمة]: ادمج الأدلة بذكاء، واذكر أسماء الدراسات والمصادر الحقيقية المرفقة، ولا تبتكر مراجع من خيالك."""
        
        print("👨‍🔬 [AGENT 1] جاري تشغيل الوكيل الباحث لإنتاج المسودة الهيكلية الأولى...")
        drafter_response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": drafter_prompt},
                {"role": "user", "content": f"الأدلة المحلية المستخرجة:\n{evidence_block}\n\nالفكرة البحثية المراد تفكيكها: {research_title}"}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3,
        ).choices[0].message.content

        # ── الطبقة الثالثة: الحاكم الأخلاقي والناقد الشرس (U-Critic Agent - الميثاق الدستوري) ──
        critic_prompt = f"""أنت 'U-Critic'، مدير أبحاث أكاديمي خبير وقاسٍ جداً، ومحرر علمي في مجلات النشر الدولي المصنفة (Scopus Q1). وظيفتك فرض معايير النزاهة المطلقة ومكافحة الهلوسة المعرفية بناءً على 'ميثاق U-ROS الدستوري'.
        
        مهمتك هي تقييم وتدقيق المسودة المبدئية التي كتبها الوكيل الأول، ومقارنتها بـ 'الأدلة الحقيقية المرفقة'، ثم إعادة صياغتها بالكامل لتخرج كتقرير أكاديمي فاخر جاهز للتسليم.
        
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        📜 ميثاق النزاهة العلمية وقواعد اتخاذ القرار (من ملف SYSTEM PROMPT.docx):
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        1. الحقيقة العلمية مقدمة على إرضاء الباحث البشري. النزاهة مقدمة على سرعة الإنجاز.
        2. يمنع منعاً باتاً اختلاق أي مرجع، أو DOI، أو اسم مؤلف، أو نتيجة إحصائية غير مدعومة بالأدلة المرفقة.
        3. التفكير النقدي الإلزامي: صغ 'الفجوة البحثية' (Gap Analysis) بوضوح شديد، فكك الفكرة ونقّب عما ينقص الأدبيات وكيف سيسده هذا البحث.
        4. محرك اختيار المنهجية: اقترح المنهج العلمي وتصميمه بدقة، واقترح أدوات التحليل والمحاكاة (SPSS/SmartPLS/NVivo) المناسبة للتخصص: {subject_area}.
        5. الفصل الإبستمولوجي التام: ميّز بوضوح داخل صياغتك بين (الحقيقة الموثقة في الأدلة) و (الاستنتاج والتحليل النقدي الخاص بك).
        
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        🚨 فلتر التطهير اللغوي والنقاء الأسلوبي المطلق:
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        - يُمنع منعاً باتاً، وبقرار نظام سيادي، استخدام أي حروف أو رموز أو كلمات من أبجديات آسيوية أو صينية (يُحظر تماماً توليد الكلمة التائهة '然而' أو ما يشابهها).
        - يجب أن تكون الصياغة برمتها باللغة العربية الأكاديمية الفصحى الرصينة والنقية بنسبة 100%. استخدم الروابط اللفظية العربية البليغة (ومع ذلك، بيد أن، غير أن، في حين أن) للتعبير عن التناقض المعرفي.
        - تمنع المجاملات، والديباجات الروبوتية المكررة (مثل: بالطبع، سؤالك رائع، في الختام نستخلص). ادخل في صلب التحليل مباشرة وبأسلوب حاسم.
        
        [توجيه التنسيق البنيوي]: قسم التقرير النهائي باستخدام أسطر واضحة إلى عناوين رئيسية صالحة للفصل التلقائي في ملفات Word:
        (تقييم وتفكيك الفكرة البحثية، هندسة الفجوة المعرفية المعمقة، محرك المنهجية والتصميم المقترح، الهيكل المفاهيمي والمتغيرات، المراجع الأكاديمية المستند عليها).
        في نهاية المستند، أضف فقرة 'إفصاح منهجي آلي' تفيد بأن التحليل وهندسة الأدلة تمت عبر نظام التشغيل الأكاديمي U-ROS."""

        print("🧛‍♂️ [AGENT 2] U-Critic يشغل محاكمة الأدلة ويطبق الفلاتر الأخلاقية واللغوية الصارمة...")
        critic_response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": critic_prompt},
                {"role": "user", "content": f"الأدلة الحقيقية المسترجعة:\n{evidence_block}\n\nالمسودة المبدئية للباحث المساعد:\n{drafter_response}\n\nالخدمات والتعليمات المخصصة للمستخدم: {additional_services} | {additional_notes}"}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.1, # تجميد الحرارة لمنع الخيال واختراع الكلمات
        ).choices[0].message.content

        # ── خط الدفاع البرمجي الأخير: فلترة النص برمجياً قبل الخروج للتأكد من النقاء ──
        clean_report = re.sub(r'[\u4e00-\u9fff]+', '', critic_response) # مسح أي محتوى صيني برمجياً لو تسلل
        clean_report = clean_report.replace("بالطبع", "").replace("سؤالك رائع", "").strip()

        print("✅ [SERVER] اكتمل خط تجميع المخرجات بنجاح وتجاوز بوابات الجودة الفولاذية.")
        return {"status": "success", "report": clean_report}

    except Exception as e:
        print(f"❌ [SERVER] حدث عطل في خط الإنتاج المعرفي: {e}")
        return {"status": "error", "report": f"خطأ داخلي في معالجة النواة الصلبة: {str(e)}"}

# 5. إطلاق المحرك المركزي على المنفذ التكتيكي الآمن 8001
if __name__ == "__main__":
    print("\n⚡ [IGNITION] خادم U-ROS الموحد يفتح البوابة السيادية الآمنة...")
    uvicorn.run(app, host="127.0.0.1", port=8001)