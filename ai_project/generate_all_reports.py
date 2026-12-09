import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

# Dimensions
PAGE_WIDTH, PAGE_HEIGHT = A4  # 595.27 x 841.89 pt
NAVY = colors.HexColor("#1b365d")
NAVY_LIGHT = colors.HexColor("#2a52be")
TABLE_HEADER_BG = colors.HexColor("#1b365d")
TABLE_BORDER = colors.HexColor("#cfd8dc")
TEXT_DARK = colors.HexColor("#212529")
MUTED_GRAY = colors.HexColor("#555555")

LOGO_PATH = "mdu_logo.png"
MIDTERM_CHART_PATH = "midterm_progress_chart.png"
SYNOPSIS_FLOWCHART_PATH = "synopsis_flowchart.png"
SYNOPSIS_GANTT_PATH = "synopsis_gantt.png"

# Custom Canvas for Mid-Term Report (Pages 1 to 8)
class MidTermCanvas(canvas.Canvas):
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
            self.draw_footer(page_count)
            super().showPage()
        super().save()

    def draw_footer(self, total_pages):
        self.saveState()
        self.setFont("Times-Roman", 9)
        self.setFillColor(MUTED_GRAY)
        footer_text = f"Autonomous AI Coding Agent – Mid-Term Report | Page {self._pageNumber}"
        self.drawString(54, 34, footer_text)
        self.restoreState()

# Custom Canvas for Synopsis (Page 1 cover unnumbered, Pages 2-14 numbered Page 1 to Page 13)
class SynopsisCanvas(canvas.Canvas):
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
            self.draw_footer(page_count)
            super().showPage()
        super().save()

    def draw_footer(self, total_pages):
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Times-Roman", 9)
            self.setFillColor(MUTED_GRAY)
            footer_text = f"Autonomous AI Coding Agent – Synopsis | Page {self._pageNumber - 1}"
            self.drawString(54, 34, footer_text)
            self.restoreState()


def get_styles():
    styles = getSampleStyleSheet()
    
    # Custom heading styles
    styles.add(ParagraphStyle(
        name="SectionHeader",
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=18,
        textColor=NAVY,
        spaceAfter=4,
        keepWithNext=True
    ))
    
    styles.add(ParagraphStyle(
        name="SubSectionHeader",
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=14,
        textColor=NAVY,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        name="ReportBody",
        fontName="Times-Roman",
        fontSize=10.5,
        leading=15.5,
        textColor=TEXT_DARK,
        alignment=4,  # Justified
        spaceAfter=8
    ))

    styles.add(ParagraphStyle(
        name="BulletItem",
        fontName="Times-Roman",
        fontSize=10,
        leading=14.5,
        textColor=TEXT_DARK,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="TableHeader",
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=11.5,
        textColor=colors.white,
        alignment=0
    ))

    styles.add(ParagraphStyle(
        name="TableCell",
        fontName="Times-Roman",
        fontSize=8.8,
        leading=11.5,
        textColor=TEXT_DARK,
        alignment=0
    ))

    styles.add(ParagraphStyle(
        name="TableCellBold",
        fontName="Helvetica-Bold",
        fontSize=8.8,
        leading=11.5,
        textColor=TEXT_DARK,
        alignment=0
    ))

    styles.add(ParagraphStyle(
        name="Caption",
        fontName="Times-Italic",
        fontSize=9,
        leading=12,
        textColor=NAVY,
        alignment=1,  # Centered
        spaceBefore=4,
        spaceAfter=4
    ))
    
    return styles

