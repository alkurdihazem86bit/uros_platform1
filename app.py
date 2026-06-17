import streamlit as st
import requests
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt
from io import BytesIO

st.set_page_config(page_title="U-ROS v4.5 - Advanced Academic Platform", layout="wide")

# حقن كود CSS لتهيئة اتجاه الواجهة بالكامل من اليمين لليسار لتناسب الباحث العربي
st.markdown("""
    <style>
    .main { direction: rtl; text-align: right; }
    .stApp { direction: rtl; }
    h1, h2, h3, h4, p, span, label { text-align: right !important; direction: rtl !important; }
    div[data-baseweb="select"], div[data-baseweb="input"] { direction: rtl; text-align: right; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #1E3A8A;'>🏛️ منصة U-ROS v4.5</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #4B5563;'>محرك التنقيب بخوارزميات Elsevier وهندسة الأبحاث العلمية</h3>", unsafe_allow_html=True)
st.markdown("---")

# دالة الحقن البرمجي المتطورة لإنتاج ملف Word يدعم العربية RTL أصلياً 100%
def create_arabic_docx(report_text):
    doc = Document()
    
    # تنسيق عنوان المستند الرئيسي بخصائص RTL
    heading = doc.add_heading('تقرير الاستخلاص الأكاديمي المعمق (U-ROS)', level=1)
    heading.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    try:
        pPr = heading._p.get_or_add_pPr()
        bidi = OxmlElement('w:bidi')
        bidi.set(qn('w:val'), '1')
        pPr.append(bidi)
        for run in heading.runs:
            rPr = run._r.get_or_add_rPr()
            rtl = OxmlElement('w:rtl')
            rtl.set(qn('w:val'), '1')
            rPr.append(rtl)
            run.font.name = 'Arial'
    except Exception:
        pass
        
    # معالجة وتقسيم الأسطر وحقن علامات التوجيه البنيوية داخل XML
    for line in report_text.split('\n'):
        if not line.strip():
            doc.add_paragraph()
            continue
            
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        
        # 1. إجبار الفقرة بالكامل على اتجاه اليمين إلى اليسار (Paragraph-Level RTL)
        pPr = p._p.get_or_add_pPr()
        bidi = OxmlElement('w:bidi')
        bidi.set(qn('w:val'), '1')
        pPr.append(bidi)
        
        run = p.add_run(line)
        font = run.font
        font.name = 'Arial'
        font.size = Pt(13)
        
        # 2. إجبار معالج النصوص على إظهار الحروف كأبجدية عربية متصلة وسليمة (Run-Level RTL)
        rPr = run._r.get_or_add_rPr()
        rtl = OxmlElement('w:rtl')
        rtl.set(qn('w:val'), '1')
        rPr.append(rtl)
        
    bio = BytesIO()
    doc.save(bio)
    return bio.getvalue()

# --- محرك البحث والتحليل الذكي الموحد ---
st.markdown("### 🔍 مسار التحليل الذكي الموحد")
research_title = st.text_area("✍️ أدخل فكرتك البحثية، عنوانك، أو استعلامك الأكاديمي هنا:", placeholder="اكتب فكرتك البحثية... (سيقوم النظام بتحديد مسار المعالجة وقواعد البيانات تلقائياً بناءً على لغة الإدخال)")

detected_path = "غير محدد"
if research_title:
    if any("\u0600" <= c <= "\u06FF" for c in research_title):
        detected_path = "العربية (تفعيل مسار المعالجة المحلية والاعتماد المعمق على الملف المرجعي المرفق)"
        st.info(f"🌐 مسار المعالجة النشط تلقائياً: **{detected_path}**")
    else:
        detected_path = "الإنجليزية (تفعيل مسار قواعد البيانات العالمية والاتصال بـ APIs)"
        st.info(f"🌐 مسار المعالجة النشط تلقائياً: **{detected_path}**")

st.markdown("---")

col_form, col_output = st.columns([1, 1.2])

with col_form:
    st.markdown("### 📋 نموذج المواصفات الأكاديمية الشامل")
    
    # أ. نوع العمل الأكاديمي المستخرج بالكامل
    paper_type = st.selectbox("📄 نوع العمل الأكاديمي:", 
                              ["ورقة بحثية (Research Paper)", "رسالة ماجستير", "أطروحة دكتوراه", "مقال (Essay)",
                               "مراجعة أدبيات (Literature Review)", "دراسة حالة (Case Study)", "مخطط بحثي (Proposal)", 
                               "مقال نقدي (Article Critique)", "بحث فصلي (Term Paper)", "تقرير معمل (Lab Report)"])
    
    # ب. التخصص والمجال العام + خانة التخصص الدقيق الاختيارية المخصصة
    col1, col2 = st.columns(2)
    with col1:
        subject_area = st.selectbox("🎯 المجال الأكاديمي العام:", 
                                    ["تربية وتعليم", "إدارة أعمال وتسويق", "طب وصحة عامة", "تمريض وصيدلة", 
                                     "اقتصاد وتمويل", "قانون شريعة وأنظمة", "علوم سياسية وعلاقات دولية", "علم نفس واجتماع", 
                                     "لغويات وأدب ومناهج لغة", "علوم حاسب وتقنية معلومات", "هندسة وعمارة", "علوم أساسية (فيزياء/كيمياء/رياضيات)"])
    with col2:
        custom_subject = st.text_input("🎯 التخصص الدقيق النقدى (محدد يدوياً):", placeholder="اكتب التخصص الدقيق هنا...")
    
    # ج. المستوى الأكاديمي الشامل متضمناً أبحاث ما بعد الدكتوراه والنشر الدولي
    academic_level = st.selectbox("🎓 المستوى الأكاديمي المستهدف:", 
                                  ["جامعي / بكالوريوس", "دراسات عليا (ماجستير)", "دراسات عليا (دكتوراه)", "أبحاث ما بعد الدكتوراه - النشر الدولي (Scopus/ISI)"])
    
    # د. نظام التوثيق المتكامل + خانة الأسلوب المحلي الاختيارية للمجلات الإقليمية
    col3, col4 = st.columns(2)
    with col3:
        citation_style = st.selectbox("📑 نظام التوثيق المستهدف:", 
                                      ["APA 7th Edition", "MLA 9th Edition", "Chicago/Turabian Style", "Harvard Style", "IEEE", "Vancouver", "OSCOLA", "AMA", "Oxford", "غير ذلك (محدد بالملف المرفق)"])
    with col4:
        custom_citation = st.text_input("🖊️ أسلوب توثيق أو اسم مجلة محددة (اختياري):", placeholder="مثال: دليل التوثيق لجامعة الملك سعود...")

    # هـ. متطلبات الحجم (تم إلغاء قيود الزمن تماماً بناءً على توجيهك)
    col5, col6 = st.columns(2)
    with col5:
        pages_count = st.number_input("📄 عدد الصفحات المستهدفة بالعمل:", min_value=1, value=15, step=1)
    with col6:
        sources_count = st.number_input("📚 الحد الأدنى للمراجع المطلوبة للامتثال:", min_value=1, value=10, step=1)

    # ز. مصفوفة الخدمات الأكاديمية المقترحة والموسعة
    additional_services = st.multiselect("⚙️ مصفوفة الخدمات والتوجيهات التقنية المطلوبة:", 
                                         ["تطبيق خوارزميات إلسفير (Elsevier) للتنقيب عن الفجوة", 
                                          "تصميم الهيكل النظري والمفاهيمي المتقدم", 
                                          "استخراج وفحص توافق المراجع الحديثة",
                                          "صياغة وهندسة الفرضيات والأسئلة البحثية",
                                          "تصميم وتوجيه النمذجة الإحصائية (SPSS/SmartPLS/NVivo)", 
                                          "توليد مستخلص تنفيذي للبحث (Abstract)", 
                                          "تطويع وتنسيق مخرجات النص لتطابق نموذج المجلة المرفق",
                                          "التدقيق اللغوي الأكاديمي والنقد الهيكلي (Proofreading)"])

    uploaded_file = st.file_uploader("📂 رفع المستند المرجعي أو دليل كتابة المجلة (PDF):", type=["pdf"])
    additional_notes = st.text_area("📝 تعليمات خاصة أو قيود فرضية حاسمة للمحرك:", placeholder="أدخل أي محددات أو قيود صارمة تود من المحرك الامتثال لها...")

    if st.button("🚀 إطلاق محرك الاستخلاص المعمق"):
        if not research_title:
            st.warning("⚠️ يرجى تزويد صندوق البحث الموحد بالفكرة البحثية أولاً.")
        else:
            with st.spinner("جاري تشغيل خوارزميات التنقيب النصي لـ Elsevier وتحليل البناء المفهومي..."):
                try:
                    # تجميع وفصل المعطيات النصية عن الكتل الملفية لمنع حدوث الخطأ 422 نهائياً
                    data_payload = {
                        "research_title": str(research_title),
                        "paper_type": str(paper_type),
                        "subject_area": f"{subject_area} - {custom_subject}" if custom_subject.strip() else str(subject_area),
                        "academic_level": str(academic_level),
                        "citation_style": f"{citation_style} - {custom_citation}" if custom_citation.strip() else str(citation_style),
                        "requirements": f"حجم المستهدف: {pages_count} صفحة، الحد الأدنى للمراجع: {sources_count} مرجعاً",
                        "additional_services": ", ".join(additional_services) if additional_services else "لا يوجد",
                        "additional_notes": additional_notes if additional_notes.strip() else "لا يوجد",
                        "detected_path": str(detected_path)
                    }
                    
                    if uploaded_file:
                        files_payload = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                    else:
                        files_payload = {"file": ("", b"", "application/octet-stream")}
                    
                    res = requests.post("http://127.0.0.1:8001/api/run-advanced-wizard", data=data_payload, files=files_payload)
                    
                    if res.status_code == 200:
                        data = res.json()
                        if data.get("status") == "success":
                            st.session_state.wizard_report = data['report']
                        else:
                            st.error(data.get('report'))
                    else:
                        st.error(f"خطأ اتصال بالخادم الخلفي: {res.status_code} - يرجى التحقق من تشغيل ملف main.py")
                except Exception as e:
                    st.error(f"🚨 المحرك لا يستجيب بالمنفذ 8000. تفاصيل العطل: {str(e)}")

with col_output:
    st.markdown("### 📊 وثيقة العمل والمخرجات (Elsevier Mode)")
    if st.session_state.get('wizard_report', None):
        report_content = st.session_state.wizard_report
        st.markdown(report_content)
        
        st.markdown("---")
        # توليد مستند Word المعرب والمحاذاة التلقائية RTL
        docx_bytes = create_arabic_docx(report_content)
        st.download_button(
            label="📥 تحميل وثيقة التقرير المنسقة كاملاً Word (DOCX)",
            data=docx_bytes,
            file_name="U_ROS_Advanced_Report.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
    else:
        st.info("💡 في انتظار إدخال مواصفات الفكرة البحثية والضغط على زر إطلاق المحرك...")