import sys
import os

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(os.path.dirname(CURRENT_DIR))
if ROOT_DIR not in sys.path: sys.path.insert(0, ROOT_DIR)

from src.retrieval.vector_store import AdvancedHybridRetriever

class AcademicRAGGenerator:
    def __init__(self):
        self.retriever = AdvancedHybridRetriever()

    def build_prompt(self, query: str) -> str:
        texts, metas, _ = self.retriever.get_raw_candidates(query, retrieve_k=3)
        context_blocks = []
        for i in range(len(texts)):
            page = metas[i].get('logical_page', 'غير معروف') if metas[i] else 'غير معروف'
            clean_text = " ".join(texts[i].strip().split())
            context_blocks.append(f"[دليل موثق من صفحة {page}]:\n{clean_text}")

        full_context = "\n\n".join(context_blocks) if context_blocks else "لم يتم العثور على نصوص تطابق هذا الاستعلام."
        prompt = f"""أنت مساعد بحثي أكاديمي متقدم في منصة U-ROS السيادية. أجب بناءً على الأدلة المسترجعة فقط.
1. لا تقدم معلومات من خارج السياق المسترجع.
2. إذا لم يتضمن السياق إجابة مباشرة، قل بوضوح: "لا توجد معلومات كافية".
3. أشر صراحة إلى رقم الصفحة عند اقتباس حقيقة.

السؤال: {query}
الأدلة المسترجعة:
{full_context}
الإجابة الموثقة:"""
        return prompt
