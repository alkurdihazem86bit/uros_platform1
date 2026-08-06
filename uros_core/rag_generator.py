import sys
import os
import logging

# --- حماية المسارات ---
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
# ----------------------

import chromadb
from uros_core.retriever import AdvancedHybridRetriever
import uros_core.config as cfg

logger = logging.getLogger("RAGGenerator")

class AcademicRAGGenerator:
    def __init__(self):
        # 1. تهيئة الاتصال بقاعدة البيانات المتجهة (ChromaDB)
        # نعتمد على المسارات الموجودة في ملف الإعدادات، أو نستخدم المسار القياسي
        self.db_path = getattr(cfg, "CHROMA_DB_DIR", os.path.join(ROOT_DIR, "data", "chroma"))
        self.collection_name = getattr(cfg, "COLLECTION_NAME", "uros_collection")

        try:
            self.chroma_client = chromadb.PersistentClient(path=self.db_path)
            # نستخدم get_collection لضمان أننا نقرأ البيانات المفهرسة مسبقاً
            self.collection = self.chroma_client.get_collection(name=self.collection_name)
        except Exception as e:
            logger.error(f"فشل الاتصال بقاعدة البيانات في {self.db_path}: {e}")
            self.collection = None

        # 2. حقن قاعدة البيانات داخل محرك الاسترجاع
        self.retriever = AdvancedHybridRetriever(
            collection=self.collection,
            corpus_chunks=None,
            corpus_metadata=None
        )

    def build_prompt(self, query: str) -> str:
        # التأكد من جاهزية قاعدة البيانات قبل الاستعلام
        if self.collection is None:
            return "عذراً، قاعدة بيانات المعرفة (ChromaDB) غير متصلة أو غير موجودة في المسار المحدد."

        # 3. جلب الأدلة من محرك الاسترجاع الهجين
        # الدالة ترجع: texts, metas, dists
        texts, metas, dists = self.retriever.get_raw_candidates(query, retrieve_k=3)

        # 4. تجميع الأدلة في سياق واحد (Context)
        context_blocks = []
        for i in range(len(texts)):
            page = metas[i].get('logical_page', 'غير معروف') if metas[i] else 'غير معروف'
            text = texts[i].strip()
            clean_text = " ".join(text.split())
            context_blocks.append(f"[دليل من صفحة {page}]:\n{clean_text}")

        full_context = "\n\n".join(context_blocks) if context_blocks else "لم يتم العثور على أدلة مطابقة في قاعدة البيانات."

        # 5. بناء التلقين السيادي الصارم (Strict Prompt)
        prompt = f"""أنت مساعد بحثي أكاديمي في منصة U-ROS السيادية.
مهمتك هي الإجابة على سؤال المستخدم بناءً على الأدلة النصية المسترجعة فقط.

تعليمات صارمة:
1. لا تستخدم أي معلومات من خارج الأدلة المقدمة لك.
2. إذا لم تكن الإجابة موجودة في الأدلة، قل بوضوح: "لا توجد معلومات كافية في هذا البحث للإجابة على سؤالك".
3. يجب أن تستشهد برقم الصفحة عند كتابة أي معلومة (مثال: "بناءً على ما جاء في صفحة 27...").

السؤال: {query}

الأدلة المسترجعة من البحث:
{full_context}

الإجابة الأكاديمية:"""

        return prompt

if __name__ == "__main__":
    generator = AcademicRAGGenerator()
    test_query = "ما هي أهداف هذه الدراسة؟"
    print(generator.build_prompt(test_query))