def build_midterm_report(filename):
    styles = get_styles()
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=48,
        bottomMargin=48
    )
    story = []
    
    # ================= PAGE 1: COVER PAGE =================
    story.append(Spacer(1, 25))
    if os.path.exists(LOGO_PATH):
        story.append(Image(LOGO_PATH, width=95, height=95))
    story.append(Spacer(1, 20))
    
    univ_style = ParagraphStyle(
        "CoverUniv",
        fontName="Helvetica-Bold",
        fontSize=17,
        leading=22,
        textColor=NAVY,
        alignment=1
    )
    story.append(Paragraph("University Institute of Engineering and Technology", univ_style))
    story.append(Spacer(1, 5))
    
    mdu_style = ParagraphStyle(
        "CoverMdu",
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=20,
        textColor=NAVY,
        alignment=1
    )
    story.append(Paragraph("Maharshi Dayanand University", mdu_style))
    story.append(Spacer(1, 4))
    
    rhtk_style = ParagraphStyle(
        "CoverRhtk",
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        textColor=NAVY,
        alignment=1
    )
    story.append(Paragraph("Rohtak", rhtk_style))
    story.append(Spacer(1, 100))
    
    rep_style = ParagraphStyle(
        "CoverRep",
        fontName="Helvetica-Bold",
        fontSize=17,
        leading=23,
        textColor=NAVY_LIGHT,
        alignment=1
    )
    story.append(Paragraph("MID-TERM PROJECT REPORT", rep_style))
    story.append(Spacer(1, 8))
    
    sub_style = ParagraphStyle(
        "CoverSub",
        fontName="Helvetica-Bold",
        fontSize=13.5,
        leading=18,
        textColor=NAVY,
        alignment=1
    )
    story.append(Paragraph("Autonomous AI Coding Agent – A Desktop Application", sub_style))
    story.append(Spacer(1, 35))
    
    # Details table
    cover_data = [
        [Paragraph("Submitted by", styles["TableCellBold"]), Paragraph("Dev Kumar Pal (2314092)", styles["TableCell"])],
        [Paragraph("Supervisor", styles["TableCellBold"]), Paragraph("Dr. Kamaldeep, Professor, Dept. of CSE", styles["TableCell"])],
        [Paragraph("Class", styles["TableCellBold"]), Paragraph("B.Tech CSE, 7th Semester", styles["TableCell"])],
        [Paragraph("Project period", styles["TableCellBold"]), Paragraph("3 August 2026 – 18 December 2026 (20 weeks)", styles["TableCell"])],
        [Paragraph("Report status as on", styles["TableCellBold"]), Paragraph("12 October 2026 (Week 11)", styles["TableCell"])],
    ]
    cover_table = Table(cover_data, colWidths=[150, 337])
    cover_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor("#f4f7fb")),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 8.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8.5),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(cover_table)
    story.append(PageBreak())
    
    # ================= PAGE 2: 1. INTRODUCTION =================
    story.append(Paragraph("1. Introduction", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "Modern software development requires developers to handle substantial amounts of boilerplate code, "
        "repetitive file management, syntax debugging, and multi-file code editing. While modern Large Language Models "
        "(LLMs) excel at generating isolated snippets in conversational interfaces, standard chat interfaces cannot "
        "interact directly with the underlying project filesystem, execute newly created code, or autonomously evaluate "
        "test cases. Developers are therefore forced to manually copy, paste, test, and debug code snippets between the browser "
        "and their local IDE, creating significant friction and slowing development velocity.",
        styles["ReportBody"]
    ))
    
    story.append(Paragraph(
        "The Autonomous AI Coding Agent addresses these challenges by transforming a passive language model into an active, "
        "reasoning development assistant. Built on top of Google's state-of-the-art Gemini 2.5 Flash model with native function "
        "calling capabilities, the system implements a cyclic ReAct (Reason–Act–Observe) execution loop. The agent can "
        "autonomously inspect directory hierarchies, read file contents with safe character limits, create and modify project "
        "files, and execute Python scripts in isolated subprocesses to verify outputs and diagnose errors automatically.",
        styles["ReportBody"]
    ))
    
    story.append(Paragraph(
        "The project is currently evolving from a command-line interface (CLI) prototype into a full-fledged cross-platform "
        "Desktop Application. The desktop environment provides an intuitive graphical interface featuring an interactive "
        "prompt console, workspace file tree explorer, real-time tool execution logs, visual code diff inspections, and "
        "configurable sandbox security policies. This transition bridges the gap between raw terminal agent execution and a "
        "developer-friendly desktop workflow suitable for everyday engineering tasks.",
        styles["ReportBody"]
    ))
    
    story.append(Paragraph(
        "This mid-term report summarises the work completed from the beginning of the project on 3 August 2026 up to "
        "12 October 2026 (Week 11), details the functional CLI prototype and security sandbox, highlights current challenges and "
        "mitigations, and presents the phased implementation roadmap for completing the desktop application by 18 December 2026.",
        styles["ReportBody"]
    ))
    story.append(PageBreak())
    
    # ================= PAGE 3: 2. PROGRESS SUMMARY =================
    story.append(Paragraph("2. Progress Summary", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=10))
    
    story.append(Paragraph(
        "Eleven weeks of the 20-week schedule have been reached. Phases 1 to 5 are complete, establishing a fully "
        "operational and verified CLI agent with sandboxed file and execution tools. Phase 6 (Desktop GUI architecture "
        "and UI prototyping) is currently under active development. The overall project is approximately 55% complete "
        "and is progressing strictly according to the planned timeline.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 4))
    
    # Table 1
    t1_title = Paragraph("<b>Table 1: Phase-wise Progress up to 12 October 2026</b>", styles["TableCellBold"])
    story.append(t1_title)
    story.append(Spacer(1, 4))
    
    t1_data = [
        [Paragraph("No.", styles["TableHeader"]), Paragraph("Phase", styles["TableHeader"]), Paragraph("Planned<br/>Weeks", styles["TableHeader"]), Paragraph("Planned Dates", styles["TableHeader"]), Paragraph("Status", styles["TableHeader"])],
        [Paragraph("1", styles["TableCell"]), Paragraph("Requirement analysis & LLM agent research", styles["TableCell"]), Paragraph("Week 1–2", styles["TableCell"]), Paragraph("3 – 14 Aug", styles["TableCell"]), Paragraph("Completed", styles["TableCell"])],
        [Paragraph("2", styles["TableCell"]), Paragraph("Gemini API, function calling & tool design", styles["TableCell"]), Paragraph("Week 3–4", styles["TableCell"]), Paragraph("17 – 28 Aug", styles["TableCell"]), Paragraph("Completed", styles["TableCell"])],
        [Paragraph("3", styles["TableCell"]), Paragraph("System architecture & security sandbox design", styles["TableCell"]), Paragraph("Week 5–6", styles["TableCell"]), Paragraph("31 Aug – 11 Sep", styles["TableCell"]), Paragraph("Completed", styles["TableCell"])],
        [Paragraph("4", styles["TableCell"]), Paragraph("Core workspace tools (FS listing, read, write)", styles["TableCell"]), Paragraph("Week 7–8", styles["TableCell"]), Paragraph("14 – 25 Sep", styles["TableCell"]), Paragraph("Completed", styles["TableCell"])],
        [Paragraph("5", styles["TableCell"]), Paragraph("Subprocess execution sandbox & CLI agent loop", styles["TableCell"]), Paragraph("Week 9–10", styles["TableCell"]), Paragraph("28 Sep – 9 Oct", styles["TableCell"]), Paragraph("Completed", styles["TableCell"])],
        [Paragraph("6", styles["TableCell"]), Paragraph("Desktop UI design & GUI framework setup", styles["TableCell"]), Paragraph("Week 11–13", styles["TableCell"]), Paragraph("12 – 30 Oct", styles["TableCell"]), Paragraph("In progress<br/>(55%)", styles["TableCell"])],
        [Paragraph("7–11", styles["TableCell"]), Paragraph("Remaining phases (interactive chat GUI, terminal viewer, visual diffs, testing, packaging, report)", styles["TableCell"]), Paragraph("Week 14–20", styles["TableCell"]), Paragraph("2 Nov – 18 Dec", styles["TableCell"]), Paragraph("Not started", styles["TableCell"])],
    ]
    t1 = Table(t1_data, colWidths=[32, 210, 60, 95, 90])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t1)
    story.append(Spacer(1, 10))
    
    if os.path.exists(MIDTERM_CHART_PATH):
        story.append(Image(MIDTERM_CHART_PATH, width=485, height=270))
        story.append(Paragraph("<b>Figure 1: Progress Chart as on 12 October 2026</b>", styles["Caption"]))
    
    story.append(PageBreak())
    
    # ================= PAGE 4: 3. WORK COMPLETED =================
    story.append(Paragraph("3. Work Completed", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=8))
    
    story.append(Paragraph("3.1 Requirement Analysis and Topic Study (Week 1–2)", styles["SubSectionHeader"]))
    story.append(Paragraph("■ Finalised the project topic, Autonomous AI Coding Agent – A Desktop Application, and reviewed the scope and architectural plan with supervisor Dr. Kamaldeep, Professor, Dept. of CSE.", styles["BulletItem"]))
    story.append(Paragraph("■ Formulated the functional requirement specifications: autonomous multi-step reasoning, workspace boundary isolation, tool schema calling, multi-file inspection, and automated code testing.", styles["BulletItem"]))
    
    story.append(Paragraph("3.2 LLM Architecture & Tool Calling Design (Week 3–4)", styles["SubSectionHeader"]))
    story.append(Paragraph("■ Researched ReAct prompting patterns, structured function declarations with Google Gemini API (gemini-2.5-flash), and modern desktop application architectures.", styles["BulletItem"]))
    story.append(Paragraph("■ Finalised the core technology stack: Python 3, Google GenAI SDK (google-genai), Python Subprocess Sandbox, python-dotenv, Git/GitHub, and Desktop GUI (PyQt6 / Tkinter).", styles["BulletItem"]))
    
    story.append(Paragraph("3.3 System Architecture and Security Sandboxing (Week 5–6)", styles["SubSectionHeader"]))
    story.append(Paragraph("■ Designed strict path boundary containment to prevent unauthorized path traversal: relative path validation with os.path.commonpath confines all agent actions strictly inside the designated project directory.", styles["BulletItem"]))
    story.append(Paragraph("■ Formulated the iterative ReAct execution loop handling function dispatch, message history appending, and dynamic tool response integration.", styles["BulletItem"]))
    
    story.append(Paragraph("3.4 Project Setup & Core Workspace Tools (Week 7–8)", styles["SubSectionHeader"]))
    story.append(Paragraph("■ Initialized the project repository structure (main.py, prompts.py, call_function.py, functions/, and unit tests) managed with Git version control.", styles["BulletItem"]))
    story.append(Paragraph("■ Built and unit-tested get_files_info (directory listing with size metadata), get_file_content (safe file reader capped at 2,000 characters with truncation alerts), and write_file (automated directory creation and file persistence).", styles["BulletItem"]))
    
    story.append(Paragraph("3.5 Execution Sandbox & CLI Agent Integration (Week 9–10)", styles["SubSectionHeader"]))
    story.append(Paragraph("■ Built run_python_file with subprocess isolation, 30-second execution timeouts, capturing stdout/stderr, and return code validation.", styles["BulletItem"]))
    story.append(Paragraph("■ Integrated the complete multi-turn reasoning engine in main.py supporting up to 20 autonomous turns, verbose telemetry logging, and comprehensive unit test verification (test_get_files_info.py, test_get_file_content.py, test_run_python_file.py, test_write_file.py).", styles["BulletItem"]))
    
    story.append(PageBreak())
    
    # ================= PAGE 5: 4. WORK IN PROGRESS AND REMAINING WORK =================
    story.append(Paragraph("4. Work in Progress and Remaining Work", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=12))
    
    story.append(Paragraph(
        "With the core autonomous agent loop, file manipulation tools, and sandboxed code execution fully verified "
        "via unit testing in the CLI environment, development is now concentrated on transitioning the application "
        "into a responsive, high-performance desktop environment. The active and upcoming tasks of this phase are "
        "outlined below.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 6))
    
    t2_title = Paragraph("<b>Table 2: Pending Tasks of the Desktop Transition and GUI Integration</b>", styles["TableCellBold"])
    story.append(t2_title)
    story.append(Spacer(1, 4))
    
    t2_data = [
        [Paragraph("Task", styles["TableHeader"]), Paragraph("Status", styles["TableHeader"]), Paragraph("Expected Completion", styles["TableHeader"])],
        [Paragraph("Desktop UI layout design (workspace explorer, chat console, code viewer)", styles["TableCell"]), Paragraph("In progress", styles["TableCell"]), Paragraph("16 Oct 2026", styles["TableCell"])],
        [Paragraph("Asynchronous agent execution threading (worker threads for responsive UI)", styles["TableCell"]), Paragraph("To start", styles["TableCell"]), Paragraph("23 Oct 2026", styles["TableCell"])],
        [Paragraph("Visual file tree & interactive code diff viewer component", styles["TableCell"]), Paragraph("To start", styles["TableCell"]), Paragraph("30 Oct 2026", styles["TableCell"])],
        [Paragraph("Interactive user confirmation dialogs for destructive write operations", styles["TableCell"]), Paragraph("To start", styles["TableCell"]), Paragraph("4 Nov 2026", styles["TableCell"])],
        [Paragraph("Internal review of desktop architecture and sandbox security with supervisor", styles["TableCell"]), Paragraph("Planned", styles["TableCell"]), Paragraph("6 Nov 2026", styles["TableCell"])],
    ]
    t2 = Table(t2_data, colWidths=[240, 107, 140])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t2)
    story.append(PageBreak())
    
    # ================= PAGE 6: 5. CHALLENGES FACED AND SOLUTIONS =================
    story.append(Paragraph("5. Challenges Faced and Solutions", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=12))
    
    story.append(Paragraph(
        "Developing an autonomous agent capable of modifying and running local code presented several engineering, "
        "security, and architectural challenges. The key challenges encountered and their respective solutions are "
        "summarized in Table 3.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 6))
    
    t3_title = Paragraph("<b>Table 3: Challenges and Solutions</b>", styles["TableCellBold"])
    story.append(t3_title)
    story.append(Spacer(1, 4))
    
    t3_data = [
        [Paragraph("Challenge", styles["TableHeader"]), Paragraph("Solution", styles["TableHeader"])],
        [
            Paragraph("Ensuring directory sandboxing and preventing unauthorized path traversal", styles["TableCellBold"]),
            Paragraph("Implemented strict path canonicalization using os.path.abspath and os.path.normpath, combined with os.path.commonpath verification to ensure all file read, write, and list operations stay strictly within the designated target project directory.", styles["TableCell"])
        ],
        [
            Paragraph("Preventing infinite loops and runaway tool execution chains", styles["TableCellBold"]),
            Paragraph("Enforced a hard 20-iteration boundary in the agent loop that terminates execution if the model does not produce a final response. Additionally, imposed a strict 30-second timeout on Python subprocess script execution.", styles["TableCell"])
        ],
        [
            Paragraph("Context window exhaustion from large source code files", styles["TableCellBold"]),
            Paragraph("Designed get_file_content to read a maximum of 2,000 characters, appending a clear truncation notice if the file exceeds this threshold. This prevents token explosion while alerting the agent to request targeted inspection if necessary.", styles["TableCell"])
        ],
        [
            Paragraph("Maintaining UI responsiveness during lengthy LLM multi-step tool calls", styles["TableCellBold"]),
            Paragraph("Architected the desktop application using asynchronous worker threads (QThread / threading) to decouple the agent's network calls and subprocess executions from the primary GUI rendering thread.", styles["TableCell"])
        ],
    ]
    t3 = Table(t3_data, colWidths=[167, 320])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t3)
    story.append(PageBreak())
    
    # ================= PAGE 7: 6. PLAN FOR THE NEXT PHASE =================
    story.append(Paragraph("6. Plan for the Next Phase", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "The remaining nine weeks of the project are dedicated to desktop GUI development, user experience refinement, "
        "rigorous end-to-end testing, application packaging, and comprehensive final documentation. The planned milestones "
        "are detailed below:",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("■ <b>Week 11–13 (12 – 30 Oct):</b> Complete the Desktop GUI foundation (PyQt/CustomTkinter), including workspace explorer, multi-turn chat interface, and asynchronous agent worker thread.", styles["BulletItem"]))
    story.append(Paragraph("■ <b>Week 13–15 (26 Oct – 13 Nov):</b> Build interactive desktop features: live execution terminal output stream, visual code diff inspection panel, and user confirmation modals for file changes.", styles["BulletItem"]))
    story.append(Paragraph("■ <b>Week 15–16 (9 – 20 Nov):</b> Implement advanced agent features including token usage tracking, configurable model temperature, multi-workspace switching, and session transcript logging.", styles["BulletItem"]))
    story.append(Paragraph("■ <b>Week 17–18 (23 Nov – 4 Dec):</b> Conduct comprehensive testing across diverse programming tasks, edge cases, error recovery routines, and sandbox security boundary stress testing.", styles["BulletItem"]))
    story.append(Paragraph("■ <b>Week 19 (7 – 11 Dec):</b> Package the desktop application into a standalone cross-platform executable using PyInstaller, update the GitHub repository with releases, and conduct final review with supervisor.", styles["BulletItem"]))
    story.append(Paragraph("■ <b>Week 19–20 (7 – 18 Dec):</b> Final documentation preparation, user guide authoring, and submission of the final project report.", styles["BulletItem"]))
    
    story.append(PageBreak())
    
    # ================= PAGE 8: 7. CONCLUSION =================
    story.append(Paragraph("7. Conclusion", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "The project is on schedule. The planning, system architecture, core workspace tools, and CLI agent loop "
        "are complete and verified through unit tests. The student expects to complete the remaining phases—transitioning "
        "the autonomous agent into a full-fledged, intuitive desktop application—within the 20-week timeline and deliver "
        "a fully working Autonomous AI Coding Agent Desktop Application by 18 December 2026.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 160))
    
    sig_head_style = ParagraphStyle(
        "SigHeadStyle",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=TEXT_DARK
    )
    sig_student_style = ParagraphStyle(
        "SigStudentStyle",
        fontName="Times-Bold",
        fontSize=11.5,
        leading=16,
        textColor=TEXT_DARK
    )
    sig_sup_style = ParagraphStyle(
        "SigSupStyle",
        fontName="Times-Roman",
        fontSize=11,
        leading=15.5,
        textColor=TEXT_DARK
    )
    sig_line_style = ParagraphStyle(
        "SigLineStyle",
        fontName="Times-Roman",
        fontSize=11,
        leading=15.5,
        textColor=TEXT_DARK
    )
    
    sig_data = [
        [Paragraph("Student", sig_head_style), Paragraph("Project Supervisor", sig_head_style)],
        [Spacer(1, 8), Spacer(1, 8)],
        [
            Paragraph("Dev Kumar Pal (2314092)", sig_student_style),
            Paragraph("<b>Dr. Kamaldeep</b><br/>Professor, Dept. of CSE", sig_sup_style)
        ],
        [Spacer(1, 30), Spacer(1, 30)],
        [Paragraph("", sig_line_style), Paragraph("Signature: ____________________", sig_line_style)],
    ]
    sig_table = Table(sig_data, colWidths=[240, 247])
    sig_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(sig_table)
    
    doc.build(story, canvasmaker=MidTermCanvas)
    print(f"Mid-Term Report generated successfully: {filename}")


def build_synopsis(filename):
    styles = get_styles()
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=48,
        bottomMargin=48
    )
    story = []
    
    # ================= PAGE 1: COVER PAGE =================
    story.append(Spacer(1, 25))
    syn_top_style = ParagraphStyle(
        "SynTop",
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=NAVY_LIGHT,
        alignment=1
    )
    story.append(Paragraph("Synopsis", syn_top_style))
    story.append(Paragraph("on", ParagraphStyle("on", fontName="Times-Roman", fontSize=13, leading=17, alignment=1)))
    story.append(Spacer(1, 10))
    
    syn_title_style = ParagraphStyle(
        "SynTitle",
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=24,
        textColor=NAVY,
        alignment=1
    )
    story.append(Paragraph("Autonomous AI Coding Agent", syn_title_style))
    story.append(Paragraph("– A Desktop Application", ParagraphStyle("SynSub", fontName="Helvetica-Bold", fontSize=16, leading=21, textColor=NAVY, alignment=1)))
    story.append(Spacer(1, 26))
    
    part_style = ParagraphStyle(
        "PartStyle",
        fontName="Times-Roman",
        fontSize=10.5,
        leading=15,
        textColor=TEXT_DARK,
        alignment=1
    )
    story.append(Paragraph("Submitted towards partial fulfilment of the requirement for the award of the degree", part_style))
    story.append(Spacer(1, 10))
    
    deg_style = ParagraphStyle(
        "DegStyle",
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        textColor=NAVY,
        alignment=1
    )
    story.append(Paragraph("BACHELOR OF TECHNOLOGY", deg_style))
    story.append(Paragraph("(Computer Science & Engineering)", ParagraphStyle("degsub", fontName="Times-Roman", fontSize=11.5, leading=16, alignment=1)))
    story.append(Spacer(1, 30))
    
    subby_style = ParagraphStyle(
        "SubByStyle",
        fontName="Helvetica-Bold",
        fontSize=11.5,
        leading=16,
        textColor=NAVY_LIGHT,
        alignment=1
    )
    story.append(Paragraph("SUBMITTED BY", subby_style))
    story.append(Paragraph("<b>Dev Kumar Pal</b>", ParagraphStyle("nam", fontName="Helvetica-Bold", fontSize=14, leading=18, alignment=1)))
    story.append(Paragraph("(2314092)", ParagraphStyle("rol", fontName="Helvetica-Bold", fontSize=12, leading=16, alignment=1)))
    story.append(Spacer(1, 26))
    
    sup_style = ParagraphStyle(
        "SupStyle",
        fontName="Times-Roman",
        fontSize=10.5,
        leading=15,
        textColor=TEXT_DARK,
        alignment=1
    )
    story.append(Paragraph("Under the supervision of", sup_style))
    story.append(Paragraph("<b>Dr. Kamaldeep</b>", ParagraphStyle("supnam", fontName="Helvetica-Bold", fontSize=13, leading=17, alignment=1)))
    story.append(Paragraph("Professor", ParagraphStyle("suppos", fontName="Times-Roman", fontSize=11, leading=15, alignment=1)))
    story.append(Paragraph("(Department of Computer Science & Engineering)", ParagraphStyle("supdept", fontName="Times-Roman", fontSize=10.5, leading=15, alignment=1)))
    story.append(Spacer(1, 30))
    
    if os.path.exists(LOGO_PATH):
        story.append(Image(LOGO_PATH, width=88, height=88))
    story.append(Spacer(1, 18))
    
    story.append(Paragraph("University Institute of Engineering and Technology", ParagraphStyle("inst", fontName="Helvetica-Bold", fontSize=14.5, leading=19, textColor=NAVY, alignment=1)))
    story.append(Paragraph("Maharshi Dayanand University", ParagraphStyle("mdu", fontName="Helvetica-Bold", fontSize=13.5, leading=18, textColor=NAVY, alignment=1)))
    story.append(Paragraph("Rohtak", ParagraphStyle("rht", fontName="Helvetica-Bold", fontSize=12.5, leading=17, textColor=NAVY, alignment=1)))
    story.append(Spacer(1, 12))
    story.append(Paragraph("August – December, 2026", ParagraphStyle("dt", fontName="Times-Roman", fontSize=11, leading=15, textColor=NAVY, alignment=1)))
    
    story.append(PageBreak())
    
    # ================= PAGE 2: 1. TITLE =================
    story.append(Paragraph("1. Title", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=12))
    
    story.append(Paragraph(
        "<b>Autonomous AI Coding Agent – A Desktop Application:</b> an autonomous intelligent development assistant and "
        "execution environment for automated software engineering, built with Python, Google Gemini 2.5 Flash API with function "
        "calling, sandboxed workspace tools, and a cross-platform desktop graphical user interface.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 10))
    
    t_glance_title = Paragraph("<b>Table 1: Project at a Glance</b>", styles["TableCellBold"])
    story.append(t_glance_title)
    story.append(Spacer(1, 5))
    
    t_glance_data = [
        [Paragraph("Item", styles["TableHeader"]), Paragraph("Details", styles["TableHeader"])],
        [Paragraph("Project Title", styles["TableCellBold"]), Paragraph("Autonomous AI Coding Agent – A Desktop Application", styles["TableCell"])],
        [Paragraph("Project Type", styles["TableCellBold"]), Paragraph("Desktop Application (AI-Powered Software Development Environment)", styles["TableCell"])],
        [Paragraph("Team Members", styles["TableCellBold"]), Paragraph("Dev Kumar Pal (2314092)", styles["TableCell"])],
        [Paragraph("Supervisor", styles["TableCellBold"]), Paragraph("Dr. Kamaldeep, Professor, Dept. of Computer Science & Engineering", styles["TableCell"])],
        [Paragraph("Class / Semester", styles["TableCellBold"]), Paragraph("B.Tech CSE, 7th Semester, UIET, MDU Rohtak", styles["TableCell"])],
        [Paragraph("Project Duration", styles["TableCellBold"]), Paragraph("20 weeks (3 August 2026 – 18 December 2026)", styles["TableCell"])],
        [Paragraph("Technology Stack", styles["TableCellBold"]), Paragraph("Python 3, Google GenAI SDK (Gemini 2.5 Flash), Subprocess Sandbox, PyQt6 / CustomTkinter, python-dotenv", styles["TableCell"])],
        [Paragraph("Target Environment", styles["TableCellBold"]), Paragraph("Cross-Platform Desktop (Windows / Linux / macOS)", styles["TableCell"])],
        [Paragraph("Source Repository", styles["TableCellBold"]), Paragraph("https://github.com/devkumar2313/autonomous-ai-agent-desktop", styles["TableCell"])],
    ]
    t_glance = Table(t_glance_data, colWidths=[130, 357])
    t_glance.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t_glance)
    story.append(PageBreak())
    
    # ================= PAGE 3: 2. INTRODUCTION =================
    story.append(Paragraph("2. Introduction", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "Software engineering is undergoing a transformative paradigm shift with the rapid rise of Large Language Models (LLMs). "
        "However, despite substantial reasoning capabilities, mainstream developer tools continue to treat language models as "
        "isolated conversational agents. In standard web chatbots or basic code completions, the model lacks direct visibility "
        "into the project's local file tree, cannot inspect multi-file dependencies, cannot write files into the repository, and "
        "has no capability to run the code to verify runtime correctness. Developers are perpetually left with the manual burden "
        "of copying snippets, applying edits, running test commands, and feeding back syntax errors into the model.",
        styles["ReportBody"]
    ))
    
    story.append(Paragraph(
        "The Autonomous AI Coding Agent overcomes this limitation by implementing an agentic architecture based on the "
        "Reason–Act–Observe (ReAct) paradigm. Powered by Google's Gemini 2.5 Flash model and high-speed structured function calling, "
        "the agent is equipped with native tools to inspect directory listings, read file contents, generate and overwrite code, "
        "and run automated Python execution scripts in a controlled subprocess environment. The agent autonomously synthesizes "
        "multi-step plans, executes intermediate actions, analyzes tool outputs, and self-corrects until the objective is accomplished.",
        styles["ReportBody"]
    ))
    
    story.append(Paragraph(
        "To deliver a practical, frictionless developer experience, the project is structured to graduate from a robust CLI tool "
        "into an interactive, full-fledged Desktop Application. The desktop interface combines a workspace file browser, an interactive "
        "conversation panel, a live command execution viewer, and a visual code diff inspector into a cohesive development environment. "
        "By enforcing strict path security sandboxing and deterministic execution limits, the system delivers an intelligent, secure, "
        "and autonomous coding companion for modern software engineers.",
        styles["ReportBody"]
    ))
    story.append(PageBreak())
    
    # ================= PAGE 4: 3. OBJECTIVES =================
    story.append(Paragraph("3. Objectives", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph("The project aims to achieve the following core objectives:", styles["ReportBody"]))
    story.append(Spacer(1, 6))
    
    objs = [
        "<b>1. To develop an autonomous AI coding agent</b> capable of multi-step reasoning, dynamic planning, and self-directed task execution using Google Gemini 2.5 Flash API with native function calling.",
        "<b>2. To implement a secure, sandboxed toolchain</b> that enables the agent to safely list directory structures, read file contents, write project files, and execute Python scripts.",
        "<b>3. To enforce strict path security containment</b> using canonical path resolution to guarantee that the agent cannot traverse outside the designated project workspace or compromise host system files.",
        "<b>4. To transform the CLI prototype into an intuitive Desktop Application</b> featuring a visual workspace file tree, real-time tool execution logs, interactive chat prompt console, and side-by-side code diffs.",
        "<b>5. To handle runtime edge cases and resource boundaries</b> through robust execution timeouts (30-second cap), token-efficient file truncation (2,000-character cap), and loop guards (20-turn limit) to prevent crashes and token exhaustion."
    ]
    for obj in objs:
        story.append(Paragraph(obj, styles["BulletItem"]))
        story.append(Spacer(1, 4))
        
    story.append(PageBreak())
    
    # ================= PAGE 5: 4. SCOPE OF THE PROJECT =================
    story.append(Paragraph("4. Scope of the Project", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "The scope of the Autonomous AI Coding Agent covers the design, security sandboxing, core tool engineering, "
        "and user interface implementation of an intelligent software development assistant. The project includes:",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 4))
    
    scopes = [
        "■ <b>Agent Tool Operations:</b> Directory structure analysis (get_files_info), context-aware file retrieval (get_file_content), automatic code writing (write_file), and Python script execution (run_python_file).",
        "■ <b>Multi-turn Reasoning Loop:</b> Dynamic iterative loop processing tool calls up to 20 turns with automatic termination on final answer synthesis.",
        "■ <b>Sandbox & Path Security:</b> Strict working directory boundary validation utilizing os.path.commonpath and 30-second subprocess timeout protection.",
        "■ <b>Desktop User Interface:</b> A native cross-platform GUI featuring an interactive conversation window, workspace directory navigator, and live execution output terminal.",
        "■ <b>Token & Resource Optimization:</b> Content retrieval truncation with explicit agent markers to preserve LLM context limits."
    ]
    for s in scopes:
        story.append(Paragraph(s, styles["BulletItem"]))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>The limitations and defined boundaries of the project are:</b>", styles["ReportBody"]))
    story.append(Spacer(1, 4))
    
    limits = [
        "■ <b>Language Scope:</b> Execution sandbox is focused primarily on Python environments; compiled languages (C++, Java, Rust) are planned for future versions.",
        "■ <b>Local Deployment:</b> Designed as a single-user desktop workstation application; multi-tenant cloud hosting is outside current scope.",
        "■ <b>API Dependency:</b> Requires an active internet connection and valid Google Gemini API credentials.",
        "■ <b>OS-Level Operations:</b> Privileged administrative commands, system package installations, and system-level root modifications are prohibited by design."
    ]
    for l in limits:
        story.append(Paragraph(l, styles["BulletItem"]))
        
    story.append(PageBreak())
    
    # ================= PAGE 6: 5. LITERATURE REVIEW =================
    story.append(Paragraph("5. Literature Review", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=10))
    
    story.append(Paragraph(
        "Several academic papers, software architecture standards, and agentic AI frameworks guided the conception and "
        "implementation of this project. The key findings and their architectural relevance are summarised below.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 4))
    
    t_lit_title = Paragraph("<b>Table 2: Summary of Reviewed Literature</b>", styles["TableCellBold"])
    story.append(t_lit_title)
    story.append(Spacer(1, 4))
    
    t_lit_data = [
        [Paragraph("Source / Area", styles["TableHeader"]), Paragraph("Key Findings", styles["TableHeader"]), Paragraph("Relevance to the Project", styles["TableHeader"])],
        [
            Paragraph("Yao et al. (2022) – ReAct Paradigm", styles["TableCellBold"]),
            Paragraph("Interleaving reasoning steps and actionable tool calls enables language models to solve complex reasoning and multi-step tasks.", styles["TableCell"]),
            Paragraph("Core foundation for the agent's iterative reasoning and execution loop.", styles["TableCell"])
        ],
        [
            Paragraph("Schick et al. (2023) – Toolformer", styles["TableCellBold"]),
            Paragraph("Language models can learn to call external APIs dynamically to retrieve grounded data and run calculations.", styles["TableCell"]),
            Paragraph("Basis for defining function declaration schemas and parameter mapping.", styles["TableCell"])
        ],
        [
            Paragraph("Vaswani et al. (2017); Google (2024)", styles["TableCellBold"]),
            Paragraph("Transformer architecture and Gemini multi-modal, high-speed large context window models.", styles["TableCell"]),
            Paragraph("Model selection (Gemini 2.5 Flash) for low latency and high tool precision.", styles["TableCell"])
        ],
        [
            Paragraph("Sommer & Peisert (2021) – Sandboxing", styles["TableCellBold"]),
            Paragraph("Isolation techniques and subprocess controls prevent untrusted or generated code from compromising host systems.", styles["TableCell"]),
            Paragraph("Security framework for directory confinement and subprocess timeouts.", styles["TableCell"])
        ],
        [
            Paragraph("Martin (2017); Fowler (2002) – Architecture", styles["TableCellBold"]),
            Paragraph("Separation of concerns between controller, business logic, domain tools, and presentation views.", styles["TableCell"]),
            Paragraph("Layered architecture separating agent loop, tool dispatch, and desktop GUI.", styles["TableCell"])
        ],
        [
            Paragraph("Gamma et al. (1994) – Design Patterns", styles["TableCellBold"]),
            Paragraph("Command and Dispatcher patterns streamline dynamic routing of invoked operations.", styles["TableCell"]),
            Paragraph("Implementation of function_map dispatching Gemini tool calls to Python handlers.", styles["TableCell"])
        ],
    ]
    t_lit = Table(t_lit_data, colWidths=[120, 217, 150])
    t_lit.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t_lit)
    story.append(Spacer(1, 8))
    
    story.append(Paragraph("<b>Identified Gaps</b>", styles["SubSectionHeader"]))
    story.append(Paragraph(
        "Commercial solutions like GitHub Copilot or Cursor are proprietary, subscription-based, and locked into specific "
        "editor ecosystems. Meanwhile, open-source tutorial examples often stop at toy CLI scripts lacking directory confinement, "
        "execution timeouts, robust error recovery, and desktop interfaces. The Autonomous AI Coding Agent bridges these gaps by "
        "delivering a secure, modular, and accessible desktop environment with verified sandboxing and autonomous tool execution.",
        styles["ReportBody"]
    ))
    story.append(PageBreak())
    
    # ================= PAGE 7: 6. PROPOSED SYSTEM / IMPLEMENTATION =================
    story.append(Paragraph("6. Proposed System / Implementation", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=10))
    
    story.append(Paragraph(
        "The proposed system follows a modular three-tier architecture: the Agent Orchestration Engine (Gemini API with ReAct loop), "
        "the Sandboxed Tool Execution Layer (file operations and subprocess runner), and the Desktop Presentation Layer (GUI). "
        "This architectural separation ensures that security policies and tool execution logic remain independent of user interface bindings.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("6.1 Key Features and Functionalities", styles["SubSectionHeader"]))
    t_feat_title = Paragraph("<b>Table 3: Feature-wise Description</b>", styles["TableCellBold"])
    story.append(t_feat_title)
    story.append(Spacer(1, 4))
    
    t_feat_data = [
        [Paragraph("Feature", styles["TableHeader"]), Paragraph("Description", styles["TableHeader"])],
        [Paragraph("Autonomous Agent Loop", styles["TableCellBold"]), Paragraph("Multi-turn reasoning engine using Gemini 2.5 Flash to plan, execute tools, analyze results, and synthesize final solutions within a 20-iteration guard.", styles["TableCell"])],
        [Paragraph("Directory Inspection", styles["TableCellBold"]), Paragraph("Lists files and directories with size attributes relative to the project root, providing structural awareness without full file loading.", styles["TableCell"])],
        [Paragraph("Safe Content Retrieval", styles["TableCellBold"]), Paragraph("Reads file content up to 2,000 characters, automatically applying explicit truncation notices to preserve token limits while signaling truncation.", styles["TableCell"])],
        [Paragraph("Automated File Writer", styles["TableCellBold"]), Paragraph("Safely creates parent directory structures and writes source code to target files within authorized workspace boundaries.", styles["TableCell"])],
        [Paragraph("Subprocess Code Runner", styles["TableCellBold"]), Paragraph("Executes Python scripts in an isolated subprocess with strict 30-second timeouts, capturing stdout, stderr, and exit codes.", styles["TableCell"])],
        [Paragraph("Desktop Application GUI", styles["TableCellBold"]), Paragraph("Interactive desktop interface featuring workspace tree explorer, chat console, live tool invocation monitor, and visual diff viewer.", styles["TableCell"])],
    ]
    t_feat = Table(t_feat_data, colWidths=[140, 347])
    t_feat.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t_feat)
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("6.2 Application Structure", styles["SubSectionHeader"]))
    story.append(Paragraph(
        "The project is structured into cohesive modules: main.py drives the agent conversation lifecycle; prompts.py provides "
        "system role definitions; call_function.py handles dynamic dispatching; functions/ encapsulates tool implementations; "
        "and the GUI module hosts the desktop windows, widgets, and asynchronous worker threads.",
        styles["ReportBody"]
    ))
    
    story.append(Paragraph("6.3 Development Approach", styles["SubSectionHeader"]))
    story.append(Paragraph(
        "Development follows an iterative, test-driven agile engineering methodology: establishing prompt and schema definitions, "
        "building and unit-testing sandboxed tools, validating the CLI agent loop, designing the desktop interface, integrating asynchronous "
        "threading, and packaging the standalone executable.",
        styles["ReportBody"]
    ))
    story.append(PageBreak())
    
    # ================= PAGE 8: 7. TOOLS AND TECHNOLOGIES =================
    story.append(Paragraph("7. Tools and Technologies", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "The project leverages modern open-source Python libraries, state-of-the-art LLM SDKs, and enterprise software engineering "
        "tooling. Table 4 outlines the tools, libraries, and frameworks employed in the development of the system.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 6))
    
    t_tech_title = Paragraph("<b>Table 4: Tools and Technologies Used</b>", styles["TableCellBold"])
    story.append(t_tech_title)
    story.append(Spacer(1, 4))
    
    t_tech_data = [
        [Paragraph("Tool / Technology", styles["TableHeader"]), Paragraph("Purpose", styles["TableHeader"])],
        [Paragraph("Python 3.13+", styles["TableCellBold"]), Paragraph("Core programming language for agent logic, sandbox utilities, and desktop GUI integration.", styles["TableCell"])],
        [Paragraph("Google GenAI SDK (google-genai)", styles["TableCellBold"]), Paragraph("Official client SDK for interfacing with Gemini 2.5 Flash, providing structured function declarations.", styles["TableCell"])],
        [Paragraph("Subprocess & OS Modules", styles["TableCellBold"]), Paragraph("Process isolation, command execution timeouts, path normalization, and secure file I/O operations.", styles["TableCell"])],
        [Paragraph("PyQt6 / CustomTkinter", styles["TableCellBold"]), Paragraph("Desktop graphical user interface framework providing widgets, layouts, and event-driven worker threads.", styles["TableCell"])],
        [Paragraph("python-dotenv", styles["TableCellBold"]), Paragraph("Local environment configuration and secure management of GEMINI_API_KEY credentials.", styles["TableCell"])],
        [Paragraph("Git & GitHub", styles["TableCellBold"]), Paragraph("Version control system and remote repository hosting for source code collaboration and change tracking.", styles["TableCell"])],
        [Paragraph("VS Code / PyCharm", styles["TableCellBold"]), Paragraph("Integrated development environment for source code editing, syntax linting, and interactive debugging.", styles["TableCell"])],
        [Paragraph("PyInstaller", styles["TableCellBold"]), Paragraph("Deployment packaging utility to bundle the Python application into a standalone desktop executable.", styles["TableCell"])],
    ]
    t_tech = Table(t_tech_data, colWidths=[160, 327])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t_tech)
    story.append(PageBreak())
    
    # ================= PAGE 9: FLOWCHART AND GANTT CHART =================
    if os.path.exists(SYNOPSIS_FLOWCHART_PATH):
        story.append(Image(SYNOPSIS_FLOWCHART_PATH, width=485, height=225))
        story.append(Paragraph("<b>Figure 1: Project Flowchart</b>", styles["Caption"]))
        story.append(Spacer(1, 10))
    
    if os.path.exists(SYNOPSIS_GANTT_PATH):
        story.append(Image(SYNOPSIS_GANTT_PATH, width=485, height=250))
        story.append(Paragraph("<b>Figure 2: Gantt Chart of the 20-Week Schedule</b>", styles["Caption"]))
        
    story.append(PageBreak())
    
    # ================= PAGE 10: 8. PROJECT TIMELINE =================
    story.append(Paragraph("8. Project Timeline", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=10))
    
    story.append(Paragraph(
        "The project will be carried out over 20 weeks, starting on 3 August 2026 and ending on 18 December 2026. "
        "The major milestones are listed in Table 5, followed by the project flowchart and Gantt schedule depicted on the preceding page.",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 4))
    
    t_sched_title = Paragraph("<b>Table 5: Project Schedule (20 Weeks)</b>", styles["TableCellBold"])
    story.append(t_sched_title)
    story.append(Spacer(1, 4))
    
    t_sched_data = [
        [Paragraph("No.", styles["TableHeader"]), Paragraph("Phase / Milestone", styles["TableHeader"]), Paragraph("Duration", styles["TableHeader"]), Paragraph("Dates", styles["TableHeader"])],
        [Paragraph("1", styles["TableCell"]), Paragraph("Requirement analysis & agent architecture study", styles["TableCell"]), Paragraph("Week 1–2", styles["TableCell"]), Paragraph("3 Aug – 14 Aug 2026", styles["TableCell"])],
        [Paragraph("2", styles["TableCell"]), Paragraph("Gemini API & function declaration study", styles["TableCell"]), Paragraph("Week 3–4", styles["TableCell"]), Paragraph("17 Aug – 28 Aug 2026", styles["TableCell"])],
        [Paragraph("3", styles["TableCell"]), Paragraph("System & security sandbox design", styles["TableCell"]), Paragraph("Week 5–6", styles["TableCell"]), Paragraph("31 Aug – 11 Sep 2026", styles["TableCell"])],
        [Paragraph("4", styles["TableCell"]), Paragraph("Core workspace tools implementation (FS/IO)", styles["TableCell"]), Paragraph("Week 7–8", styles["TableCell"]), Paragraph("14 Sep – 25 Sep 2026", styles["TableCell"])],
        [Paragraph("5", styles["TableCell"]), Paragraph("Subprocess execution & CLI agent loop", styles["TableCell"]), Paragraph("Week 9–10", styles["TableCell"]), Paragraph("28 Sep – 9 Oct 2026", styles["TableCell"])],
        [Paragraph("6", styles["TableCell"]), Paragraph("Desktop UI design & window architecture", styles["TableCell"]), Paragraph("Week 11–13", styles["TableCell"]), Paragraph("12 Oct – 30 Oct 2026", styles["TableCell"])],
        [Paragraph("7", styles["TableCell"]), Paragraph("Interactive chat & workspace explorer GUI", styles["TableCell"]), Paragraph("Week 13–15", styles["TableCell"]), Paragraph("26 Oct – 13 Nov 2026", styles["TableCell"])],
        [Paragraph("8", styles["TableCell"]), Paragraph("Execution terminal & visual diff viewer", styles["TableCell"]), Paragraph("Week 15–16", styles["TableCell"]), Paragraph("9 Nov – 20 Nov 2026", styles["TableCell"])],
        [Paragraph("9", styles["TableCell"]), Paragraph("Comprehensive testing & security validation", styles["TableCell"]), Paragraph("Week 17–18", styles["TableCell"]), Paragraph("23 Nov – 4 Dec 2026", styles["TableCell"])],
        [Paragraph("10", styles["TableCell"]), Paragraph("Desktop packaging & GitHub release", styles["TableCell"]), Paragraph("Week 19", styles["TableCell"]), Paragraph("7 Dec – 11 Dec 2026", styles["TableCell"])],
        [Paragraph("11", styles["TableCell"]), Paragraph("Final documentation & project report", styles["TableCell"]), Paragraph("Week 19–20", styles["TableCell"]), Paragraph("7 Dec – 18 Dec 2026", styles["TableCell"])],
    ]
    t_sched = Table(t_sched_data, colWidths=[32, 225, 90, 140])
    t_sched.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_BG),
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fbfd")]),
    ]))
    story.append(t_sched)
    story.append(PageBreak())
    
    # ================= PAGE 11: 9. EXPECTED OUTCOME =================
    story.append(Paragraph("9. Expected Outcome", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph("On completion, the project is expected to deliver:", styles["ReportBody"]))
    story.append(Spacer(1, 6))
    
    outcomes = [
        "■ <b>Fully Functional Desktop Application:</b> A standalone, responsive desktop application enabling developers to interact seamlessly with an autonomous AI coding assistant in their local workspace.",
        "■ <b>Autonomous Multi-step Problem Solving:</b> An intelligent reasoning engine capable of decomposing complex software requirements, writing multi-file source code, and executing test suites automatically.",
        "■ <b>Robust Security Sandboxing:</b> Certified path containment and subprocess timeouts preventing accidental deletion, directory traversal, or runaway system processes.",
        "■ <b>Rich Developer User Experience:</b> A modern graphical interface equipped with an interactive chat feed, workspace file tree, real-time command execution output stream, and side-by-side diff viewers.",
        "■ <b>Open & Extensible Codebase:</b> A clean, modular Python codebase with comprehensive unit tests and documentation, hosted publicly on GitHub at https://github.com/devkumar2313/autonomous-ai-agent-desktop."
    ]
    for out in outcomes:
        story.append(Paragraph(out, styles["BulletItem"]))
        story.append(Spacer(1, 3))
        
    story.append(PageBreak())
    
    # ================= PAGE 12: 10. SIGNIFICANCE OF THE PROJECT =================
    story.append(Paragraph("10. Significance of the Project", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "The Autonomous AI Coding Agent demonstrates how autonomous agentic workflows can be packaged into an intuitive "
        "desktop tool to dramatically enhance software development productivity. Its potential impact and applications include:",
        styles["ReportBody"]
    ))
    story.append(Spacer(1, 6))
    
    sigs = [
        "■ <b>Developer Acceleration:</b> Drastically shortens development and debugging cycles by automating repetitive file edits, unit test execution, and error resolution.",
        "■ <b>Secure Agentic Engineering:</b> Provides a clear, practical model for constraining autonomous LLM tool operations within strictly verified file system boundaries.",
        "■ <b>Hands-on Academic & Industry Relevance:</b> Showcases end-to-end integration of cutting-edge LLM function calling, asynchronous GUI architecture, and systems programming.",
        "■ <b>Extensible Architecture:</b> The modular design enables straightforward extension to additional toolsets, such as Git branch management, database migrations, and multi-language compiler runners."
    ]
    for s in sigs:
        story.append(Paragraph(s, styles["BulletItem"]))
        story.append(Spacer(1, 4))
        
    story.append(PageBreak())
    
    # ================= PAGE 13: 11. CONCLUSION =================
    story.append(Paragraph("11. Conclusion", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=14))
    
    story.append(Paragraph(
        "The Autonomous AI Coding Agent addresses an important milestone in modern software engineering: transitioning from "
        "passive code-generating chatbots to proactive, autonomous developer companions. By synergizing Google's Gemini 2.5 Flash "
        "reasoning with sandboxed filesystem tools, subprocess execution safety, and an intuitive desktop GUI, the project delivers "
        "a clean, practical, and extensible development environment.",
        styles["ReportBody"]
    ))
    
    story.append(Paragraph(
        "The proposed 20-week timeline systematically covers every development stage—from foundational requirements and security "
        "sandboxing to desktop GUI engineering, asynchronous threading, testing, and application packaging. The project provides "
        "the student with profound, comprehensive experience in modern artificial intelligence, systems security, and desktop software "
        "engineering.",
        styles["ReportBody"]
    ))
    story.append(PageBreak())
    
    # ================= PAGE 14: 12. REFERENCES =================
    story.append(Paragraph("12. References", styles["SectionHeader"]))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=12))
    
    refs = [
        "1. Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). ReAct: Synergizing reasoning and acting in language models. <i>arXiv preprint arXiv:2210.03629</i>.",
        "2. Schick, T., Dwivedi-Yu, J., Dessì, R., Raileanu, R., Lomeli, M., Zettlemoyer, L., Cancedda, N., & Scialom, T. (2023). Toolformer: Language models can teach themselves to use tools. <i>Advances in Neural Information Processing Systems</i>, 36, 68539–68551.",
        "3. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L., & Polosukhin, I. (2017). Attention is all you need. <i>Advances in Neural Information Processing Systems</i>, 30, 5998–6008.",
        "4. Google DeepMind. (2024). Gemini 1.5 & 2.0: Unlocking multimodal understanding and reasoning across large context windows. <i>Technical Report</i>.",
        "5. Martin, R. C. (2017). <i>Clean Architecture: A Craftsman’s Guide to Software Structure and Design</i>. Prentice Hall.",
        "6. Fowler, M. (2002). <i>Patterns of Enterprise Application Architecture</i>. Addison-Wesley.",
        "7. Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). <i>Design Patterns: Elements of Reusable Object-Oriented Software</i>. Addison-Wesley.",
        "8. Ousterhout, J. (2018). <i>A Philosophy of Software Design</i>. Yaknyam Press.",
        "9. Sommer, P., & Peisert, S. (2021). Secure execution environments and sandboxing for untrusted code execution. <i>IEEE Security & Privacy</i>, 19(4), 45–53.",
        "10. Lutz, M. (2020). <i>Programming Python: Powerful Object-Oriented Programming</i> (5th ed.). O'Reilly Media.",
        "11. Summerfield, M. (2021). <i>Rapid GUI Programming with Python and Qt</i>. Prentice Hall.",
        "12. Sommerville, I. (2016). <i>Software Engineering</i> (10th ed.). Pearson.",
        "13. Bloch, J. (2018). <i>Effective Java</i> (3rd ed.). Addison-Wesley.",
        "14. Google GenAI SDK Documentation. https://github.com/googleapis/python-genai",
        "15. Python Subprocess and Security Documentation. https://docs.python.org/3/library/subprocess.html",
        "16. PyQt6 Application Framework Documentation. https://doc.qt.io/qt-6/",
    ]
    for r in refs:
        story.append(Paragraph(r, ParagraphStyle(
            "RefStyle",
            fontName="Times-Roman",
            fontSize=8.5,
            leading=12.5,
            textColor=TEXT_DARK,
            leftIndent=15,
            firstLineIndent=-15,
            spaceAfter=4.5
        )))
    
    doc.build(story, canvasmaker=SynopsisCanvas)
    print(f"Synopsis generated successfully: {filename}")

if __name__ == "__main__":
    build_midterm_report("Mid_Term_Project_Report_Dev_Kumar_Pal.pdf")
    build_synopsis("Project_Synopsis_Dev_Kumar_Pal.pdf")
