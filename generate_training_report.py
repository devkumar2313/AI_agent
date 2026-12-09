# Complete 57-Page Practical Training Report Generator
import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

# Import all chapters
from chapters_1_to_4 import (
    page_14_chapter_1, page_15_chapter_2_p1, page_16_chapter_2_p2, page_17_chapter_2_p3, page_18_chapter_2_p4,
    page_19_chapter_3_p1, page_20_chapter_3_p2, page_21_chapter_4_p1, page_22_chapter_4_p2, page_23_chapter_4_p3,
    page_24_chapter_4_p4, page_25_chapter_4_p5
)
from chapters_5_to_8 import (
    page_26_chapter_5_p1, page_27_chapter_5_p2, page_28_chapter_5_p3, page_29_chapter_5_p4,
    page_30_chapter_6_p1, page_31_chapter_6_p2, page_32_chapter_6_p3,
    page_33_chapter_7_p1, page_34_chapter_7_p2,
    page_35_chapter_8_p1, page_36_chapter_8_p2
)
from chapters_9_to_11 import (
    page_37_chapter_9_p1, page_38_chapter_9_p2, page_39_chapter_9_p3, page_40_chapter_9_p4,
    page_41_chapter_10_p1, page_42_chapter_10_p2,
    page_43_chapter_11_p1, page_44_chapter_11_p2, page_45_chapter_11_p3, page_46_chapter_11_p4
)
from chapters_12_to_14 import (
    page_47_chapter_12_p1, page_48_chapter_12_p2, page_49_chapter_12_p3, page_50_chapter_12_p4, page_51_chapter_12_p5,
    page_52_chapter_13_p1, page_53_chapter_13_p2,
    page_54_chapter_14_p1, page_55_chapter_14_p2, page_56_chapter_14_p3,
    page_57_appendix_a
)

PAGE_WIDTH, PAGE_HEIGHT = letter  # 612.0 x 792.0 pt
NAVY = colors.HexColor("#1b365d")
NAVY_LIGHT = colors.HexColor("#2a52be")
TABLE_HEADER_BG = colors.HexColor("#1b365d")
TABLE_BORDER = colors.HexColor("#b0bec5")
TEXT_DARK = colors.HexColor("#212529")
MUTED_GRAY = colors.HexColor("#555555")

LOGO_PATH = "mdu_logo.png"
CERTIFICATE_PATH = "bluestock_certificate.jpg"

class TrainingReportCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pages = []

    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        page_count = len(self.pages)
        for state in self.pages:
            self.__dict__.update(state)
            self.draw_decorations(page_count)
            super().showPage()
        super().save()

    def draw_decorations(self, total_pages):
        p = self._pageNumber
        if 6 <= p <= 56:
            self.saveState()
            self.setFont("Times-Roman", 10)
            self.setFillColor(colors.HexColor("#222222"))
            self.drawString(54, 755, "Autonomous AI Coding Agent")
            
            self.setStrokeColor(colors.HexColor("#333333"))
            self.setLineWidth(0.6)
            self.line(54, 748, 558, 748)
            
            # Bottom centered page number (matching sample)
            self.setFont("Times-Roman", 10)
            self.drawCentredString(306, 32, str(p))
            self.restoreState()

def get_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="RepTitle",
        fontName="Times-Bold",
        fontSize=18,
        leading=22,
        textColor=NAVY,
        alignment=1,
        spaceAfter=14
    ))

    styles.add(ParagraphStyle(
        name="RepChapNum",
        fontName="Times-Bold",
        fontSize=18,
        leading=22,
        textColor=TEXT_DARK,
        spaceBefore=4,
        spaceAfter=4,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        name="RepChapTitle",
        fontName="Times-Bold",
        fontSize=20,
        leading=24,
        textColor=TEXT_DARK,
        spaceBefore=4,
        spaceAfter=14,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        name="RepSection",
        fontName="Times-Bold",
        fontSize=13.5,
        leading=17.5,
        textColor=TEXT_DARK,
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        name="RepSubSection",
        fontName="Times-Bold",
        fontSize=11.5,
        leading=15.5,
        textColor=TEXT_DARK,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        name="RepBody",
        fontName="Times-Roman",
        fontSize=11,
        leading=16.5,
        textColor=TEXT_DARK,
        alignment=4,  # Justified
        spaceAfter=8
    ))

    styles.add(ParagraphStyle(
        name="FrontBody",
        fontName="Times-Roman",
        fontSize=11.5,
        leading=18,
        textColor=TEXT_DARK,
        alignment=4,  # Justified
        spaceAfter=13
    ))

    styles.add(ParagraphStyle(
        name="RepBodyLeft",
        fontName="Times-Roman",
        fontSize=11,
        leading=16.5,
        textColor=TEXT_DARK,
        alignment=0,
        spaceAfter=7
    ))

    styles.add(ParagraphStyle(
        name="RepBullet",
        fontName="Times-Roman",
        fontSize=10.5,
        leading=15.5,
        textColor=TEXT_DARK,
        leftIndent=16,
        firstLineIndent=-10,
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="RepNumbered",
        fontName="Times-Roman",
        fontSize=10.5,
        leading=15.5,
        textColor=TEXT_DARK,
        leftIndent=16,
        firstLineIndent=-10,
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="TOCLine",
        fontName="Times-Roman",
        fontSize=10.2,
        leading=14.8,
        textColor=TEXT_DARK,
        spaceAfter=2
    ))

    styles.add(ParagraphStyle(
        name="TOCLineBold",
        fontName="Times-Bold",
        fontSize=10.8,
        leading=15.5,
        textColor=TEXT_DARK,
        spaceBefore=3.5,
        spaceAfter=2
    ))

    styles.add(ParagraphStyle(
        name="RepTableHeader",
        fontName="Times-Bold",
        fontSize=10,
        leading=13.5,
        textColor=TEXT_DARK,
        alignment=0
    ))

    styles.add(ParagraphStyle(
        name="RepTableCell",
        fontName="Times-Roman",
        fontSize=9.8,
        leading=13.5,
        textColor=TEXT_DARK,
        alignment=0
    ))

    styles.add(ParagraphStyle(
        name="RepTableCellBold",
        fontName="Times-Bold",
        fontSize=9.8,
        leading=13.5,
        textColor=TEXT_DARK,
        alignment=0
    ))

    styles.add(ParagraphStyle(
        name="RepCode",
        fontName="Courier",
        fontSize=8.8,
        leading=11.8,
        textColor=colors.HexColor("#1a1a1a")
    ))

    return styles

