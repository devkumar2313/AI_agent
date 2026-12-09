# Chapters 9 to 11 page generators (Pages 37 to 46) with balanced page distribution
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors

TABLE_BORDER = colors.HexColor("#b0bec5")

def code_box(code_text, styles, width=504):
    p = Paragraph(code_text.replace("\n", "<br/>").replace(" ", "&nbsp;"), styles["RepCode"])
    t = Table([[p]], colWidths=[width])
    t.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.8, colors.black),
        ('BACKGROUND', (0,0), (-1,-1), colors.white),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 7),
        ('RIGHTPADDING', (0,0), (-1,-1), 7),
    ]))
    return t

def page_37_chapter_9_p1(story, styles):
    story.append(Paragraph("<b>Chapter 9</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Desktop Graphical User Interface (GUI)</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>9.1 &nbsp; Overview</b>", styles["RepSection"]))
    story.append(Paragraph("To graduate from a terminal CLI script to an everyday engineering productivity tool, the project incorporates a modern, cross-platform Desktop GUI (built with PyQt6 / CustomTkinter). It allows developers to browse workspace files, inspect diffs, and interact with the agent in real time.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>9.2 &nbsp; Component 1: Workspace File Tree Explorer</b>", styles["RepSection"]))
    story.append(Paragraph("<b>9.2.1 &nbsp; Purpose & Key Features</b>", styles["RepSubSection"]))
    story.append(Paragraph("Provides visual exploration of the sandboxed project directory, highlighting files created or modified by the agent in real time with dynamic badging and instant file selection previews.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>9.2.2 &nbsp; Important GUI Widget Properties</b>", styles["RepSubSection"]))
    prop_data = [
        [Paragraph("<b>Widget / Property</b>", styles["RepTableHeader"]), Paragraph("<b>Purpose</b>", styles["RepTableHeader"])],
        [Paragraph("QTreeView / QFileSystemModel", styles["RepTableCellBold"]), Paragraph("Displays directory tree structure with file icons and metadata", styles["RepTableCell"])],
        [Paragraph("setRootPath(workspace_dir)", styles["RepTableCellBold"]), Paragraph("Locks explorer view strictly to the authorized sandbox directory", styles["RepTableCell"])],
        [Paragraph("onFileSelected(callback)", styles["RepTableCellBold"]), Paragraph("Loads selected file into the side-by-side code inspection viewer", styles["RepTableCell"])],
        [Paragraph("QFileSystemWatcher", styles["RepTableCellBold"]), Paragraph("Monitors disk modifications and updates the tree nodes automatically", styles["RepTableCell"])],
    ]
    t = Table(prop_data, colWidths=[170, 334])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>9.2.3 &nbsp; Real-Time File System Event Watcher</b>", styles["RepSubSection"]))
    story.append(Paragraph("The GUI binds a background <code>QFileSystemWatcher</code> to the workspace root. Whenever <code>write_file()</code> executes, the watcher catches the OS filesystem notification and repaints the tree node within milliseconds without locking the UI event loop.", styles["RepBody"]))
    story.append(PageBreak())

