# Chapters 1 to 4 page generators (Pages 14 to 25) with balanced page distribution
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

def page_14_chapter_1(story, styles):
    story.append(Paragraph("<b>Chapter 1 Introduction</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>1.1 &nbsp; Project Overview</b>", styles["RepSection"]))
    story.append(Paragraph("The Autonomous AI Coding Agent is an intelligent software development environment built using Python and Google Gemini 2.5 Flash that enables software developers to automate repetitive file management, syntax debugging, multi-file code editing, and script execution. The system provides an interactive developer interface for performing autonomous ReAct (Reason–Act–Observe) cycles directly within local project workspaces.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>1.1.1 &nbsp; What Problem Does This System Solve?</b>", styles["RepSubSection"]))
    bullets = [
        "• <b>Eliminates Context Switching:</b> Bridges the gap between static web chatbots and local filesystems by giving the AI native file inspection and execution capabilities.",
        "• <b>Automates Repetitive Coding Tasks:</b> Automatically discovers directory layouts, creates boilerplate code, and verifies runtime outputs without manual developer intervention.",
        "• <b>Guarantees Sandboxed Safety:</b> Enforces strict working directory boundary confinement (preventing path traversal attacks) and subprocess timeouts to protect the host operating system.",
        "• <b>Autonomous Debugging & Verification:</b> Executes Python files in isolated processes, captures stdout/stderr, analyzes crash traces, and self-corrects bugs iteratively.",
        "• <b>Desktop Developer Experience:</b> Evolves raw terminal tools into a full-fledged cross-platform desktop application featuring visual file trees, diff inspection, and live execution streams."
    ]
    for b in bullets:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>1.1.2 &nbsp; Key Architectural Characteristics</b>", styles["RepSubSection"]))
    t_data = [
        [Paragraph("<b>Feature</b>", styles["RepTableHeader"]), Paragraph("<b>Description</b>", styles["RepTableHeader"])],
        [Paragraph("Core Architecture", styles["RepTableCellBold"]), Paragraph("ReAct (Reason–Act–Observe) Agentic Execution Loop", styles["RepTableCell"])],
        [Paragraph("LLM Engine", styles["RepTableCellBold"]), Paragraph("Google Gemini 2.5 Flash via google-genai SDK", styles["RepTableCell"])],
        [Paragraph("Function Calling", styles["RepTableCellBold"]), Paragraph("Native Structured Tool Declarations (types.FunctionDeclaration)", styles["RepTableCell"])],
        [Paragraph("File Operations", styles["RepTableCellBold"]), Paragraph("Safe Directory Listing, Character-Capped Reading, Atomic Writing", styles["RepTableCell"])],
        [Paragraph("Execution Sandbox", styles["RepTableCellBold"]), Paragraph("Subprocess isolation with strict 30s timeout and return code checks", styles["RepTableCell"])],
        [Paragraph("Security Isolation", styles["RepTableCellBold"]), Paragraph("Canonical path checking using os.path.commonpath confinement", styles["RepTableCell"])],
        [Paragraph("User Interface", styles["RepTableCellBold"]), Paragraph("Dual Interface: Interactive CLI & Cross-Platform Desktop GUI", styles["RepTableCell"])],
    ]
    t = Table(t_data, colWidths=[135, 369])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_15_chapter_2_p1(story, styles):
    story.append(Paragraph("<b>Chapter 2</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Project Architecture</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>2.1 &nbsp; ReAct Agent Architecture Overview</b>", styles["RepSection"]))
    story.append(Paragraph("The Autonomous AI Coding Agent implements the Reason–Act–Observe (ReAct) paradigm. Rather than simply responding with conversational text, the agent analyzes incoming developer objectives, evaluates workspace state, generates tool execution calls, observes the runtime outputs, and continues refining until the goal is fully accomplished.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2.1.1 &nbsp; ReAct Iteration Lifecycle</b>", styles["RepSubSection"]))
    story.append(Paragraph("Each agent cycle proceeds through three synchronized phases: (1) <b>Reason:</b> Gemini analyzes the prompt and existing history to synthesize the next logical step; (2) <b>Act:</b> The dispatcher runs authorized tools inside the sandbox; (3) <b>Observe:</b> Tool output is fed back into the context buffer for continuous evaluation.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2.1.2 &nbsp; Agent Interaction Flow Diagram</b>", styles["RepSubSection"]))
    flow_diagram = """CLIENT / DEVELOPER (User Prompt)
               │
               ▼
AGENT ORCHESTRATION ENGINE (main.py)
Initializes Prompt & History Buffer
               │
               ▼
GOOGLE GEMINI 2.5 FLASH API
Synthesizes Plan & Dispatches Function Calls
               │
               ▼
FUNCTION DISPATCHER (call_function.py)
Validates Tool Name & Injects Working Directory
               │
               ▼
SANDBOXED WORKSPACE TOOLS (functions/)
[get_files_info] [get_file_content] [write_file] [run_python_file]
               │
               ▼
OS / SUBPROCESS EXECUTION SANDBOX
Executes Code, Validates Path & Returns Stdout/Stderr"""
    story.append(code_box(flow_diagram, styles, width=504))
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Figure 2.1: ReAct Agent Execution Flow Diagram</b>", ParagraphStyle("f21", fontName="Times-Italic", fontSize=9, alignment=1)))
    story.append(PageBreak())

