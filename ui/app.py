import sys
import os

API_BASE_URL = os.getenv(
    "UROS_API_URL",
    os.getenv("API_BASE_URL", "http://uros_api:8000"),
).rstrip("/")

SEARCH_ENDPOINT = f"{API_BASE_URL}/api/v1/search"
import datetime
import requests
import streamlit as st

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.decision.router import LLMRouter
from src.retrieval.query_router import AcademicQueryRouter

st.set_page_config(page_title="U-ROS السيادية", page_icon="🏛️", layout="wide")

API_BASE_URL = os.getenv(
    "UROS_API_URL",
    os.getenv("API_BASE_URL", "http://uros_api:8000"),
)
SEARCH_ENDPOINT = f"{API_BASE_URL.rstrip('/')}/api/v1/search"
SEARCH_ENDPOINT = f"{API_BASE_URL.rstrip('/')}/api/v1/search"
REQUEST_TIMEOUT = 120


def inject_arabic_styling():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');
            * { font-family: 'Cairo', sans-serif !important; }
            .stApp { direction: rtl; }
            .stButton>button {
                width: 100% !important;
                font-weight: 700 !important;
                font-size: 16px !important;
                border-radius: 8px;
                background-color: #2e7d32 !important;
                color: white !important;
                border: none !important;
                transition: all 0.3s ease;
            }
            .stButton>button:hover {
                background-color: #1b5e20 !important;
                box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            }
            #MainMenu, footer, header { visibility: hidden; }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_arabic_styling()


@st.cache_resource
def load_ui_components():
    return AcademicQueryRouter(), LLMRouter()


@st.cache_resource
def get_http_session():
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json; charset=utf-8"})
    return session


def call_search_api(session: requests.Session, payload: dict):
    response = session.post(SEARCH_ENDPOINT, json=payload, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()


query_router, llm_router = load_ui_components()
http_session = get_http_session()

st.title("🏛️ منصة U-ROS الأكاديمية السيادية")
st.markdown("**(المعمارية المؤسسية المنقحة - V3.0 Structure-Aware)**")

with st.sidebar:
    st.header("⚙️ إعدادات محرك الاستدلال")
    st.caption(f"API: {SEARCH_ENDPOINT}")
    api_key_input = st.text_input("مفتاح Groq API", type="password")
    if api_key_input:
        os.environ["GROQ_API_KEY"] = api_key_input.strip()

query = st.text_input("❓ اطرح سؤالك الأكاديمي على البحث المفرس:")

if st.button("بحث واستخراج 🚀"):
    if not query.strip():
        st.warning("الرجاء إدخال سؤال أكاديمي صالح.")
        st.stop()

    if not os.environ.get("GROQ_API_KEY"):
        st.error("الرجاء إدخال مفتاح Groq API في القائمة الجانبية أولاً.")
        st.stop()

    with st.spinner("جاري فحص المستندات وبناء الدليل الرقمي..."):
        chroma_filter = query_router.build_chroma_filter(query)
        if chroma_filter:
            st.info(f"🎯 تم تفعيل الفلتر الهيكلي: {chroma_filter}")

        payload = {
            "query": query,
            "metadata_filter": chroma_filter,
            "force_global": False
        }

        try:
            search_json = call_search_api(http_session, payload)
            results = search_json.get("results", [])
        except requests.exceptions.ReadTimeout:
            st.error("❌ انتهت مهلة الاتصال بمحرك الاسترجاع. تأكد أن الخادم المحلي يعمل على 127.0.0.1:8000 وحاول مرة أخرى.")
            st.stop()
        except requests.exceptions.ConnectionError:
            st.error("❌ تعذر الاتصال بمحرك الاسترجاع المحلي. تأكد من تشغيل خادم الـ API على المنفذ 8000.")
            st.stop()
        except requests.exceptions.RequestException as e:
            st.error(f"❌ فشل طلب الاسترجاع: {e}")
            st.stop()

        context_str = "\n".join([r.get("text", "") for r in results]).strip()

        eval_prompt = f"""أنت نظام تدقيق أكاديمي. هل يحتوي السياق التالي على إجابة للسؤال؟
إذا كان السياق لا يحتوي على إجابة، أخرج هذه الكلمة البرمجية فقط: INSUFFICIENT_DATA
وإذا كان يحتوي، أخرج هذه الكلمة فقط: SUFFICIENT_DATA

السياق: {context_str}
السؤال: {query}"""

        eval_decision = llm_router.route_and_generate(eval_prompt)
        fallback_triggered = False

        if "INSUFFICIENT" in eval_decision.upper() or not results:
            st.warning("⚠️ صمام الأمان: لم نجد أدلة كافية في القسم المحدد، جاري إسقاط الفلتر والبحث الشامل...")
            fallback_triggered = True
            payload["force_global"] = True
            payload["metadata_filter"] = None

            try:
                search_json = call_search_api(http_session, payload)
                results = search_json.get("results", [])
                context_str = "\n".join([r.get("text", "") for r in results]).strip()
            except requests.exceptions.ReadTimeout:
                st.error("❌ انتهت مهلة الاتصال أثناء البحث الشامل.")
                st.stop()
            except requests.exceptions.ConnectionError:
                st.error("❌ تعذر الاتصال بمحرك الاسترجاع أثناء البحث الشامل.")
                st.stop()
            except requests.exceptions.RequestException as e:
                st.error(f"❌ فشل البحث الشامل: {e}")
                st.stop()

        final_prompt = f"""أنت مساعد أكاديمي دقيق. أجب عن السؤال المطروح بناءً على الأدلة المستخرجة فقط.
[الأدلة الأكاديمية]:
{context_str}

[السؤال المطروح]:
{query}

الإجابة الموثقة:"""

        final_answer = llm_router.route_and_generate(final_prompt)

        st.success("✅ اكتمل التحليل الأكاديمي بنجاح.")
        st.markdown("### 🎓 الإجابة الموثقة:")
        st.info(final_answer)

        transparency_text = (
            f"مسار التنفيذ: {'بحث شامل (Fallback)' if fallback_triggered else 'بحث مفلتر'}\n\n"
            f"الأدلة المرجعية:\n{context_str}"
        )

        report_content = (
            "تقرير الاستعلام الأكاديمي - منصة U-ROS\n"
            f"تاريخ الاستخراج: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            "--------------------------------------------------\n\n"
            f"[السؤال المطروح]:\n{query}\n\n"
            f"[الإجابة الموثقة]:\n{final_answer}\n\n"
            "--------------------------------------------------\n"
            f"[تقرير الشفافية والأدلة]:\n{transparency_text}\n"
        )

        st.download_button(
            label="📄 تنزيل تقرير الاستخراج (TXT)",
            data=report_content,
            file_name=f"U-ROS_Report_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain",
        )

        with st.expander("🔍 كشف الأدلة والمسار التنفيذي"):
            st.text_area("التفاصيل:", transparency_text, height=300)