def page_38_chapter_9_p2(story, styles):
    story.append(Paragraph("<b>9.2.4 &nbsp; How Workspace Explorer Operates</b>", styles["RepSubSection"]))
    bullets = [
        "1. <b>Directory Synchronization:</b> When <code>write_file()</code> writes to disk, the file tree detects the change and refreshes the tree node automatically.",
        "2. <b>Visual Badging:</b> Newly created files are badged in green; modified files are marked in amber.",
        "3. <b>Security Boundary Display:</b> Files outside the project directory are omitted, visually reinforcing the containment sandbox.",
    ]
    for b in bullets:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>9.3 &nbsp; Component 2: Interactive Prompt & Chat Interface</b>", styles["RepSection"]))
    story.append(Paragraph("<b>9.3.1 &nbsp; Purpose & Architecture</b>", styles["RepSubSection"]))
    story.append(Paragraph("Enables interactive multi-turn conversations where developers submit coding instructions, view reasoning steps, and observe tool invocation telemetry in real time.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>9.3.2 &nbsp; Message Flow Attributes</b>", styles["RepSubSection"]))
    prop_data = [
        [Paragraph("<b>Role</b>", styles["RepTableHeader"]), Paragraph("<b>Visual Representation</b>", styles["RepTableHeader"])],
        [Paragraph("user", styles["RepTableCellBold"]), Paragraph("Right-aligned dark blue bubble containing developer prompt", styles["RepTableCell"])],
        [Paragraph("model", styles["RepTableCellBold"]), Paragraph("Left-aligned clean white card showing synthesized reasoning", styles["RepTableCell"])],
        [Paragraph("tool", styles["RepTableCellBold"]), Paragraph("Monospace dark-themed badge displaying tool output & returncode", styles["RepTableCell"])],
    ]
    t = Table(prop_data, colWidths=[120, 384])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 9.1: Desktop GUI Theme and Visual Design Tokens</b>", styles["RepSubSection"]))
    tokens = [
        [Paragraph("<b>UI Element</b>", styles["RepTableHeader"]), Paragraph("<b>Color / Styling Token</b>", styles["RepTableHeader"]), Paragraph("<b>Visual Purpose</b>", styles["RepTableHeader"])],
        [Paragraph("User Bubble", styles["RepTableCellBold"]), Paragraph("#1b365d (Navy Blue)", styles["RepTableCell"]), Paragraph("Clear contrast for developer instructions", styles["RepTableCell"])],
        [Paragraph("Agent Card", styles["RepTableCellBold"]), Paragraph("#ffffff / #f8fafc border", styles["RepTableCell"]), Paragraph("High legibility for AI reasoning text", styles["RepTableCell"])],
        [Paragraph("Tool Output", styles["RepTableCellBold"]), Paragraph("#1e293b (Slate Dark)", styles["RepTableCell"]), Paragraph("Monospace terminal feel for tool execution traces", styles["RepTableCell"])],
        [Paragraph("Modified Badge", styles["RepTableCellBold"]), Paragraph("#f59e0b (Amber)", styles["RepTableCell"]), Paragraph("Indicates uncommitted workspace code changes", styles["RepTableCell"])],
    ]
    t_tok = Table(tokens, colWidths=[120, 160, 224])
    t_tok.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_tok)
    story.append(PageBreak())