def code_box(code_text, styles, width=504):
    p = Paragraph(code_text.replace("\n", "<br/>").replace(" ", "&nbsp;"), styles["RepCode"])
    t = Table([[p]], colWidths=[width])
    t.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.8, colors.black),
        ('BACKGROUND', (0,0), (-1,-1), colors.white),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    return t

def page_1_cover(story, styles):
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>UNIVERSITY INSTITUTE OF ENGINEERING & TECHNOLOGY</b>", ParagraphStyle("c1", fontName="Times-Bold", fontSize=14.5, leading=18, alignment=1)))
    story.append(Spacer(1, 3))
    story.append(Paragraph("<b>MAHARSHI DAYANAND UNIVERSITY</b>", ParagraphStyle("c2", fontName="Times-Bold", fontSize=13.5, leading=17, alignment=1)))
    story.append(Spacer(1, 3))
    story.append(Paragraph("<b>ROHTAK</b>", ParagraphStyle("c3", fontName="Times-Bold", fontSize=13, leading=16, alignment=1)))
    story.append(Spacer(1, 22))
    if os.path.exists(LOGO_PATH):
        story.append(Image(LOGO_PATH, width=95, height=95))
    story.append(Spacer(1, 30))
    story.append(Paragraph("<b>PRACTICAL TRAINING REPORT</b>", ParagraphStyle("c4", fontName="Times-Bold", fontSize=16, leading=20, alignment=1)))
    story.append(Spacer(1, 4))
    story.append(Paragraph("ON", ParagraphStyle("c5", fontName="Times-Roman", fontSize=12, leading=16, alignment=1)))
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>AUTONOMOUS AI CODING AGENT</b>", ParagraphStyle("c6", fontName="Times-Bold", fontSize=18, leading=23, alignment=1)))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>A Desktop Application using Python, Gemini 2.5 Flash and Sandboxed Execution</b>", ParagraphStyle("c7", fontName="Times-Bold", fontSize=11.5, leading=15.5, alignment=1)))
    story.append(Spacer(1, 36))
    story.append(Paragraph("SESSION 2026-2027", ParagraphStyle("c8", fontName="Times-Bold", fontSize=12, leading=16, alignment=1)))
    story.append(Spacer(1, 3))
    story.append(Paragraph("7th SEMESTER", ParagraphStyle("c9", fontName="Times-Bold", fontSize=12, leading=16, alignment=1)))
    story.append(Spacer(1, 65))
    
    sub_data = [
        [
            Paragraph("<b><u>SUBMITTED TO</u></b><br/><b>Dr. RAHUL RISHI</b><br/>Professor<br/>Department of Computer Science<br/>and Engineering<br/>UIET, MDU, Rohtak", ParagraphStyle("subto", fontName="Times-Roman", fontSize=10.5, leading=15)),
            Paragraph("<b><u>SUBMITTED BY</u></b><br/><b>DEV KUMAR PAL</b><br/>University Roll No.: 2314092<br/>B.Tech. Computer Science and<br/>Engineering", ParagraphStyle("subby", fontName="Times-Roman", fontSize=10.5, leading=15))
        ]
    ]
    t = Table(sub_data, colWidths=[252, 252])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_2_certificate(story, styles):
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>CERTIFICATE</b>", ParagraphStyle("cert_t", fontName="Times-Bold", fontSize=18, leading=22, alignment=1)))
    story.append(Spacer(1, 24))
    story.append(Paragraph("This is to certify that <b>Dev Kumar Pal (Roll No. 2314092)</b> a student of B.Tech Computer Science and Engineering (7th Semester) at the University Institute of Engineering & Technology, Maharshi Dayanand University, Rohtak, has successfully completed the project titled <b>\"Autonomous AI Coding Agent\"</b> under my supervision and guidance.", styles["FrontBody"]))
    story.append(Paragraph("This project has been carried out in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology during the academic year 2026–2027.", styles["FrontBody"]))
    story.append(Paragraph("The project involves the development of an autonomous AI-driven software development desktop application using Python, Google Gemini 2.5 Flash API with function calling, and secure sandboxed workspace execution. The student has demonstrated a good understanding of artificial intelligence, agentic workflows, systems security, and desktop software architecture.", styles["FrontBody"]))
    story.append(Paragraph("The work done reflects sincerity, dedication, and technical competence. I wish the student success in future endeavors.", styles["FrontBody"]))
    story.append(Paragraph("The student has also successfully completed the internship as a <b>\"Data Analyst Intern\"</b> at <b>Bluestock Fintech</b> under the guidance of <b>Mr. Yash Kale</b>. Certificate No.: <b>BFDA87555</b>. Date: <b>28th JULY 2026</b>.", styles["FrontBody"]))
    story.append(Spacer(1, 55))
    
    sig_data = [
        [
            Paragraph("____________________________<br/><b>Dr. Rahul Rishi</b><br/>Professor<br/>Department of Computer Science and<br/>Engineering<br/>UIET, MDU, Rohtak", ParagraphStyle("s1", fontName="Times-Roman", fontSize=10.5, leading=15)),
            Paragraph("___________________________<br/><b>Head of Department</b><br/>Department of Computer Science<br/>and Engineering<br/>UIET , MDU , Rohtak", ParagraphStyle("s2", fontName="Times-Roman", fontSize=10.5, leading=15))
        ]
    ]
    t = Table(sig_data, colWidths=[252, 252])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_3_declaration(story, styles):
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>DECLARATION</b>", ParagraphStyle("dec_t", fontName="Times-Bold", fontSize=18, leading=22, alignment=1)))
    story.append(Spacer(1, 22))
    story.append(Paragraph("I, <b>Dev Kumar Pal (Roll No. 2314092)</b>, hereby declare that the project report entitled <b>“Autonomous AI Coding Agent”</b>, submitted to the Department of Computer Science and Engineering, University Institute of Engineering & Technology, Maharshi Dayanand University, Rohtak, in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology, is an authentic record of the project work undertaken by me.", styles["FrontBody"]))
    story.append(Paragraph("The project has been developed as an intelligent desktop application using Python, Google Gemini 2.5 Flash, and a secure execution sandbox, implementing autonomous file management, multi-turn reasoning, and sandboxed code execution. The work includes the design, development, and testing of the application, and reflects the concepts learned during my academic program.", styles["FrontBody"]))
    story.append(Paragraph("I further declare that the project work, explanations, diagrams and documentation presented in this report have been prepared by me for this project submission and have not been submitted to any other institution for the award of any other degree or diploma.", styles["FrontBody"]))
    story.append(Paragraph("I also declare that I have successfully completed the internship as a <b>“Data Analyst Intern”</b> at <b>Bluestock Fintech</b> under the guidance of <b>Mr. Yash Kale</b>. The certificate information is as follows:", styles["FrontBody"]))
    story.append(Paragraph("<b>Certificate No.:</b> BFDA87555", styles["RepBullet"]))
    story.append(Paragraph("<b>Date:</b> 28th July 2026", styles["RepBullet"]))
    story.append(Spacer(1, 6))
    story.append(Paragraph("The knowledge gained from this internship has helped me in understanding real-world software engineering, analytical modeling, and enhancing my technical skills.", styles["FrontBody"]))
    story.append(Spacer(1, 45))
    
    decl_sig = [
        [Paragraph("Date: ____________________<br/><br/>Place: ____________________", ParagraphStyle("d1", fontName="Times-Roman", fontSize=11, leading=16)),
         Paragraph("<b>DEV KUMAR PAL</b><br/>B.Tech. (Computer Science and Engineering), 7th Semester<br/>University Roll: 2314092", ParagraphStyle("d2", fontName="Times-Roman", fontSize=11, leading=16, alignment=2))]
    ]
    t = Table(decl_sig, colWidths=[195, 309])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_4_acknowledgement(story, styles):
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>ACKNOWLEDGEMENT</b>", ParagraphStyle("ack_t", fontName="Times-Bold", fontSize=18, leading=22, alignment=1)))
    story.append(Spacer(1, 26))
    story.append(Paragraph("I express my sincere gratitude to the Department of Computer Science and Engineering, University Institute of Engineering & Technology, Maharshi Dayanand University, Rohtak, for providing the academic framework in which this project and report have been undertaken.", styles["FrontBody"]))
    story.append(Paragraph("I am thankful to <b>Dr. Rahul Rishi</b>, Professor, Department of Computer Science, MDU Rohtak, for his guidance and for providing the academic supervision required for the completion of this project report.", styles["FrontBody"]))
    story.append(Paragraph("I would also like to express my gratitude to <b>Bluestock Fintech</b> and <b>Mr. Yash Kale, Project Manager</b>, for providing the “Data Analyst Intern” internship program (28 May 2026 – 28 July 2026), which contributed to my learning and understanding of real-world financial data pipelines, analytical architectures, and backend automation concepts. The certificate was issued on 28th July 2026, with Certificate No. <b>BFDA87555</b>.", styles["FrontBody"]))
    story.append(Paragraph("Finally, I thank everyone who supported me in the development and completion of the <b>“Autonomous AI Coding Agent”</b> project, as well as in the preparation of this report.", styles["FrontBody"]))
    story.append(Spacer(1, 80))
    story.append(Paragraph("<b>DEV KUMAR PAL</b>", ParagraphStyle("ack_sig", fontName="Times-Bold", fontSize=12, leading=16, alignment=2)))
    story.append(PageBreak())

