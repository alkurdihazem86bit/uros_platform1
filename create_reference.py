from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def para_rtl(p):
    pPr = p._p.get_or_add_pPr()
    bidi = OxmlElement('w:bidi'); bidi.set(qn('w:val'),'1'); pPr.append(bidi)
    jc = OxmlElement('w:jc'); jc.set(qn('w:val'),'right'); pPr.append(jc)

doc = Document()
for sec in doc.sections:
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(2.5)
body = doc._part._element.body
sectPr = body.sectPr or OxmlElement('w:sectPr')
body.append(sectPr)
sectPr.append(OxmlElement('w:bidi'))
sectPr.append(OxmlElement('w:rtlGutter'))
normal = doc.styles['Normal']
normal.font.name = 'Times New Roman'; normal.font.size = Pt(14)
normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
nPr = normal.element.get_or_add_pPr(); b = OxmlElement('w:bidi'); b.set(qn('w:val'),'1'); nPr.append(b)
for tag, size, color in [('Heading 1',18,(0x1E,0x3A,0x8A)),('Heading 2',16,(0x1D,0x6A,0x96)),('Heading 3',14,(0x2D,0x2D,0x2D))]:
    s = doc.styles[tag]; s.font.name='Arial'; s.font.size=Pt(size); s.font.bold=True; s.font.color.rgb=RGBColor(*color)
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pPr = s.element.get_or_add_pPr(); b = OxmlElement('w:bidi'); b.set(qn('w:val'),'1'); pPr.append(b)
    jc = OxmlElement('w:jc'); jc.set(qn('w:val'),'right'); pPr.append(jc)
p = doc.add_paragraph('reference doc for pandoc'); para_rtl(p)
doc.save('reference.docx')