def page_39_chapter_9_p3(story, styles):
    story.append(Paragraph("<b>9.3.3 &nbsp; Sample Code Structure - Chat Layout</b>", styles["RepSubSection"]))
    code_chat = """class AgentChatWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.history_list = QListWidget()
        self.input_field = QLineEdit()
        self.send_button = QPushButton("Run Agent")
        self.send_button.clicked.connect(self.submit_prompt)
        self.layout.addWidget(self.history_list)
        self.layout.addWidget(self.input_field)
        self.layout.addWidget(self.send_button)"""
    story.append(code_box(code_chat, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>9.4 &nbsp; Component 3: Live Subprocess Execution Terminal</b>", styles["RepSection"]))
    story.append(Paragraph("<b>9.4.1 &nbsp; Purpose & Telemetry Handling</b>", styles["RepSubSection"]))
    story.append(Paragraph("Displays raw stdout, stderr, exit codes, and execution timings in real time whenever <code>run_python_file()</code> executes workspace scripts.", styles["RepBody"]))
    code_term = """class TerminalOutputWidget(QPlainTextEdit):
    def append_output(self, stdout: str, stderr: str, returncode: int):
        self.appendPlainText(f"[EXECUTION REPORT - Code {returncode}]")
        if stdout: self.appendPlainText(f"STDOUT: {stdout}")
        if stderr: self.appendPlainText(f"STDERR: {stderr}")"""
    story.append(code_box(code_term, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 9.2: Subprocess Execution Terminal Visual Telemetry Indicators</b>", styles["RepSubSection"]))
    term_ind = [
        [Paragraph("<b>Telemetry Element</b>", styles["RepTableHeader"]), Paragraph("<b>Visual Indicator</b>", styles["RepTableHeader"]), Paragraph("<b>Information Conveyed</b>", styles["RepTableHeader"])],
        [Paragraph("Command Echo", styles["RepTableCellBold"]), Paragraph("$ python [target_script]", styles["RepTableCell"]), Paragraph("Exact binary and argument string dispatched", styles["RepTableCell"])],
        [Paragraph("Standard Output", styles["RepTableCellBold"]), Paragraph("Green / Light Gray text", styles["RepTableCell"]), Paragraph("Application runtime output and test passes", styles["RepTableCell"])],
        [Paragraph("Standard Error", styles["RepTableCellBold"]), Paragraph("Bright Red text", styles["RepTableCell"]), Paragraph("Traceback dumps, assertion errors, and warnings", styles["RepTableCell"])],
        [Paragraph("Exit Status", styles["RepTableCellBold"]), Paragraph("[EXIT: 0] (Green badge)", styles["RepTableCell"]), Paragraph("Zero exit code signifies clean test completion", styles["RepTableCell"])],
    ]
    t_term = Table(term_ind, colWidths=[120, 160, 224])
    t_term.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_term)
    story.append(PageBreak())

def page_40_chapter_9_p4(story, styles):
    story.append(Paragraph("<b>9.4.2 &nbsp; Real-time Streaming Output Architecture</b>", styles["RepSubSection"]))
    story.append(Paragraph("To ensure the desktop UI remains perfectly responsive and never stutters during LLM network calls or script runs, agent execution runs inside a dedicated background worker thread:", styles["RepBody"]))
    code_thread = """class AgentWorker(QThread):
    step_completed = pyqtSignal(dict)
    finished = pyqtSignal(str)

    def __init__(self, prompt: str):
        super().__init__()
        self.prompt = prompt

    def run(self):
        # Executes iterative ReAct agent loop in background thread
        # Emits step_completed signal after every function call
        # Emits finished signal upon synthesizing final answer"""
    story.append(code_box(code_thread, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>9.5 &nbsp; Component 4: Visual Code Diff Inspector & Confirmation</b>", styles["RepSection"]))
    story.append(Paragraph("<b>9.5.1 &nbsp; Side-by-Side Unified Diff View</b>", styles["RepSubSection"]))
    story.append(Paragraph("When the agent invokes <code>write_file()</code> on existing code, a visual diff inspector highlights insertions in green and deletions in red using Python's <code>difflib.unified_diff</code>.", styles["RepBody"]))
    code_diff_fn = """def compute_diff(original: str, modified: str, filename: str) -> str:
    return "".join(difflib.unified_diff(
        original.splitlines(keepends=True),
        modified.splitlines(keepends=True),
        fromfile=f"a/{filename}", tofile=f"b/{filename}"
    ))"""
    story.append(code_box(code_diff_fn, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 9.3: Diff Modal Controls and Developer Sovereign Actions</b>", styles["RepSubSection"]))
    diff_actions = [
        [Paragraph("<b>Action Button</b>", styles["RepTableHeader"]), Paragraph("<b>Shortcut</b>", styles["RepTableHeader"]), Paragraph("<b>System Behavior</b>", styles["RepTableHeader"])],
        [Paragraph("Approve & Save", styles["RepTableCellBold"]), Paragraph("Ctrl + Enter", styles["RepTableCell"]), Paragraph("Commits agent patch atomically to disk", styles["RepTableCell"])],
        [Paragraph("Reject Changes", styles["RepTableCellBold"]), Paragraph("Escape", styles["RepTableCell"]), Paragraph("Discards proposal, prompts agent to reconsider", styles["RepTableCell"])],
        [Paragraph("Edit Manually", styles["RepTableCellBold"]), Paragraph("Ctrl + E", styles["RepTableCell"]), Paragraph("Opens file in built-in syntax editor for manual tweaks", styles["RepTableCell"])],
    ]
    t_diff = Table(diff_actions, colWidths=[120, 100, 284])
    t_diff.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_diff)
    story.append(PageBreak())

def page_41_chapter_10_p1(story, styles):
    story.append(Paragraph("<b>Chapter 10</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Application Configuration</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>10.1 &nbsp; Environment Configuration (.env)</b>", styles["RepSection"]))
    story.append(Paragraph("The system reads configuration keys and operational settings from a localized <code>.env</code> file managed by the <code>python-dotenv</code> library:", styles["RepBody"]))
    code_env = """# Google Gemini API Key
GEMINI_API_KEY=AIzaSyD-EXAMPLE_KEY_FOR_LOCAL_AGENT

# Agent Configuration Settings
DEFAULT_MODEL=gemini-2.5-flash
MAX_ITERATIONS=20
EXECUTION_TIMEOUT_SECONDS=30
MAX_FILE_CHARS_READ=2000
WORKSPACE_DIRECTORY=./calculator
VERBOSE_LOGGING=true"""
    story.append(code_box(code_env, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>10.2 &nbsp; Configuration Parameters Explained</b>", styles["RepSection"]))
    story.append(Paragraph("<b>10.2.1 &nbsp; API Key & Authentication Setup</b>", styles["RepSubSection"]))
    story.append(Paragraph("The API key is retrieved via <code>os.environ.get(\"GEMINI_API_KEY\")</code>, ensuring that confidential developer credentials are never hard-coded in source files.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 10.1: Configuration Parameters and Operational Impact</b>", styles["RepSubSection"]))
    cfg_table = [
        [Paragraph("<b>Parameter</b>", styles["RepTableHeader"]), Paragraph("<b>Default</b>", styles["RepTableHeader"]), Paragraph("<b>Operational Impact</b>", styles["RepTableHeader"])],
        [Paragraph("DEFAULT_MODEL", styles["RepTableCellBold"]), Paragraph("gemini-2.5-flash", styles["RepTableCell"]), Paragraph("High-speed model optimized for tool calling", styles["RepTableCell"])],
        [Paragraph("MAX_ITERATIONS", styles["RepTableCellBold"]), Paragraph("20", styles["RepTableCell"]), Paragraph("Prevents infinite loops and runaway billing costs", styles["RepTableCell"])],
        [Paragraph("EXECUTION_TIMEOUT", styles["RepTableCellBold"]), Paragraph("30s", styles["RepTableCell"]), Paragraph("Hard cap killing frozen scripts and hung tests", styles["RepTableCell"])],
        [Paragraph("MAX_FILE_CHARS", styles["RepTableCellBold"]), Paragraph("2000", styles["RepTableCell"]), Paragraph("Prevents LLM prompt context window bloat", styles["RepTableCell"])],
    ]
    t_cfg = Table(cfg_table, colWidths=[140, 110, 254])
    t_cfg.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_cfg)
    story.append(PageBreak())

def page_42_chapter_10_p2(story, styles):
    story.append(Paragraph("<b>10.2.2 &nbsp; Working Directory Sandbox Path</b>", styles["RepSubSection"]))
    story.append(Paragraph("The configuration parameter <code>WORKSPACE_DIRECTORY</code> specifies the canonical root folder against which all tool relative paths are evaluated. By default, it points to <code>./calculator</code>, ensuring total isolation from other repositories.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>10.3 &nbsp; Dependency Configuration (pyproject.toml)</b>", styles["RepSection"]))
    story.append(Paragraph("Project dependencies and version constraints are declared in <code>pyproject.toml</code> managed via <code>uv</code> package manager:", styles["RepBody"]))
    code_toml = """[project]
name = "ai-project"
version = "0.1.0"
description = "Autonomous AI Coding Agent Desktop Application"
readme = "README.md"
requires-python = ">=3.13"
dependencies = [
    "cryptography==42.0.8",
    "google-genai==1.12.1",
    "python-dotenv==1.1.0",
]"""
    story.append(code_box(code_toml, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 10.2: Production Dependencies and Security Rationale</b>", styles["RepSubSection"]))
    dep_sec = [
        [Paragraph("<b>Package</b>", styles["RepTableHeader"]), Paragraph("<b>Version</b>", styles["RepTableHeader"]), Paragraph("<b>Security & Architectural Purpose</b>", styles["RepTableHeader"])],
        [Paragraph("google-genai", styles["RepTableCellBold"]), Paragraph("1.12.1", styles["RepTableCell"]), Paragraph("Official SDK providing native function declarations and ReAct loop", styles["RepTableCell"])],
        [Paragraph("python-dotenv", styles["RepTableCellBold"]), Paragraph("1.1.0", styles["RepTableCell"]), Paragraph("Loads secrets from local .env away from Git version control", styles["RepTableCell"])],
        [Paragraph("cryptography", styles["RepTableCellBold"]), Paragraph("42.0.8", styles["RepTableCell"]), Paragraph("Secures sensitive credential storage and session integrity", styles["RepTableCell"])],
    ]
    t_dep = Table(dep_sec, colWidths=[120, 80, 304])
    t_dep.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_dep)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>10.3.1 &nbsp; Fast Virtual Environment Management with uv</b>", styles["RepSubSection"]))
    story.append(Paragraph("The project leverages Astral's <code>uv</code> package manager to create instant virtual environments and install locked dependencies in sub-second time, ensuring reproducible local development across Windows and Linux workstations.", styles["RepBody"]))
    story.append(PageBreak())

def page_43_chapter_11_p1(story, styles):
    story.append(Paragraph("<b>Chapter 11</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Complete End-to-End Flow</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>11.1 &nbsp; Scenario: Autonomous Bug Diagnosis & Repair</b>", styles["RepSection"]))
    story.append(Paragraph("To demonstrate the autonomous capabilities of the agent, consider a real-world scenario where a developer prompts the system to fix a failing unit test inside the <code>calculator</code> repository.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>11.1.1 &nbsp; Step 1: User Submits Task Prompt</b>", styles["RepSubSection"]))
    story.append(Paragraph("Developer inputs: <code>\"Fix the broken addition method in calculator/main.py and verify all unit tests pass.\"</code>", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.2 &nbsp; Step 2: Agent Queries Workspace Files</b>", styles["RepSubSection"]))
    story.append(Paragraph("The agent initiates planning and calls <code>get_files_info(directory=\".\")</code> to explore available files.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.3 &nbsp; Step 3: Tool Lists Directory Tree</b>", styles["RepSubSection"]))
    story.append(Paragraph("Tool returns directory listing: <code>main.py</code>, <code>tests.py</code>, <code>README.md</code> with sizes.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.4 &nbsp; Step 4: Agent Identifies Source File</b>", styles["RepSubSection"]))
    story.append(Paragraph("Agent observes that <code>tests.py</code> and <code>main.py</code> exist and decides to inspect both.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.5 &nbsp; Step 5: Agent Invokes get_file_content()</b>", styles["RepSubSection"]))
    story.append(Paragraph("Agent calls <code>get_file_content(file_path=\"tests.py\")</code> to understand expected test behavior.", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 11.1: Multi-Turn Execution Sequence Trace (Steps 1–5)</b>", styles["RepSubSection"]))
    t11_1 = [
        [Paragraph("<b>Step</b>", styles["RepTableHeader"]), Paragraph("<b>Target Tool</b>", styles["RepTableHeader"]), Paragraph("<b>Input Parameters</b>", styles["RepTableHeader"]), Paragraph("<b>Observed Outcome</b>", styles["RepTableHeader"])],
        [Paragraph("Step 1", styles["RepTableCellBold"]), Paragraph("Agent Init", styles["RepTableCell"]), Paragraph("Prompt string", styles["RepTableCell"]), Paragraph("ReAct loop initialized", styles["RepTableCell"])],
        [Paragraph("Step 2", styles["RepTableCellBold"]), Paragraph("get_files_info", styles["RepTableCell"]), Paragraph("directory='.'", styles["RepTableCell"]), Paragraph("Found main.py, tests.py", styles["RepTableCell"])],
        [Paragraph("Step 5", styles["RepTableCellBold"]), Paragraph("get_file_content", styles["RepTableCell"]), Paragraph("file_path='tests.py'", styles["RepTableCell"]), Paragraph("Discovered test_addition expectation", styles["RepTableCell"])],
    ]
    t = Table(t11_1, colWidths=[60, 110, 140, 194])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>11.1.5.1 &nbsp; Context Buffer Evolution</b>", styles["RepSubSection"]))
    story.append(Paragraph("Each completed step appends its input arguments and returned output parts directly into the agent's history buffer, giving the model full situational awareness for the subsequent diagnosis.", styles["RepBody"]))
    story.append(PageBreak())

def page_44_chapter_11_p2(story, styles):
    story.append(Paragraph("<b>11.1.6 &nbsp; Step 6: Tool Returns Safe Content Buffer</b>", styles["RepSubSection"]))
    story.append(Paragraph("Tool safely returns the content of <code>tests.py</code> revealing a failing assertion on <code>add(2, 2) == 4</code>.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.7 &nbsp; Step 7: Agent Analyzes Logic & Syntax</b>", styles["RepSubSection"]))
    story.append(Paragraph("Agent calls <code>get_file_content(file_path=\"main.py\")</code>, observing that the addition function mistakenly performs subtraction: <code>return a - b</code>.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.8 &nbsp; Step 8: Agent Writes Corrected Code</b>", styles["RepSubSection"]))
    story.append(Paragraph("Agent formulates a function call to <code>write_file(file_path=\"main.py\", content=\"def add(a, b):\\n    return a + b\")</code>.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.9 &nbsp; Step 9: Tool Confirms File Overwrite</b>", styles["RepSubSection"]))
    story.append(Paragraph("Tool writes the updated code to disk and responds: <code>Successfully wrote to 'main.py' (34 characters written)</code>.", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Code Modification Contrast in calculator/main.py:</b>", styles["RepSubSection"]))
    code_contrast = """# --- Original Defective Code (calculator/main.py) ---
def add(a: float, b: float) -> float:
    return a - b  # [DEFECT: Subtraction operator used instead of addition]

# --- Patched Code Written by Agent via write_file() ---
def add(a: float, b: float) -> float:
    return a + b  # [CORRECTED: Patched with addition operator]"""
    story.append(code_box(code_contrast, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Interactive Step Telemetry:</b>", styles["RepSubSection"]))
    trace_snippet = """[AGENT REASONING]
Observed defect in main.py: subtraction operator used instead of addition.
Calling write_file("main.py", ...) to apply fix.
Next step: execute tests.py via run_python_file() to verify resolution."""
    story.append(code_box(trace_snippet, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 11.2: Code Modification and File State Tracking</b>", styles["RepSubSection"]))
    mod_track = [
        [Paragraph("<b>File Modified</b>", styles["RepTableHeader"]), Paragraph("<b>Operation</b>", styles["RepTableHeader"]), Paragraph("<b>Verification Method</b>", styles["RepTableHeader"])],
        [Paragraph("calculator/main.py", styles["RepTableCellBold"]), Paragraph("Full replacement (34 bytes)", styles["RepTableCell"]), Paragraph("Subprocess execution via run_python_file", styles["RepTableCell"])],
    ]
    t_mod = Table(mod_track, colWidths=[140, 160, 204])
    t_mod.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_mod)
    story.append(PageBreak())

def page_45_chapter_11_p3(story, styles):
    story.append(Paragraph("<b>11.1.10 &nbsp; Step 10: Agent Runs Test Suite</b>", styles["RepSubSection"]))
    story.append(Paragraph("To verify its fix, the agent invokes <code>run_python_file(file_path=\"tests.py\")</code>.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.11 &nbsp; Step 11: Subprocess Executes Script</b>", styles["RepSubSection"]))
    story.append(Paragraph("The tool spawns an isolated Python process in <code>./calculator</code> with timeout=30.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.12 &nbsp; Step 12: Subprocess Returns Stdout/Stderr</b>", styles["RepSubSection"]))
    story.append(Paragraph("Process finishes with exit code 0 and output: <code>STDOUT: All 4 unit tests passed successfully!\\nSTDERR: \\nEXIT: 0</code>.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.13 &nbsp; Step 13: Agent Synthesizes Final Solution</b>", styles["RepSubSection"]))
    story.append(Paragraph("With verified test results in context, the agent halts tool invocation and generates a concise natural language summary.", styles["RepBodyLeft"]))
    story.append(Paragraph("<b>11.1.14 &nbsp; Step 14: User Receives Verified Result</b>", styles["RepSubSection"]))
    story.append(Paragraph("Developer sees the final response: <i>\"I have fixed the broken addition method in calculator/main.py and verified that all unit tests pass with exit code 0.\"</i>", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Subprocess Verification Output:</b>", styles["RepSubSection"]))
    out_box = """STDOUT: test_addition (tests.TestCalculator.test_addition) ... ok
        test_subtraction (tests.TestCalculator.test_subtraction) ... ok
        test_multiplication (tests.TestCalculator.test_multiplication) ... ok
        test_division (tests.TestCalculator.test_division) ... ok
STDERR: 
EXIT: 0 (Ran 4 tests in 0.003s - OK)"""
    story.append(code_box(out_box, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 11.3: Subprocess Test Verification Metrics</b>", styles["RepSubSection"]))
    test_metrics = [
        [Paragraph("<b>Metric</b>", styles["RepTableHeader"]), Paragraph("<b>Value</b>", styles["RepTableHeader"]), Paragraph("<b>Validation Status</b>", styles["RepTableHeader"])],
        [Paragraph("Tests Run", styles["RepTableCellBold"]), Paragraph("4 Unit Tests", styles["RepTableCell"]), Paragraph("100% Executed", styles["RepTableCell"])],
        [Paragraph("Failures / Errors", styles["RepTableCellBold"]), Paragraph("0 / 0", styles["RepTableCell"]), Paragraph("Zero defects detected", styles["RepTableCell"])],
        [Paragraph("Exit Code", styles["RepTableCellBold"]), Paragraph("0", styles["RepTableCell"]), Paragraph("Verified Success", styles["RepTableCell"])],
    ]
    t_test = Table(test_metrics, colWidths=[130, 160, 214])
    t_test.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_test)
    story.append(PageBreak())

def page_46_chapter_11_p4(story, styles):
    story.append(Paragraph("<b>11.2 &nbsp; Complete Agent Execution Flow Diagram</b>", styles["RepSection"]))
    story.append(Paragraph("Figure 11.2 illustrates the complete end-to-end multi-turn interaction cycle:", styles["RepBody"]))
    story.append(Spacer(1, 4))
    full_flow = """DEVELOPER (Submit Instruction)
       │
       ▼
[main.py / Desktop App]
Initialize Prompt & Conversation History Buffer
       │
       ▼
[Google Gemini 2.5 Flash]
Synthesizes Plan & Returns FunctionCall: get_files_info(".")
       │
       ▼
[call_function.py]
Routes to get_files_info() with Sandbox Validation
       │
       ▼
[Tool Execution]
Scans directory & Returns formatted file tree
       │
       ▼
[Agent Analysis]
Reads main.py & tests.py -> Discovers defect
       │
       ▼
[write_file()]
Writes patched code to disk
       │
       ▼
[run_python_file()]
Spawns subprocess python tests.py -> Exit Code 0
       │
       ▼
[Google Gemini 2.5 Flash]
Evaluates exit code 0 & Generates Final Confirmation
       │
       ▼
DEVELOPER RECEIVES VERIFIED RESOLUTION"""
    story.append(code_box(full_flow, styles, width=504))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Figure 11.2: End-to-End Autonomous Problem Solving & Execution Trace</b>", ParagraphStyle("fig11", fontName="Times-Italic", fontSize=9, alignment=1)))
    story.append(Spacer(1, 4))
    story.append(Paragraph("This complete cycle proves that the Autonomous AI Coding Agent functions as a closed-loop engineering system: from instruction ingestion, through iterative hypothesis and tool testing, to verified software delivery.", styles["RepBody"]))
    story.append(PageBreak())