def page_5_abstract(story, styles):
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>ABSTRACT</b>", ParagraphStyle("abs_t", fontName="Times-Bold", fontSize=18, leading=22, alignment=1)))
    story.append(Spacer(1, 16))
    story.append(Paragraph("This practical training report documents the development of an <b>Autonomous AI Coding Agent</b> as part of the Bachelor of Technology programme in Computer Science and Engineering. The project was developed to apply and demonstrate practical concepts of modern artificial intelligence, large language model (LLM) agentic workflows, systems security sandboxing, and desktop software engineering.", styles["FrontBody"]))
    story.append(Paragraph("The Autonomous AI Coding Agent is developed using Python, Google's Gemini 2.5 Flash model, and a responsive cross-platform desktop graphical user interface. The application follows an iterative ReAct (Reason–Act–Observe) paradigm and implements complete file inspection, file editing, and sandboxed Python script execution. Python GenAI SDK is used for LLM orchestration and function declarations, while Python's subprocess and OS modules provide a secured execution boundary.", styles["FrontBody"]))
    story.append(Paragraph("The project provides comprehensive functionality for managing workspace source code, including discovering project hierarchies, retrieving file contents safely with smart character capping, writing modified files, and executing unit tests in an isolated sandbox. The modular architecture separates concerns into Agent Orchestration, Tool Execution Sandbox, and Desktop UI, making the system maintainable, robust, and extensible.", styles["FrontBody"]))
    story.append(Paragraph("The main outcome of the project is a deep practical understanding of how autonomous agents operate with tool-calling schemas, how language models interact with local filesystems without compromising host security, and how to build responsive desktop development tools with live execution telemetry.", styles["FrontBody"]))
    story.append(Paragraph("In addition to the project work, the student successfully completed the “Data Analyst Intern” internship program from <b>Bluestock Fintech</b> under the guidance of Mr. Yash Kale, which supported the development of analytical modeling and professional software development practices. The certificate was issued on 28th July 2026, with Certificate No. <b>BFDA87555</b>.", styles["FrontBody"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Keywords:</b> Autonomous AI Coding Agent, Python, Google Gemini 2.5 Flash, Tool Calling, Function Declarations, Subprocess Sandbox, Path Security, ReAct Paradigm, Desktop Application, Data Analytics.", ParagraphStyle("kwd", fontName="Times-Roman", fontSize=10, leading=14.5)))
    story.append(PageBreak())


def page_6_contents_1(story, styles):
    story.append(Paragraph("<b>Contents</b>", ParagraphStyle("toc_h", fontName="Helvetica-Bold", fontSize=18, leading=22, spaceAfter=12)))
    story.append(Spacer(1, 4))
    
    toc = [
        ("<b>1 &nbsp; Introduction</b>", "<b>2</b>", True),
        ("&nbsp;&nbsp;1.1 &nbsp; Project Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "2", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1.1.1 &nbsp; What Problem Does This System Solve? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "2", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1.1.2 &nbsp; Key Characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "2", False),
        ("<b>2 &nbsp; Project Architecture</b>", "<b>4</b>", True),
        ("&nbsp;&nbsp;2.1 &nbsp; ReAct Agent Architecture Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "4", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2.1.1 &nbsp; Agent Interaction Flow Diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "4", False),
        ("&nbsp;&nbsp;2.2 &nbsp; Layered Architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "5", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2.2.1 &nbsp; 1. Presentation Layer (Desktop UI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "5", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2.2.2 &nbsp; 2. Agent Orchestration Layer (ReAct Loop) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "5", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2.2.3 &nbsp; 3. Sandboxed Tool Execution Layer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "6", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2.2.4 &nbsp; Layered Architecture Diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "6", False),
        ("<b>3 &nbsp; Project Structure</b>", "<b>8</b>", True),
        ("&nbsp;&nbsp;3.1 &nbsp; Folder Organization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "8", False),
        ("&nbsp;&nbsp;3.2 &nbsp; Key Package Descriptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "8", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.2.1 &nbsp; Main Controller & Agent Loop . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "8", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.2.2 &nbsp; Prompt Engineering Module . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "8", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.2.3 &nbsp; Function Dispatcher Package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "9", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.2.4 &nbsp; Tool Schema Package . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "9", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3.2.5 &nbsp; Sandbox & Security Utilities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "9", False),
        ("<b>4 &nbsp; Application Flow and Core Agent Tools</b>", "<b>10</b>", True),
        ("&nbsp;&nbsp;4.1 &nbsp; Agent Orchestration - Request Handling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "10", False),
        ("&nbsp;&nbsp;4.2 &nbsp; Tool 1: get_files_info() - Directory Listing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "10", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.2.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "10", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.2.2 &nbsp; Flow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "10", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.2.3 &nbsp; Code Snippet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "10", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.2.4 &nbsp; What User Sees . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
    ]
    for line, page, is_bold in toc:
        p_style = styles["TOCLineBold"] if is_bold else styles["TOCLine"]
        t_row = [[Paragraph(line, p_style), Paragraph(page, p_style)]]
        t = Table(t_row, colWidths=[460, 44])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
            ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ]))
        story.append(t)
    story.append(PageBreak())

def page_7_contents_2(story, styles):
    story.append(Spacer(1, 10))
    toc = [
        ("&nbsp;&nbsp;4.3 &nbsp; Tool 2: get_file_content() - Safe File Reading . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.3.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.3.2 &nbsp; Flow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.3.3 &nbsp; Code Snippet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.3.4 &nbsp; Key Points . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
        ("&nbsp;&nbsp;4.4 &nbsp; Tool 3: write_file() - Automated Workspace Writing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.4.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "11", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.4.2 &nbsp; Important: Path Security Implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "12", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.4.3 &nbsp; Flow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "12", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.4.4 &nbsp; Code Snippet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "12", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.4.5 &nbsp; Security Containment Parameters Explained . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "12", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.4.6 &nbsp; What User Sees . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "13", False),
        ("&nbsp;&nbsp;4.5 &nbsp; Tool 4: run_python_file() - Sandboxed Subprocess Runner . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "13", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.5.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "13", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.5.2 &nbsp; Flow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "13", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.5.3 &nbsp; Code Snippet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "13", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.5.4 &nbsp; Key Points . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "13", False),
        ("&nbsp;&nbsp;4.6 &nbsp; Dispatcher: call_function() - Dynamic Tool Invocation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "14", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.6.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "14", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.6.2 &nbsp; Flow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "14", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.6.3 &nbsp; Code Snippet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "14", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;4.6.4 &nbsp; What User Sees . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "14", False),
        ("<b>5 &nbsp; Service Layer - Agent Core & Function Dispatch</b>", "<b>15</b>", True),
        ("&nbsp;&nbsp;5.1 &nbsp; Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "15", False),
        ("&nbsp;&nbsp;5.2 &nbsp; Tool Dispatcher Architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "15", False),
        ("&nbsp;&nbsp;5.3 &nbsp; Service Methods Explained . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "15", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.3.1 &nbsp; 1. dispatch_tool_call() . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "15", False),
    ]
    for line, page, is_bold in toc:
        p_style = styles["TOCLineBold"] if is_bold else styles["TOCLine"]
        t_row = [[Paragraph(line, p_style), Paragraph(page, p_style)]]
        t = Table(t_row, colWidths=[460, 44])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
            ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ]))
        story.append(t)
    story.append(PageBreak())

def page_8_contents_3(story, styles):
    story.append(Spacer(1, 10))
    toc = [
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.3.2 &nbsp; 2. execute_sandboxed_command() . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "16", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.3.3 &nbsp; 3. format_function_response() . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "16", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.3.4 &nbsp; 4. execute_tool_plan() . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "16", False),
        ("&nbsp;&nbsp;5.4 &nbsp; Service Implementation Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "17", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.4.1 &nbsp; Dependency Management & GenAI Client Injection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "17", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;5.4.2 &nbsp; Why Use a Decoupled Dispatch Layer? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "17", False),
        ("<b>6 &nbsp; Tool & Sandbox Security Layer</b>", "<b>18</b>", True),
        ("&nbsp;&nbsp;6.1 &nbsp; Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "18", False),
        ("&nbsp;&nbsp;6.2 &nbsp; Security Sandbox Interface . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "18", False),
        ("&nbsp;&nbsp;6.3 &nbsp; Subprocess Isolation Implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "18", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;6.3.1 &nbsp; Inherited Security Methods & Guards . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "18", False),
        ("&nbsp;&nbsp;6.4 &nbsp; How Path Boundary Checking Works . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "19", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;6.4.1 &nbsp; Behind the Scenes: os.path.commonpath . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "19", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;6.4.2 &nbsp; Working Directory Injection Parameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "19", False),
        ("&nbsp;&nbsp;6.5 &nbsp; Benefits of Using Strict Sandboxing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "19", False),
        ("&nbsp;&nbsp;6.6 &nbsp; Subprocess Timeouts with Python Subprocess . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "19", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;6.6.1 &nbsp; Timeout Enforcement Example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "19", False),
        ("<b>7 &nbsp; Model & Tool Schema Declarations</b>", "<b>21</b>", True),
        ("&nbsp;&nbsp;7.1 &nbsp; Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "21", False),
        ("&nbsp;&nbsp;7.2 &nbsp; Schema Declaration Structure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "21", False),
        ("&nbsp;&nbsp;7.3 &nbsp; GenAI Schema Properties Explained . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;7.3.1 &nbsp; FunctionDeclaration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;7.3.2 &nbsp; Schema Type . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;7.3.3 &nbsp; Parameter Descriptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;7.3.4 &nbsp; Required Field Constraints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;7.3.5 &nbsp; Tool Declaration Array . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
    ]
    for line, page, is_bold in toc:
        p_style = styles["TOCLineBold"] if is_bold else styles["TOCLine"]
        t_row = [[Paragraph(line, p_style), Paragraph(page, p_style)]]
        t = Table(t_row, colWidths=[460, 44])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
            ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ]))
        story.append(t)
    story.append(PageBreak())

def page_9_contents_4(story, styles):
    story.append(Spacer(1, 10))
    toc = [
        ("&nbsp;&nbsp;7.4 &nbsp; Schema Properties & Type Validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
        ("&nbsp;&nbsp;7.5 &nbsp; Content & FunctionCall Protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "22", False),
        ("<b>8 &nbsp; Exception Handling & Boundary Protection</b>", "<b>24</b>", True),
        ("&nbsp;&nbsp;8.1 &nbsp; Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "24", False),
        ("&nbsp;&nbsp;8.2 &nbsp; PathTraversalSecurityException . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "24", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;8.2.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "24", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;8.2.2 &nbsp; Implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "24", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;8.2.3 &nbsp; When It’s Triggered . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "24", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;8.2.4 &nbsp; Why Use Explicit Security Exceptions? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "25", False),
        ("&nbsp;&nbsp;8.3 &nbsp; Exception Handling Best Practices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "25", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;8.3.1 &nbsp; Try-Except Blocks in Tool Handlers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "25", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;8.3.2 &nbsp; Loop Guard & Maximum Turn Handler . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "25", False),
        ("<b>9 &nbsp; Desktop Graphical User Interface (GUI)</b>", "<b>26</b>", True),
        ("&nbsp;&nbsp;9.1 &nbsp; Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "26", False),
        ("&nbsp;&nbsp;9.2 &nbsp; Component 1: Workspace File Tree Explorer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "26", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.2.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "26", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.2.2 &nbsp; Key Features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "26", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.2.3 &nbsp; Important GUI Widget Properties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "26", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.2.4 &nbsp; Sample Code Structure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "26", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.2.5 &nbsp; How It Works . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "27", False),
        ("&nbsp;&nbsp;9.3 &nbsp; Component 2: Interactive Prompt & Chat Interface . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "27", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.3.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "27", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.3.2 &nbsp; Key Features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "27", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.3.3 &nbsp; Message Flow Attributes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "27", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.3.4 &nbsp; Sample Code Structure - Chat Layout . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "28", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.3.5 &nbsp; Dynamic Message Bubble Handling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "28", False),
        ("&nbsp;&nbsp;9.4 &nbsp; Component 3: Live Subprocess Execution Terminal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "28", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.4.1 &nbsp; Purpose . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "28", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.4.2 &nbsp; Sample Code Structure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "28", False),
    ]
    for line, page, is_bold in toc:
        p_style = styles["TOCLineBold"] if is_bold else styles["TOCLine"]
        t_row = [[Paragraph(line, p_style), Paragraph(page, p_style)]]
        t = Table(t_row, colWidths=[460, 44])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
            ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ]))
        story.append(t)
    story.append(PageBreak())

def page_10_contents_5(story, styles):
    story.append(Spacer(1, 10))
    toc = [
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.4.3 &nbsp; Real-time Streaming Output Architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "29", False),
        ("&nbsp;&nbsp;9.5 &nbsp; Component 4: Visual Code Diff Inspector & Confirmation . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "29", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.5.1 &nbsp; Side-by-Side Unified Diff View . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "29", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;9.5.2 &nbsp; User Approval Modal for Code Edits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "29", False),
        ("<b>10 &nbsp; Application Configuration</b>", "<b>30</b>", True),
        ("&nbsp;&nbsp;10.1 &nbsp; Environment Configuration (.env) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "30", False),
        ("&nbsp;&nbsp;10.2 &nbsp; Configuration Parameters Explained . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "30", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;10.2.1 &nbsp; API Key & Authentication Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "30", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;10.2.2 &nbsp; LLM Model Parameters (gemini-2.5-flash) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "30", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;10.2.3 &nbsp; Working Directory Sandbox Path . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "30", False),
        ("&nbsp;&nbsp;10.3 &nbsp; Dependency Configuration (pyproject.toml) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "30", False),
        ("<b>11 &nbsp; Complete End-to-End Flow</b>", "<b>32</b>", True),
        ("&nbsp;&nbsp;11.1 &nbsp; Scenario: Autonomous Bug Diagnosis & Repair . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "32", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.1 &nbsp; Step 1: User Submits Task Prompt . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "32", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.2 &nbsp; Step 2: Agent Queries Workspace Files . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "32", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.3 &nbsp; Step 3: Tool Lists Directory Tree . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "32", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.4 &nbsp; Step 4: Agent Identifies Source File . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "32", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.5 &nbsp; Step 5: Agent Invokes get_file_content() . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "33", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.6 &nbsp; Step 6: Tool Returns Safe Content Buffer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "33", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.7 &nbsp; Step 7: Agent Analyzes Logic & Syntax . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "33", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.8 &nbsp; Step 8: Agent Writes Corrected Code . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "33", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.9 &nbsp; Step 9: Tool Confirms File Overwrite . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "33", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.10 Step 10: Agent Runs Test Suite . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "34", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.11 Step 11: Subprocess Executes Script . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "34", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.12 Step 12: Subprocess Returns Stdout/Stderr . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "34", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.13 Step 13: Agent Synthesizes Final Solution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "34", False),
        ("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;11.1.14 Step 14: User Receives Verified Result . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "34", False),
        ("&nbsp;&nbsp;11.2 &nbsp; Complete Agent Execution Flow Diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "34", False),
        ("<b>12 &nbsp; Output Screens and User Interface</b>", "<b>36</b>", True),
        ("&nbsp;&nbsp;12.1 &nbsp; Screen 1: Interactive Agent CLI Console . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "36", False),
        ("&nbsp;&nbsp;12.2 &nbsp; Screen 2: Desktop Workspace Tree & Chat UI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .", "37", False),
    ]
    for line, page, is_bold in toc:
        p_style = styles["TOCLineBold"] if is_bold else styles["TOCLine"]
        t_row = [[Paragraph(line, p_style), Paragraph(page, p_style)]]
        t = Table(t_row, colWidths=[460, 44])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
            ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ]))
        story.append(t)
    story.append(PageBreak())

def page_11_list_figures(story, styles):
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>LIST OF FIGURES</b>", ParagraphStyle("lof_t", fontName="Times-Bold", fontSize=18, leading=22, alignment=1, spaceAfter=20)))
    
    fig_data = [
        [Paragraph("<b>Figure No.</b>", styles["RepTableHeader"]), Paragraph("<b>Title</b>", styles["RepTableHeader"]), Paragraph("<b>Page No.</b>", styles["RepTableHeader"])],
        [Paragraph("Figure 2.1", styles["RepTableCellBold"]), Paragraph("ReAct Agent Execution Flow Diagram", styles["RepTableCell"]), Paragraph("4", styles["RepTableCell"])],
        [Paragraph("Figure 2.2", styles["RepTableCellBold"]), Paragraph("Layered Architecture Diagram (Presentation, Agent, Tool Sandbox)", styles["RepTableCell"]), Paragraph("6", styles["RepTableCell"])],
        [Paragraph("Figure 4.1", styles["RepTableCellBold"]), Paragraph("Tool Dispatcher and Execution Boundary Architecture", styles["RepTableCell"]), Paragraph("10", styles["RepTableCell"])],
        [Paragraph("Figure 6.1", styles["RepTableCellBold"]), Paragraph("Subprocess Sandboxing and Boundary Validation Mechanism", styles["RepTableCell"]), Paragraph("18", styles["RepTableCell"])],
        [Paragraph("Figure 9.1", styles["RepTableCellBold"]), Paragraph("System Activity & Multi-Turn Autonomous Reasoning Flow", styles["RepTableCell"]), Paragraph("26", styles["RepTableCell"])],
        [Paragraph("Figure 11.1", styles["RepTableCellBold"]), Paragraph("End-to-End Autonomous Problem Solving & Execution Trace", styles["RepTableCell"]), Paragraph("32", styles["RepTableCell"])],
        [Paragraph("Figure 12.1", styles["RepTableCellBold"]), Paragraph("Interactive Agent Console & Verbose Execution Stream", styles["RepTableCell"]), Paragraph("36", styles["RepTableCell"])],
        [Paragraph("Figure 12.2", styles["RepTableCellBold"]), Paragraph("Desktop Application Interface: Workspace Explorer & Visual Diff", styles["RepTableCell"]), Paragraph("37", styles["RepTableCell"])],
        [Paragraph("Figure 12.3", styles["RepTableCellBold"]), Paragraph("Live Test Execution Stream & Error Diagnosis Telemetry", styles["RepTableCell"]), Paragraph("38", styles["RepTableCell"])],
    ]
    t = Table(fig_data, colWidths=[90, 325, 89])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_12_list_tables(story, styles):
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>LIST OF TABLES</b>", ParagraphStyle("lot_t", fontName="Times-Bold", fontSize=18, leading=22, alignment=1, spaceAfter=16)))
    
    tbl_data = [
        [Paragraph("<b>Table No.</b>", styles["RepTableHeader"]), Paragraph("<b>Title</b>", styles["RepTableHeader"]), Paragraph("<b>Page No.</b>", styles["RepTableHeader"])],
        [Paragraph("Table 1.1", styles["RepTableCellBold"]), Paragraph("Key Features of Autonomous AI Coding Agent", styles["RepTableCell"]), Paragraph("3", styles["RepTableCell"])],
        [Paragraph("Table 1.2", styles["RepTableCellBold"]), Paragraph("Technology Stack Used in Project", styles["RepTableCell"]), Paragraph("4", styles["RepTableCell"])],
        [Paragraph("Table 2.1", styles["RepTableCellBold"]), Paragraph("ReAct Agent Components and Responsibilities", styles["RepTableCell"]), Paragraph("5", styles["RepTableCell"])],
        [Paragraph("Table 2.2", styles["RepTableCellBold"]), Paragraph("Layer Architecture Description", styles["RepTableCell"]), Paragraph("6", styles["RepTableCell"])],
        [Paragraph("Table 3.1", styles["RepTableCellBold"]), Paragraph("Project Folder Structure and Modules", styles["RepTableCell"]), Paragraph("8", styles["RepTableCell"])],
        [Paragraph("Table 3.2", styles["RepTableCellBold"]), Paragraph("Key Classes and Functions Purpose", styles["RepTableCell"]), Paragraph("9", styles["RepTableCell"])],
        [Paragraph("Table 4.1", styles["RepTableCellBold"]), Paragraph("Core Tool Operations and Input Schemas", styles["RepTableCell"]), Paragraph("12", styles["RepTableCell"])],
        [Paragraph("Table 4.2", styles["RepTableCellBold"]), Paragraph("Tool Parameters and Sandbox Constraints", styles["RepTableCell"]), Paragraph("13", styles["RepTableCell"])],
        [Paragraph("Table 5.1", styles["RepTableCellBold"]), Paragraph("Function Dispatcher Mapping and Return Types", styles["RepTableCell"]), Paragraph("20", styles["RepTableCell"])],
        [Paragraph("Table 6.1", styles["RepTableCellBold"]), Paragraph("Sandbox Boundary Validation Checks", styles["RepTableCell"]), Paragraph("26", styles["RepTableCell"])],
        [Paragraph("Table 6.2", styles["RepTableCellBold"]), Paragraph("Path Canonicalization Test Scenarios", styles["RepTableCell"]), Paragraph("28", styles["RepTableCell"])],
        [Paragraph("Table 7.1", styles["RepTableCellBold"]), Paragraph("Test Cases and Expected Execution Results", styles["RepTableCell"]), Paragraph("34", styles["RepTableCell"])],
        [Paragraph("Table 7.2", styles["RepTableCellBold"]), Paragraph("Sample Unit Test Results for Tool Modules", styles["RepTableCell"]), Paragraph("35", styles["RepTableCell"])],
        [Paragraph("Table 8.1", styles["RepTableCellBold"]), Paragraph("Learning Outcomes from the Project", styles["RepTableCell"]), Paragraph("40", styles["RepTableCell"])],
        [Paragraph("Table 8.2", styles["RepTableCellBold"]), Paragraph("Technical Skills Developed During Development", styles["RepTableCell"]), Paragraph("41", styles["RepTableCell"])],
    ]
    t = Table(tbl_data, colWidths=[85, 335, 84])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 7),
        ('RIGHTPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_13_list_abbreviations(story, styles):
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>LIST OF ABBREVIATIONS</b>", ParagraphStyle("loa_t", fontName="Times-Bold", fontSize=18, leading=22, alignment=1, spaceAfter=18)))
    
    abbr_data = [
        [Paragraph("<b>Abbreviation</b>", styles["RepTableHeader"]), Paragraph("<b>Expansion</b>", styles["RepTableHeader"])],
        [Paragraph("AI", styles["RepTableCellBold"]), Paragraph("Artificial Intelligence", styles["RepTableCell"])],
        [Paragraph("LLM", styles["RepTableCellBold"]), Paragraph("Large Language Model", styles["RepTableCell"])],
        [Paragraph("ReAct", styles["RepTableCellBold"]), Paragraph("Reasoning and Acting Paradigm", styles["RepTableCell"])],
        [Paragraph("API", styles["RepTableCellBold"]), Paragraph("Application Programming Interface", styles["RepTableCell"])],
        [Paragraph("SDK", styles["RepTableCellBold"]), Paragraph("Software Development Kit", styles["RepTableCell"])],
        [Paragraph("CLI", styles["RepTableCellBold"]), Paragraph("Command Line Interface", styles["RepTableCell"])],
        [Paragraph("GUI", styles["RepTableCellBold"]), Paragraph("Graphical User Interface", styles["RepTableCell"])],
        [Paragraph("OS", styles["RepTableCellBold"]), Paragraph("Operating System", styles["RepTableCell"])],
        [Paragraph("JSON", styles["RepTableCellBold"]), Paragraph("JavaScript Object Notation", styles["RepTableCell"])],
        [Paragraph("REST", styles["RepTableCellBold"]), Paragraph("Representational State Transfer", styles["RepTableCell"])],
        [Paragraph("AST", styles["RepTableCellBold"]), Paragraph("Abstract Syntax Tree", styles["RepTableCell"])],
        [Paragraph("IDE", styles["RepTableCellBold"]), Paragraph("Integrated Development Environment", styles["RepTableCell"])],
        [Paragraph("CPU", styles["RepTableCellBold"]), Paragraph("Central Processing Unit", styles["RepTableCell"])],
        [Paragraph("RAM", styles["RepTableCellBold"]), Paragraph("Random Access Memory", styles["RepTableCell"])],
        [Paragraph("I/O", styles["RepTableCellBold"]), Paragraph("Input / Output Operations", styles["RepTableCell"])],
        [Paragraph("FS", styles["RepTableCellBold"]), Paragraph("Local File System", styles["RepTableCell"])],
    ]
    t = Table(abbr_data, colWidths=[130, 374])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t)
    story.append(PageBreak())

def build_pdf(filename="Practical_Training_Report_Dev_Kumar_Pal.pdf"):
    styles = get_styles()
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=46,
        bottomMargin=46
    )
    story = []
    
    # Pages 1 to 5: Front matter
    page_1_cover(story, styles)
    page_2_certificate(story, styles)
    page_3_declaration(story, styles)
    page_4_acknowledgement(story, styles)
    page_5_abstract(story, styles)
    
    # Pages 6 to 13: Preliminary pages
    page_6_contents_1(story, styles)
    page_7_contents_2(story, styles)
    page_8_contents_3(story, styles)
    page_9_contents_4(story, styles)
    page_10_contents_5(story, styles)
    page_11_list_figures(story, styles)
    page_12_list_tables(story, styles)
    page_13_list_abbreviations(story, styles)
    
    # Pages 14 to 25: Chapters 1 to 4
    page_14_chapter_1(story, styles)
    page_15_chapter_2_p1(story, styles)
    page_16_chapter_2_p2(story, styles)
    page_17_chapter_2_p3(story, styles)
    page_18_chapter_2_p4(story, styles)
    page_19_chapter_3_p1(story, styles)
    page_20_chapter_3_p2(story, styles)
    page_21_chapter_4_p1(story, styles)
    page_22_chapter_4_p2(story, styles)
    page_23_chapter_4_p3(story, styles)
    page_24_chapter_4_p4(story, styles)
    page_25_chapter_4_p5(story, styles)
    
    # Pages 26 to 36: Chapters 5 to 8
    page_26_chapter_5_p1(story, styles)
    page_27_chapter_5_p2(story, styles)
    page_28_chapter_5_p3(story, styles)
    page_29_chapter_5_p4(story, styles)
    page_30_chapter_6_p1(story, styles)
    page_31_chapter_6_p2(story, styles)
    page_32_chapter_6_p3(story, styles)
    page_33_chapter_7_p1(story, styles)
    page_34_chapter_7_p2(story, styles)
    page_35_chapter_8_p1(story, styles)
    page_36_chapter_8_p2(story, styles)
    
    # Pages 37 to 46: Chapters 9 to 11
    page_37_chapter_9_p1(story, styles)
    page_38_chapter_9_p2(story, styles)
    page_39_chapter_9_p3(story, styles)
    page_40_chapter_9_p4(story, styles)
    page_41_chapter_10_p1(story, styles)
    page_42_chapter_10_p2(story, styles)
    page_43_chapter_11_p1(story, styles)
    page_44_chapter_11_p2(story, styles)
    page_45_chapter_11_p3(story, styles)
    page_46_chapter_11_p4(story, styles)
    
    # Pages 47 to 57: Chapters 12 to 14 + Appendix A
    page_47_chapter_12_p1(story, styles)
    page_48_chapter_12_p2(story, styles)
    page_49_chapter_12_p3(story, styles)
    page_50_chapter_12_p4(story, styles)
    page_51_chapter_12_p5(story, styles)
    page_52_chapter_13_p1(story, styles)
    page_53_chapter_13_p2(story, styles)
    page_54_chapter_14_p1(story, styles)
    page_55_chapter_14_p2(story, styles)
    page_56_chapter_14_p3(story, styles)
    page_57_appendix_a(story, styles)
    
    doc.build(story, canvasmaker=TrainingReportCanvas)
    print(f"Generated {filename} successfully.")

if __name__ == "__main__":
    build_pdf()