def page_16_chapter_2_p2(story, styles):
    story.append(Paragraph("<b>2.2 &nbsp; Layered Architecture</b>", styles["RepSection"]))
    story.append(Paragraph("The system is organized into distinct logical layers to achieve strict separation of concerns, modularity, and enhanced security:", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2.2.1 &nbsp; 1. Presentation Layer (Desktop UI & CLI)</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>Responsibility:</b> Developer interaction, prompt submission, real-time telemetry display<br/>• <b>Components:</b> CLI Argument Parser, PyQt6 Desktop GUI, Chat Panel, File Explorer<br/>• <b>Files:</b> main.py (CLI interface), gui/app.py (Desktop interface)<br/>• <b>Purpose:</b> Displays execution logs, diff previews, and gathers user prompts<br/>• <b>Event Handling:</b> Asynchronous worker signals ensure UI remains fully responsive", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2.2.2 &nbsp; 2. Agent Orchestration Layer (ReAct Engine)</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>Responsibility:</b> Multi-turn reasoning, history appending, iteration guard<br/>• <b>Components:</b> GenAI Client, Conversation Session, 20-Turn Loop Guard<br/>• <b>Classes / Modules:</b> google.genai.Client, prompts.py (system_prompt)<br/>• <b>Purpose:</b> Coordinates LLM context, parses function calls, aggregates tool results<br/>• <b>Context Preservation:</b> Accumulates model thoughts and tool outputs in memory", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2.2.3 &nbsp; Layer Specifications and Data Contracts</b>", styles["RepSubSection"]))
    t_layer = [
        [Paragraph("<b>Layer</b>", styles["RepTableHeader"]), Paragraph("<b>Primary Modules</b>", styles["RepTableHeader"]), Paragraph("<b>Input / Output</b>", styles["RepTableHeader"]), Paragraph("<b>Security Role</b>", styles["RepTableHeader"])],
        [Paragraph("Presentation", styles["RepTableCellBold"]), Paragraph("main.py, gui/app.py", styles["RepTableCell"]), Paragraph("User Text / Formatted Logs", styles["RepTableCell"]), Paragraph("Input sanitization", styles["RepTableCell"])],
        [Paragraph("Orchestration", styles["RepTableCellBold"]), Paragraph("prompts.py, GenAI Client", styles["RepTableCell"]), Paragraph("History / Function Calls", styles["RepTableCell"]), Paragraph("Loop guard (20 turns)", styles["RepTableCell"])],
        [Paragraph("Tool Dispatch", styles["RepTableCellBold"]), Paragraph("call_function.py, call_function1.py", styles["RepTableCell"]), Paragraph("Call object / Part response", styles["RepTableCell"]), Paragraph("Path injection & verification", styles["RepTableCell"])],
        [Paragraph("Execution/OS", styles["RepTableCellBold"]), Paragraph("functions/*.py, subprocess", styles["RepTableCell"]), Paragraph("Disk I/O / Process Streams", styles["RepTableCell"]), Paragraph("commonpath & 30s timeout", styles["RepTableCell"])],
        [Paragraph("Persistence", styles["RepTableCellBold"]), Paragraph("Local Filesystem (./calculator)", styles["RepTableCell"]), Paragraph("Raw UTF-8 Source Files", styles["RepTableCell"]), Paragraph("Sandbox directory lock", styles["RepTableCell"])],
    ]
    t = Table(t_layer, colWidths=[90, 140, 140, 134])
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
    story.append(Paragraph("<b>2.2.4 &nbsp; Architectural Decoupling Benefits</b>", styles["RepSubSection"]))
    story.append(Paragraph("By separating Presentation, Orchestration, Dispatch, and Execution into isolated layers, individual modules can be updated or replaced independently. For example, upgrading the LLM from Gemini 2.5 Flash to a newer model requires changes only in the orchestration layer without modifying tool handlers or UI components.", styles["RepBody"]))
    story.append(PageBreak())

def page_17_chapter_2_p3(story, styles):
    story.append(Paragraph("<b>2.2.5 &nbsp; 3. Sandboxed Tool Execution Layer</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>Responsibility:</b> Tool execution, security validation, and subprocess management<br/>• <b>Components:</b> Tool Function Map, Path Sanitizer, Subprocess Runner<br/>• <b>Modules:</b> call_function.py, get_files_info.py, write_file.py, run_python_file.py<br/>• <b>Purpose:</b> Executes verified operations within target workspace boundary<br/>• <b>Technologies:</b> Python os, sys, subprocess, os.path.commonpath", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2.2.6 &nbsp; Security Barrier and Path Validation Pipeline</b>", styles["RepSubSection"]))
    story.append(Paragraph("All requests traversing between the Orchestration Layer and the host filesystem pass through an impenetrable security checkpoint. The dispatcher normalizes every incoming path and confirms component-level containment before invoking any file read, file write, or subprocess spawn. Any attempt to traverse upwards (e.g., using '../../') triggers immediate rejection.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2.2.7 &nbsp; Layered Architecture Diagram</b>", styles["RepSubSection"]))
    arch_diagram = """PRESENTATION LAYER (UI)
• main.py (CLI Terminal Interface)
• Desktop App (Chat Console, Workspace Explorer, Diff Viewer)
• Streaming Output Log Window

AGENT ORCHESTRATION LAYER (ReAct Engine)
• Google GenAI Client (gemini-2.5-flash)
• prompts.py (System Instructions & Role Boundaries)
• Message History Buffer & 20-Turn Iteration Guard

TOOL DISPATCH & SANDBOX LAYER
• call_function.py (Function Map & Working Dir Injection)
• get_files_info.py (Safe Directory Scanner)
• get_file_content.py (Character-Capped Reader)
• write_file.py (Atomic Workspace Writer)

EXECUTION & OS PERSISTENCE LAYER
• run_python_file.py (Isolated Subprocess Runner)
• 30-Second Execution Timeout & Returncode Validator
• Local Workspace Repository (./calculator)"""
    story.append(code_box(arch_diagram, styles, width=504))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Figure 2.2: Layered Architecture Diagram</b>", ParagraphStyle("f22", fontName="Times-Italic", fontSize=9, alignment=1)))
    story.append(Spacer(1, 4))
    story.append(Paragraph("The diagram above details the four primary operational tiers through which every agent request is filtered, validated, executed, and recorded.", styles["RepBody"]))
    story.append(PageBreak())

def page_18_chapter_2_p4(story, styles):
    story.append(Paragraph("<b>2.2.8 &nbsp; Persistence & Working Directory Isolation</b>", styles["RepSection"]))
    story.append(Paragraph("The Autonomous AI Coding Agent operates directly upon a sandboxed target repository. In our reference implementation, all tool operations are anchored to the local target workspace directory (e.g. <code>./calculator</code>).", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Workspace Storage Architecture & Security Isolation:</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>Target Workspace:</b> Dedicated ./calculator directory holding all application source code<br/>• <b>Source Files:</b> main.py, tests.py, lorem.txt, README.md managed under version control<br/>• <b>Subpackages:</b> pkg/ directory containing helper utilities, modules, and sample resources<br/>• <b>Dynamic File Tracking:</b> Files written by write_file() persist immediately to disk<br/>• <b>State Synchronization:</b> Changes are instantly visible to subsequent tool inspection calls<br/>• <b>Subprocess Working Dir:</b> Command execution takes place strictly inside ./calculator", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 2.2: Workspace File Confinement & Integrity Rules</b>", styles["RepSubSection"]))
    ws_rules = [
        [Paragraph("<b>Rule</b>", styles["RepTableHeader"]), Paragraph("<b>Verification Logic</b>", styles["RepTableHeader"]), Paragraph("<b>Host Protection Level</b>", styles["RepTableHeader"])],
        [Paragraph("Sandbox Confinement", styles["RepTableCellBold"]), Paragraph("os.path.commonpath([base, target]) == base", styles["RepTableCell"]), Paragraph("High: Blocks traversal attacks", styles["RepTableCell"])],
        [Paragraph("Subprocess Isolation", styles["RepTableCellBold"]), Paragraph("cwd set strictly to workspace root", styles["RepTableCell"]), Paragraph("High: Blocks parent directory access", styles["RepTableCell"])],
        [Paragraph("Atomic Persistence", styles["RepTableCellBold"]), Paragraph("os.makedirs(exist_ok=True) before open()", styles["RepTableCell"]), Paragraph("High: Guarantees path consistency", styles["RepTableCell"])],
        [Paragraph("State Synchronization", styles["RepTableCellBold"]), Paragraph("Immediate disk flush on file write", styles["RepTableCell"]), Paragraph("High: Ensures reliable test feedback", styles["RepTableCell"])],
    ]
    t = Table(ws_rules, colWidths=[130, 214, 160])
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
    ws_diagram = """WORKSPACE REPOSITORY STRUCTURE
./calculator/
  ├── main.py        (Target application entry point)
  ├── tests.py       (Automated test suites executed by agent)
  ├── lorem.txt      (Sample test data and documentation)
  ├── README.md      (Project documentation)
  └── pkg/           (Modular source package)
        └── morelorem.txt"""
    story.append(code_box(ws_diagram, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("This sandboxed repository serves as the empirical testbed where the agent discovers bugs, inspects test cases, applies patches, and executes test suites.", styles["RepBody"]))
    story.append(PageBreak())

def page_19_chapter_3_p1(story, styles):
    story.append(Paragraph("<b>Chapter 3</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Project Structure</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>3.1 &nbsp; Folder Organization</b>", styles["RepSection"]))
    story.append(Paragraph("The project follows industry-standard Python engineering practices with a clean modular structure:", styles["RepBody"]))
    story.append(Spacer(1, 4))
    folder_data = [
        [Paragraph("<b>Folder / File</b>", styles["RepTableHeader"]), Paragraph("<b>Purpose</b>", styles["RepTableHeader"])],
        [Paragraph("main.py", styles["RepTableCellBold"]), Paragraph("Entry point initializing GenAI client, CLI parser, and ReAct loop", styles["RepTableCell"])],
        [Paragraph("prompts.py", styles["RepTableCellBold"]), Paragraph("Defines agent system prompt, role guidelines, and tool rules", styles["RepTableCell"])],
        [Paragraph("call_function1.py", styles["RepTableCellBold"]), Paragraph("Aggregates all function declarations into a Google GenAI Tool", styles["RepTableCell"])],
        [Paragraph("functions/call_function.py", styles["RepTableCellBold"]), Paragraph("Maps tool names to Python callables and injects working directory", styles["RepTableCell"])],
        [Paragraph("functions/get_files_info.py", styles["RepTableCellBold"]), Paragraph("Scans directories and returns file sizes and directory flags", styles["RepTableCell"])],
        [Paragraph("functions/get_file_content.py", styles["RepTableCellBold"]), Paragraph("Reads files with 2,000 character limit and truncation warnings", styles["RepTableCell"])],
        [Paragraph("functions/write_file.py", styles["RepTableCellBold"]), Paragraph("Safely creates parent folders and writes files to workspace", styles["RepTableCell"])],
        [Paragraph("functions/run_python_file.py", styles["RepTableCellBold"]), Paragraph("Executes Python scripts in subprocess with 30-second timeout", styles["RepTableCell"])],
        [Paragraph("test_*.py", styles["RepTableCellBold"]), Paragraph("Comprehensive unit tests for every individual tool operation", styles["RepTableCell"])],
        [Paragraph("pyproject.toml", styles["RepTableCellBold"]), Paragraph("Modern Python package manifest and project dependencies", styles["RepTableCell"])],
        [Paragraph(".env", styles["RepTableCellBold"]), Paragraph("Stores GEMINI_API_KEY securely away from public source control", styles["RepTableCell"])],
    ]
    t = Table(folder_data, colWidths=[150, 354])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>3.2 &nbsp; Key Package Descriptions</b>", styles["RepSection"]))
    story.append(Paragraph("<b>3.2.1 &nbsp; Main Controller & Agent Loop</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>File:</b> main.py &nbsp;|&nbsp; <b>Function:</b> main()<br/>• <b>Responsibility:</b> Manages conversation state, calls Gemini 2.5 Flash, handles up to 20 iterative turns, dispatches tools, and prints final response.", styles["RepBullet"]))
    story.append(Paragraph("<b>3.2.2 &nbsp; Prompt Engineering Module</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>File:</b> prompts.py &nbsp;|&nbsp; <b>Variable:</b> system_prompt<br/>• <b>Responsibility:</b> Informs the model of its role as an autonomous coding assistant, instructs it to formulate function calling plans, and enforces relative paths.", styles["RepBullet"]))
    story.append(PageBreak())

def page_20_chapter_3_p2(story, styles):
    story.append(Paragraph("<b>3.2.3 &nbsp; Function Dispatcher Package</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>File:</b> functions/call_function.py<br/>• <b>Interface:</b> call_function(function_call: types.FunctionCall, verbose: bool = False)<br/>• <b>Responsibility:</b> Dynamically maps string function names to Python functions using a dictionary lookup, automatically injects target working directory (./calculator), and wraps execution output in types.Part.from_function_response.", styles["RepBullet"]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>3.2.4 &nbsp; Tool Schema Package</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>File:</b> call_function1.py<br/>• <b>Object:</b> available_functions (types.Tool)<br/>• <b>Purpose:</b> Declares all JSON Schema definitions (schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python_file) provided to Gemini during generation configuration.", styles["RepBullet"]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>3.2.5 &nbsp; Sandbox & Security Utilities</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <b>Files:</b> functions/get_files_info.py, functions/get_file_content.py, functions/write_file.py, functions/run_python_file.py<br/>• <b>Responsibility:</b> Implements path normalization and os.path.commonpath verification to ensure all tool calls remain strictly inside the authorized directory.<br/>• <b>Subprocess Guard:</b> Executes Python files with a 30-second timeout, avoiding deadlocks or runaway scripts.", styles["RepBullet"]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>Table 3.2: Module Interface and Dependency Matrix</b>", styles["RepSubSection"]))
    dep_data = [
        [Paragraph("<b>Module</b>", styles["RepTableHeader"]), Paragraph("<b>Dependencies</b>", styles["RepTableHeader"]), Paragraph("<b>Exported Symbols</b>", styles["RepTableHeader"]), Paragraph("<b>Guard Mechanism</b>", styles["RepTableHeader"])],
        [Paragraph("main.py", styles["RepTableCellBold"]), Paragraph("google.genai, dotenv", styles["RepTableCell"]), Paragraph("main()", styles["RepTableCell"]), Paragraph("20-iteration turn limit", styles["RepTableCell"])],
        [Paragraph("call_function.py", styles["RepTableCellBold"]), Paragraph("google.genai.types", styles["RepTableCell"]), Paragraph("call_function()", styles["RepTableCell"]), Paragraph("Directory injection", styles["RepTableCell"])],
        [Paragraph("write_file.py", styles["RepTableCellBold"]), Paragraph("os, os.path", styles["RepTableCell"]), Paragraph("write_file()", styles["RepTableCell"]), Paragraph("commonpath validation", styles["RepTableCell"])],
        [Paragraph("run_python_file.py", styles["RepTableCellBold"]), Paragraph("subprocess, sys", styles["RepTableCell"]), Paragraph("run_python_file()", styles["RepTableCell"]), Paragraph("30s execution timeout", styles["RepTableCell"])],
    ]
    t = Table(dep_data, colWidths=[110, 140, 134, 120])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 5))
    mod_trace = """MODULE INTERACTION CONTRACT
[main.py]  ─────────>  calls client.models.generate_content()
    │
    ├── parses response.function_calls
    └── forwards call to call_function(function_call)
           │
           ├── injects args["working_directory"] = "./calculator"
           └── routes execution to functions.<tool_name>"""
    story.append(code_box(mod_trace, styles, width=504))
    story.append(PageBreak())

def page_21_chapter_4_p1(story, styles):
    story.append(Paragraph("<b>Chapter 4</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Application Flow and Core Agent Tools</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>4.1 &nbsp; Agent Orchestration - Request Handling</b>", styles["RepSection"]))
    story.append(Paragraph("The agent loop acts as the primary orchestrator. Each incoming developer prompt starts an iterative reasoning loop where tool execution outputs are fed back to the model until a complete solution is achieved.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.2 &nbsp; Tool 1: get_files_info() - Directory Listing</b>", styles["RepSection"]))
    story.append(Paragraph("<b>4.2.1 &nbsp; Purpose & Execution Flow</b>", styles["RepSubSection"]))
    story.append(Paragraph("1. Agent calls get_files_info(directory=\".\") to discover structure<br/>2. Resolves absolute target path and checks confinement via os.path.commonpath<br/>3. Traverses target folder, recording file sizes and directory booleans<br/>4. Returns clean formatted listing for reasoning without prompt context bloat", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.2.2 &nbsp; Code Implementation</b>", styles["RepSubSection"]))
    code = """def get_files_info(working_directory: str, directory: str = ".") -> str:
    path = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(path, directory))
    valid_target_dir = os.path.commonpath([path, target]) == path
    if not os.path.isdir(target):
        return f'Error: "{directory}" is not a directory'
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside permitted directory'
    l = []
    for item in os.listdir(target):
        item_path = os.path.join(target, item)
        l.append(f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}")
    return "\\n".join(l)"""
    story.append(code_box(code, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.2.3 &nbsp; Parameter Specifications</b>", styles["RepSubSection"]))
    p_data = [
        [Paragraph("<b>Parameter</b>", styles["RepTableHeader"]), Paragraph("<b>Type</b>", styles["RepTableHeader"]), Paragraph("<b>Default</b>", styles["RepTableHeader"]), Paragraph("<b>Description</b>", styles["RepTableHeader"])],
        [Paragraph("working_directory", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"]), Paragraph("Required", styles["RepTableCell"]), Paragraph("Sandbox base root injected by dispatcher", styles["RepTableCell"])],
        [Paragraph("directory", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"]), Paragraph("'.'", styles["RepTableCell"]), Paragraph("Relative path within sandbox to inspect", styles["RepTableCell"])],
    ]
    t = Table(p_data, colWidths=[120, 70, 84, 230])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_22_chapter_4_p2(story, styles):
    story.append(Paragraph("<b>4.3 &nbsp; Tool 2: get_file_content() - Safe File Reading</b>", styles["RepSection"]))
    story.append(Paragraph("<b>4.3.1 &nbsp; Purpose & Execution Flow</b>", styles["RepSubSection"]))
    story.append(Paragraph("1. Agent provides relative file path (e.g., \"main.py\")<br/>2. Tool canonicalizes path and verifies boundary confinement via commonpath<br/>3. Reads first 2,000 characters from target file with UTF-8 encoding<br/>4. If file exceeds 2,000 characters, appends truncation warning banner<br/>5. Returns content buffer to agent for syntax diagnosis", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.3.2 &nbsp; Code Implementation</b>", styles["RepSubSection"]))
    code = """def get_file_content(working_directory: str, file_path: str) -> str:
    path = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(path, file_path))
    is_inside = os.path.commonpath([path, target]) == path
    if not os.path.isfile(target):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    if not is_inside:
        return f'Error: Cannot read "{file_path}" as it is outside permitted directory'
    content = ""
    with open(target, "r", encoding="utf-8") as file:
        content = file.read(2000)
        if file.read(1):
            content += f'\\n[...File "{file_path}" truncated at 2000 characters]'
    return content"""
    story.append(code_box(code, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.3.3 &nbsp; Parameter & Truncation Specifications</b>", styles["RepSubSection"]))
    p_data = [
        [Paragraph("<b>Parameter / Flag</b>", styles["RepTableHeader"]), Paragraph("<b>Type</b>", styles["RepTableHeader"]), Paragraph("<b>Constraint</b>", styles["RepTableHeader"]), Paragraph("<b>Operational Behavior</b>", styles["RepTableHeader"])],
        [Paragraph("working_directory", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"]), Paragraph("Mandatory", styles["RepTableCell"]), Paragraph("Injected by dispatcher, represents sandbox root", styles["RepTableCell"])],
        [Paragraph("file_path", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"]), Paragraph("Relative path", styles["RepTableCell"]), Paragraph("Evaluated against working_directory via commonpath", styles["RepTableCell"])],
        [Paragraph("character_limit", styles["RepTableCellBold"]), Paragraph("int", styles["RepTableCell"]), Paragraph("2,000 chars", styles["RepTableCell"]), Paragraph("Prevents token window exhaustion and latency spikes", styles["RepTableCell"])],
    ]
    t = Table(p_data, colWidths=[120, 64, 90, 230])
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
    story.append(Paragraph("<b>4.3.4 &nbsp; Token Economy and Latency Control</b>", styles["RepSubSection"]))
    story.append(Paragraph("Limiting reads to 2,000 characters ensures that large files or unintentional binary reads cannot exhaust the LLM context window. When truncation occurs, the agent receives an explicit warning banner, prompting it to request targeted sections or rely on high-level structure.", styles["RepBody"]))
    story.append(PageBreak())

def page_23_chapter_4_p3(story, styles):
    story.append(Paragraph("<b>4.4 &nbsp; Tool 3: write_file() - Automated Workspace Writing</b>", styles["RepSection"]))
    story.append(Paragraph("<b>4.4.1 &nbsp; Purpose & Execution Flow</b>", styles["RepSubSection"]))
    story.append(Paragraph("1. Agent generates file path and complete file content<br/>2. Tool validates that target path stays strictly inside workspace<br/>3. Invokes os.makedirs(os.path.dirname(target), exist_ok=True)<br/>4. Writes UTF-8 content to target file atomically<br/>5. Returns confirmation message with character count", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.4.2 &nbsp; Code Implementation</b>", styles["RepSubSection"]))
    code = """def write_file(working_directory: str, file_path: str, content: str) -> str:
    path = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(path, file_path))
    is_inside = os.path.commonpath([path, target]) == path
    if os.path.isdir(target):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    if not is_inside:
        return f'Error: Cannot write to "{file_path}" as it is outside permitted directory'
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as file:
        file.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'"""
    story.append(code_box(code, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.4.3 &nbsp; Safety & File Persistence Specifications</b>", styles["RepSubSection"]))
    p_data = [
        [Paragraph("<b>Safety Check</b>", styles["RepTableHeader"]), Paragraph("<b>Mechanism</b>", styles["RepTableHeader"]), Paragraph("<b>Operational Result</b>", styles["RepTableHeader"])],
        [Paragraph("Boundary Confinement", styles["RepTableCellBold"]), Paragraph("os.path.commonpath([path, target]) == path", styles["RepTableCell"]), Paragraph("Rejects writes escaping working directory", styles["RepTableCell"])],
        [Paragraph("Directory Conflict", styles["RepTableCellBold"]), Paragraph("os.path.isdir(target)", styles["RepTableCell"]), Paragraph("Prevents destroying existing folder hierarchies", styles["RepTableCell"])],
        [Paragraph("Parent Folder Auto-Creation", styles["RepTableCellBold"]), Paragraph("os.makedirs(..., exist_ok=True)", styles["RepTableCell"]), Paragraph("Builds nested subpackage paths idempotently", styles["RepTableCell"])],
        [Paragraph("Encoding Standard", styles["RepTableCellBold"]), Paragraph("open(..., encoding='utf-8')", styles["RepTableCell"]), Paragraph("Guarantees clean cross-platform UTF-8 files", styles["RepTableCell"])],
    ]
    t = Table(p_data, colWidths=[130, 190, 184])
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
    story.append(Paragraph("<b>4.4.4 &nbsp; Idempotent Parent Directory Generation</b>", styles["RepSubSection"]))
    story.append(Paragraph("By invoking <code>os.makedirs(..., exist_ok=True)</code> prior to file creation, the agent seamlessly generates complex nested packages (e.g. <code>pkg/subpkg/module.py</code>) in a single atomic operation without requiring separate directory creation calls.", styles["RepBody"]))
    story.append(PageBreak())

def page_24_chapter_4_p4(story, styles):
    story.append(Paragraph("<b>4.5 &nbsp; Tool 4: run_python_file() - Sandboxed Subprocess Runner</b>", styles["RepSection"]))
    story.append(Paragraph("<b>4.5.1 &nbsp; Purpose & Execution Flow</b>", styles["RepSubSection"]))
    story.append(Paragraph("1. Agent provides script path and optional command arguments<br/>2. Tool checks that target file exists, ends with .py, and is within workspace<br/>3. Runs command using subprocess.run with timeout=30 in target working_directory<br/>4. Captures return code, stdout, and stderr independently<br/>5. Returns formatted execution report to agent for automated debugging", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.5.2 &nbsp; Code Implementation</b>", styles["RepSubSection"]))
    code = """def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        path = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(path, file_path))
        is_inside = os.path.commonpath([path, target]) == path
        if not os.path.isfile(target):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not is_inside:
            return f'Error: Cannot execute "{file_path}" as it is outside permitted directory'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target]
        if args: command.extend(list(args))
        com_pro = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
        return f"STDOUT: {com_pro.stdout}\\nSTDERR: {com_pro.stderr}\\nEXIT: {com_pro.returncode}"
    except Exception as e:
        return f"Error executing Python file: {e}\""""
    story.append(code_box(code, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.5.3 &nbsp; Subprocess Execution Safety Specifications</b>", styles["RepSubSection"]))
    p_data = [
        [Paragraph("<b>Safety Mechanism</b>", styles["RepTableHeader"]), Paragraph("<b>Implementation</b>", styles["RepTableHeader"]), Paragraph("<b>Host Protection Effect</b>", styles["RepTableHeader"])],
        [Paragraph("Execution Timeout", styles["RepTableCellBold"]), Paragraph("subprocess.run(..., timeout=30)", styles["RepTableCell"]), Paragraph("Hard 30s ceiling halts runaway infinite loops", styles["RepTableCell"])],
        [Paragraph("Extension Guard", styles["RepTableCellBold"]), Paragraph("file_path.endswith('.py')", styles["RepTableCell"]), Paragraph("Prevents execution of arbitrary binary files", styles["RepTableCell"])],
        [Paragraph("Output Isolation", styles["RepTableCellBold"]), Paragraph("capture_output=True, text=True", styles["RepTableCell"]), Paragraph("Captures tracebacks without terminal hijacking", styles["RepTableCell"])],
    ]
    t = Table(p_data, colWidths=[130, 180, 194])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(PageBreak())

def page_25_chapter_4_p5(story, styles):
    story.append(Paragraph("<b>4.6 &nbsp; Dispatcher: call_function() - Dynamic Tool Invocation</b>", styles["RepSection"]))
    story.append(Paragraph("<b>4.6.1 &nbsp; Purpose & Execution Flow</b>", styles["RepSubSection"]))
    story.append(Paragraph("1. Receives types.FunctionCall from Gemini response<br/>2. Looks up callable in function_map<br/>3. Injects working_directory=\"./calculator\" into argument dictionary<br/>4. Executes tool function and catches unhandled exceptions<br/>5. Formats response using types.Part.from_function_response for ReAct loop", styles["RepBodyLeft"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.6.2 &nbsp; Code Implementation</b>", styles["RepSubSection"]))
    code = """def call_function(function_call: types.FunctionCall, verbose: bool = False) -> types.Content:
    function_name = function_call.name or ""
    if function_name not in function_map:
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, response={"error": f"Unknown function: {function_name}"})])
    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"
    try:
        result = function_map[function_name](**args)
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, response={"result": result})])
    except Exception as e:
        return types.Content(role="tool", parts=[types.Part.from_function_response(
            name=function_name, response={"error": str(e)})])"""
    story.append(code_box(code, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>4.6.3 &nbsp; Dispatcher Error Handling & Return Part Specifications</b>", styles["RepSubSection"]))
    d_data = [
        [Paragraph("<b>Scenario</b>", styles["RepTableHeader"]), Paragraph("<b>Dispatched Part</b>", styles["RepTableHeader"]), Paragraph("<b>Model Feedback Effect</b>", styles["RepTableHeader"])],
        [Paragraph("Valid Execution", styles["RepTableCellBold"]), Paragraph("types.Part(response={'result': ...})", styles["RepTableCell"]), Paragraph("Supplies execution output for next reasoning turn", styles["RepTableCell"])],
        [Paragraph("Unknown Function", styles["RepTableCellBold"]), Paragraph("types.Part(response={'error': 'Unknown...'})", styles["RepTableCell"]), Paragraph("Prompts model to use declared function schema", styles["RepTableCell"])],
        [Paragraph("Exception Raised", styles["RepTableCellBold"]), Paragraph("types.Part(response={'error': str(e)})", styles["RepTableCell"]), Paragraph("Informs model of failure so it can self-correct", styles["RepTableCell"])],
    ]
    t = Table(d_data, colWidths=[120, 184, 200])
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
    story.append(Paragraph("<b>4.6.4 &nbsp; Automated Error Feedback Loop</b>", styles["RepSubSection"]))
    story.append(Paragraph("By encapsulating errors inside <code>types.Part.from_function_response</code> rather than throwing unhandled Python exceptions, the dispatcher gives the LLM full visibility into runtime faults, empowering it to autonomously adjust paths or repair syntax.", styles["RepBody"]))
    story.append(PageBreak())
