# Chapters 5 to 8 page generators (Pages 26 to 36) with balanced page distribution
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

def page_26_chapter_5_p1(story, styles):
    story.append(Paragraph("<b>Chapter 5</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Service Layer - Agent Core & Function Dispatch</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>5.1 &nbsp; Overview</b>", styles["RepSection"]))
    story.append(Paragraph("The service layer acts as the computational engine and dispatcher between the LLM client and local workspace tools. It decouples network communication from filesystem operations and enforces execution constraints.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>5.2 &nbsp; Tool Dispatcher Architecture</b>", styles["RepSection"]))
    story.append(Paragraph("The dispatcher maintains a strict dictionary mapping function names to executable Python handlers:", styles["RepBody"]))
    code_map = """function_map: dict[str, Callable[..., str]] = {
    "get_files_info": get_files_info,
    "run_python_file": run_python_file,
    "write_file": write_file,
    "get_file_content": get_file_content,
}"""
    story.append(code_box(code_map, styles, width=504))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>5.3 &nbsp; Service Methods Explained</b>", styles["RepSection"]))
    story.append(Paragraph("<b>5.3.1 &nbsp; 1. dispatch_tool_call()</b>", styles["RepSubSection"]))
    aspect_data = [
        [Paragraph("<b>Aspect</b>", styles["RepTableHeader"]), Paragraph("<b>Detail</b>", styles["RepTableHeader"])],
        [Paragraph("Purpose", styles["RepTableCellBold"]), Paragraph("Dispatches incoming tool call and validates function name in function_map", styles["RepTableCell"])],
        [Paragraph("Input", styles["RepTableCellBold"]), Paragraph("types.FunctionCall object with name and argument dictionary", styles["RepTableCell"])],
        [Paragraph("Process", styles["RepTableCellBold"]), Paragraph("Injects working_directory, calls tool, catches runtime errors", styles["RepTableCell"])],
        [Paragraph("Output", styles["RepTableCellBold"]), Paragraph("Formatted types.Content wrapped with role=\"tool\"", styles["RepTableCell"])],
        [Paragraph("Return Type", styles["RepTableCellBold"]), Paragraph("google.genai.types.Content", styles["RepTableCell"])],
    ]
    t = Table(aspect_data, colWidths=[120, 384])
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
    story.append(Paragraph("<b>5.3.2 &nbsp; Tool Invocation Lifecycle Breakdown</b>", styles["RepSubSection"]))
    story.append(Paragraph("When Gemini returns a tool call candidate, <code>dispatch_tool_call()</code> intercepts the structured payload. It checks whether the requested function exists in <code>function_map</code>; if not, an error part is formatted immediately. Otherwise, it injects the canonical workspace root and executes the handler safely.", styles["RepBody"]))
    story.append(PageBreak())

def page_27_chapter_5_p2(story, styles):
    story.append(Paragraph("<b>5.3.3 &nbsp; 2. execute_sandboxed_command()</b>", styles["RepSubSection"]))
    aspect_data = [
        [Paragraph("<b>Aspect</b>", styles["RepTableHeader"]), Paragraph("<b>Detail</b>", styles["RepTableHeader"])],
        [Paragraph("Purpose", styles["RepTableCellBold"]), Paragraph("Executes Python script with isolation, timeouts, and output capture", styles["RepTableCell"])],
        [Paragraph("Input", styles["RepTableCellBold"]), Paragraph("Target script relative path and command argument list", styles["RepTableCell"])],
        [Paragraph("Process", styles["RepTableCellBold"]), Paragraph("Runs subprocess with timeout=30 in working_directory", styles["RepTableCell"])],
        [Paragraph("Output", styles["RepTableCellBold"]), Paragraph("Execution report containing STDOUT, STDERR, and Returncode", styles["RepTableCell"])],
        [Paragraph("Return Type", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"])],
    ]
    t = Table(aspect_data, colWidths=[120, 384])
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
    story.append(Paragraph("<b>5.3.4 &nbsp; 3. format_function_response()</b>", styles["RepSubSection"]))
    aspect_data2 = [
        [Paragraph("<b>Aspect</b>", styles["RepTableHeader"]), Paragraph("<b>Detail</b>", styles["RepTableHeader"])],
        [Paragraph("Purpose", styles["RepTableCellBold"]), Paragraph("Converts string output into structured GenAI tool response part", styles["RepTableCell"])],
        [Paragraph("Input", styles["RepTableCellBold"]), Paragraph("Function name and result dictionary", styles["RepTableCell"])],
        [Paragraph("Process", styles["RepTableCellBold"]), Paragraph("Invokes types.Part.from_function_response()", styles["RepTableCell"])],
        [Paragraph("Output", styles["RepTableCellBold"]), Paragraph("Part object ready for appending to conversation history", styles["RepTableCell"])],
        [Paragraph("Return Type", styles["RepTableCellBold"]), Paragraph("types.Part", styles["RepTableCell"])],
    ]
    t2 = Table(aspect_data2, colWidths=[120, 384])
    t2.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t2)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Implementation Code for Response Wrapping:</b>", styles["RepSubSection"]))
    code_wrap = """def format_function_response(function_name: str, result_dict: dict) -> types.Part:
    \"\"\"Converts raw tool outputs into Gemini-compatible Part objects.\"\"\"
    return types.Part.from_function_response(
        name=function_name,
        response=result_dict
    )"""
    story.append(code_box(code_wrap, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>5.3.5 &nbsp; Dynamic Exception Wrapping & Feedback</b>", styles["RepSubSection"]))
    story.append(Paragraph("Whenever a tool handler encounters unexpected runtime faults (e.g. disk write failure, process crash), the exception traceback is caught and serialized into a <code>{'error': str(e)}</code> dictionary. This enables Gemini to inspect the exact failure and adjust its reasoning autonomously.", styles["RepBody"]))
    story.append(PageBreak())

def page_28_chapter_5_p3(story, styles):
    story.append(Paragraph("<b>5.3.6 &nbsp; 4. execute_tool_plan()</b>", styles["RepSubSection"]))
    aspect_data = [
        [Paragraph("<b>Aspect</b>", styles["RepTableHeader"]), Paragraph("<b>Detail</b>", styles["RepTableHeader"])],
        [Paragraph("Purpose", styles["RepTableCellBold"]), Paragraph("Iterates across response.function_calls, collecting parts", styles["RepTableCell"])],
        [Paragraph("Input", styles["RepTableCellBold"]), Paragraph("List of function calls from Gemini candidate response", styles["RepTableCell"])],
        [Paragraph("Process", styles["RepTableCellBold"]), Paragraph("Executes each function in sequence and appends to results array", styles["RepTableCell"])],
        [Paragraph("Output", styles["RepTableCellBold"]), Paragraph("Multi-part user message carrying all tool responses", styles["RepTableCell"])],
        [Paragraph("Return Type", styles["RepTableCellBold"]), Paragraph("types.Content (role=\"user\")", styles["RepTableCell"])],
    ]
    t = Table(aspect_data, colWidths=[120, 384])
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
    story.append(Paragraph("<b>5.4 &nbsp; Service Implementation Details</b>", styles["RepSection"]))
    story.append(Paragraph("<b>5.4.1 &nbsp; Dependency Injection & Client Management</b>", styles["RepSubSection"]))
    story.append(Paragraph("The Google GenAI client is instantiated once at initialization using the secured API key from environment variables:", styles["RepBody"]))
    code_init = """load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment")
client = genai.Client(api_key=api_key)"""
    story.append(code_box(code_init, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 5.1: Critical Environment & Initialization Parameters</b>", styles["RepSubSection"]))
    env_params = [
        [Paragraph("<b>Parameter</b>", styles["RepTableHeader"]), Paragraph("<b>Default Value</b>", styles["RepTableHeader"]), Paragraph("<b>Operational Functionality</b>", styles["RepTableHeader"])],
        [Paragraph("GEMINI_API_KEY", styles["RepTableCellBold"]), Paragraph("None (Required)", styles["RepTableCell"]), Paragraph("Secret credential for Google GenAI authentication", styles["RepTableCell"])],
        [Paragraph("WORKSPACE_DIRECTORY", styles["RepTableCellBold"]), Paragraph("./calculator", styles["RepTableCell"]), Paragraph("Sandbox folder path confining all tool executions", styles["RepTableCell"])],
        [Paragraph("MAX_ITERATIONS", styles["RepTableCellBold"]), Paragraph("20 turns", styles["RepTableCell"]), Paragraph("Guard limit terminating non-convergent agent loops", styles["RepTableCell"])],
        [Paragraph("TIMEOUT_SECONDS", styles["RepTableCellBold"]), Paragraph("30 seconds", styles["RepTableCell"]), Paragraph("Maximum subprocess execution lifespan before SIGKILL", styles["RepTableCell"])],
    ]
    t_env = Table(env_params, colWidths=[150, 110, 244])
    t_env.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_env)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>5.4.2 &nbsp; Generation Configuration Management</b>", styles["RepSubSection"]))
    story.append(Paragraph("The client configuration bundles system instructions and tools into <code>types.GenerateContentConfig</code>, enforcing zero temperature for deterministic, reliable code synthesis.", styles["RepBody"]))
    story.append(PageBreak())

def page_29_chapter_5_p4(story, styles):
    story.append(Paragraph("<b>5.4.3 &nbsp; Why Use a Decoupled Dispatch Layer?</b>", styles["RepSubSection"]))
    bullets = [
        "• <b>Independent Testing:</b> Every tool function can be tested in complete isolation using automated Python unit test suites (e.g. test_write_file.py) without needing an active internet connection or burning API tokens.",
        "• <b>Security Containment:</b> Enforces working directory boundaries uniformly across all tools in a single centralized module rather than duplicating checks across handlers.",
        "• <b>Reusability:</b> The same core tool functions can be called by CLI runners, desktop GUI threads, or automated regression test harnesses seamlessly.",
        "• <b>Extensibility:</b> Adding new tools (such as Git branch helpers, linters, or database migration scripts) requires only defining a schema and adding one entry to function_map.",
        "• <b>Exception Isolation:</b> Catches underlying OS and I/O exceptions, formatting them into clear JSON error messages for the model rather than crashing the agent.",
        "• <b>Deterministic Arguments:</b> Ensures path canonicalization and argument default injection happen before any tool function execution."
    ]
    for b in bullets:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 5.2: Decoupled Dispatch vs. Monolithic Tool Calling</b>", styles["RepSubSection"]))
    comp_arch = [
        [Paragraph("<b>Architectural Dimension</b>", styles["RepTableHeader"]), Paragraph("<b>Decoupled Dispatch Pattern</b>", styles["RepTableHeader"]), Paragraph("<b>Monolithic In-line Execution</b>", styles["RepTableHeader"])],
        [Paragraph("Unit Testability", styles["RepTableCellBold"]), Paragraph("High: Tools tested offline with mocks", styles["RepTableCell"]), Paragraph("Poor: Requires full LLM API context", styles["RepTableCell"])],
        [Paragraph("Security Uniformity", styles["RepTableCellBold"]), Paragraph("Centralized path sanitization", styles["RepTableCell"]), Paragraph("Prone to omitted checks per tool", styles["RepTableCell"])],
        [Paragraph("Client Portability", styles["RepTableCellBold"]), Paragraph("Shared between CLI and PyQt GUI", styles["RepTableCell"]), Paragraph("Tied directly to terminal I/O", styles["RepTableCell"])],
        [Paragraph("Fault Recovery", styles["RepTableCellBold"]), Paragraph("Catches errors into Part responses", styles["RepTableCell"]), Paragraph("Crashes entire application process", styles["RepTableCell"])],
        [Paragraph("Schema Evolution", styles["RepTableCellBold"]), Paragraph("Declarative JSON Schemas in call_function1", styles["RepTableCell"]), Paragraph("Hardcoded parameter mappings", styles["RepTableCell"])],
    ]
    t_comp = Table(comp_arch, colWidths=[120, 194, 190])
    t_comp.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_comp)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>5.4.4 &nbsp; Headless and Asynchronous Readiness</b>", styles["RepSubSection"]))
    story.append(Paragraph("Because the dispatch layer communicates strictly via data objects without printing directly to stdout, background worker threads in GUI environments can intercept outputs and emit Qt signals seamlessly.", styles["RepBody"]))
    story.append(PageBreak())

def page_30_chapter_6_p1(story, styles):
    story.append(Paragraph("<b>Chapter 6</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Tool & Sandbox Security Layer</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>6.1 &nbsp; Overview</b>", styles["RepSection"]))
    story.append(Paragraph("When an AI agent is empowered to read, write, and execute code on a host machine, rigorous security safeguards are paramount. The security layer guarantees that the agent cannot escape its designated project sandbox or harm the host system.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>6.2 &nbsp; Security Sandbox Interface</b>", styles["RepSection"]))
    story.append(Paragraph("Every filesystem access operation is subjected to three sequential security checks: path canonicalization, boundary verification, and file type validation.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>6.3 &nbsp; Subprocess Isolation Implementation</b>", styles["RepSection"]))
    story.append(Paragraph("Code execution takes place exclusively through Python's subprocess module, ensuring child processes run in a separate memory space with isolated environment variables and timeouts.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 6.1: Sandbox Boundary Validation Checks</b>", styles["RepSubSection"]))
    checks = [
        [Paragraph("<b>Security Check</b>", styles["RepTableHeader"]), Paragraph("<b>Mechanism</b>", styles["RepTableHeader"]), Paragraph("<b>Failure Action</b>", styles["RepTableHeader"])],
        [Paragraph("Path Traversal Guard", styles["RepTableCellBold"]), Paragraph("os.path.commonpath([path, target]) == path", styles["RepTableCell"]), Paragraph("Rejects operation, returns Security Error", styles["RepTableCell"])],
        [Paragraph("Directory Protection", styles["RepTableCellBold"]), Paragraph("os.path.isdir(target) on write operations", styles["RepTableCell"]), Paragraph("Prevents overwriting directories as files", styles["RepTableCell"])],
        [Paragraph("Subprocess Timeout", styles["RepTableCellBold"]), Paragraph("subprocess.run(..., timeout=30)", styles["RepTableCell"]), Paragraph("Kills child process, returns Timeout Error", styles["RepTableCell"])],
        [Paragraph("Extension Guard", styles["RepTableCellBold"]), Paragraph("file_path.endswith('.py')", styles["RepTableCell"]), Paragraph("Prevents executing arbitrary binaries", styles["RepTableCell"])],
        [Paragraph("Read Character Ceiling", styles["RepTableCellBold"]), Paragraph("file.read(2000) cap with warning notice", styles["RepTableCell"]), Paragraph("Truncates buffer, prevents token exhaustion", styles["RepTableCell"])],
    ]
    t = Table(checks, colWidths=[130, 204, 170])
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
    story.append(Paragraph("<b>6.3.1 &nbsp; Defense-in-Depth Principle</b>", styles["RepSubSection"]))
    story.append(Paragraph("The system enforces defense-in-depth: even if prompt injection causes the LLM to request malicious actions, the underlying tool handlers reject the operation before reaching the host OS.", styles["RepBody"]))
    story.append(PageBreak())

def page_31_chapter_6_p2(story, styles):
    story.append(Paragraph("<b>6.4 &nbsp; How Path Boundary Checking Works</b>", styles["RepSection"]))
    story.append(Paragraph("<b>6.4.1 &nbsp; Behind the Scenes: os.path.commonpath</b>", styles["RepSubSection"]))
    story.append(Paragraph("Naive string prefix checks (like <code>target.startswith(base)</code>) are vulnerable to bypasses like <code>/app/project-evil</code> matching <code>/app/project</code>. Our implementation uses Python's standard <code>os.path.commonpath</code> which evaluates paths component by component:", styles["RepBody"]))
    code_check = """path = os.path.abspath(working_directory)
target = os.path.normpath(os.path.join(path, file_path))
is_inside = os.path.commonpath([path, target]) == path
if not is_inside:
    return f'Error: Cannot access "{file_path}" as it is outside permitted directory'"""
    story.append(code_box(code_check, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>6.5 &nbsp; Benefits of Strict Sandboxing</b>", styles["RepSection"]))
    bullets = [
        "1. <b>Zero Host Risk:</b> Host operating system directories (/etc, C:\\Windows, user documents) cannot be accessed or modified by LLM errors.",
        "2. <b>Safe Open-Ended Exploration:</b> The agent can explore file structures and write test cases without risk of corrupting external repositories.",
        "3. <b>Predictable Test Environments:</b> Tests run in a clean, contained directory structure (./calculator).",
        "4. <b>Auditability:</b> Every attempted file access is validated against explicit paths, generating clear logs for developers.",
        "5. <b>Process Confinement:</b> Terminated scripts cannot linger as orphan processes in the host operating system."
    ]
    for b in bullets:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 6.2: Vulnerability Analysis and Sandboxed Mitigations</b>", styles["RepSubSection"]))
    vuln_data = [
        [Paragraph("<b>Attack Vector</b>", styles["RepTableHeader"]), Paragraph("<b>Malicious Example</b>", styles["RepTableHeader"]), Paragraph("<b>Sandbox Mitigation</b>", styles["RepTableHeader"])],
        [Paragraph("Path Traversal", styles["RepTableCellBold"]), Paragraph("get_file_content('../../.ssh/id_rsa')", styles["RepTableCell"]), Paragraph("Blocked by commonpath comparison", styles["RepTableCell"])],
        [Paragraph("Absolute Path Escapes", styles["RepTableCellBold"]), Paragraph("write_file('C:\\Windows\\system32', ...)", styles["RepTableCell"]), Paragraph("Resolved path verified against sandbox", styles["RepTableCell"])],
        [Paragraph("Binary Execution", styles["RepTableCellBold"]), Paragraph("run_python_file('malware.exe')", styles["RepTableCell"]), Paragraph("Rejected by endswith('.py') check", styles["RepTableCell"])],
    ]
    t_vuln = Table(vuln_data, colWidths=[120, 184, 200])
    t_vuln.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_vuln)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>6.5.1 &nbsp; Real-World Traversal Attack Simulation</b>", styles["RepSubSection"]))
    story.append(Paragraph("In unit tests (test_get_file_content.py), attempts to access '../main.py' or absolute paths consistently return security error strings with zero filesystem leakage.", styles["RepBody"]))
    story.append(PageBreak())

def page_32_chapter_6_p3(story, styles):
    story.append(Paragraph("<b>6.6 &nbsp; Subprocess Timeouts with Python Subprocess</b>", styles["RepSection"]))
    story.append(Paragraph("<b>6.6.1 &nbsp; Timeout Enforcement Example</b>", styles["RepSubSection"]))
    story.append(Paragraph("When running user or generated code, infinite loops (e.g. <code>while True: pass</code>) can exhaust CPU cycles and freeze the system. Our subprocess execution engine enforces a 30-second cap:", styles["RepBody"]))
    code_sub = """command = ["python", target]
if args:
    command.extend(list(args))
try:
    com_pro = subprocess.run(
        command,
        cwd=working_directory,
        capture_output=True,
        text=True,
        timeout=30  # Hard 30-second boundary
    )
except subprocess.TimeoutExpired:
    return "Error: Process execution timed out after 30 seconds." """
    story.append(code_box(code_sub, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>6.6.2 &nbsp; Resource & Token Protection: 2,000-Char Truncation</b>", styles["RepSubSection"]))
    story.append(Paragraph("Reading entire multi-megabyte files into prompt context leads to token overflow and massive API latency. The agent enforces a strict 2,000-character ceiling on file reads, alerting the model with <code>[...File truncated at 2000 characters]</code> when large files are encountered.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 6.3: Resource Consumption Guards and Ceilings</b>", styles["RepSubSection"]))
    guard_data = [
        [Paragraph("<b>Resource</b>", styles["RepTableHeader"]), Paragraph("<b>Safety Limit</b>", styles["RepTableHeader"]), Paragraph("<b>Host Protection Effect</b>", styles["RepTableHeader"])],
        [Paragraph("Execution Time", styles["RepTableCellBold"]), Paragraph("30 Seconds", styles["RepTableCell"]), Paragraph("Terminates infinite loops and hung socket connections", styles["RepTableCell"])],
        [Paragraph("Read Buffer Size", styles["RepTableCellBold"]), Paragraph("2,000 Characters", styles["RepTableCell"]), Paragraph("Caps context window usage, avoids rate-limit throttling", styles["RepTableCell"])],
        [Paragraph("Iteration Count", styles["RepTableCellBold"]), Paragraph("20 Agent Turns", styles["RepTableCell"]), Paragraph("Halts non-converging ReAct reasoning cycles", styles["RepTableCell"])],
        [Paragraph("Subprocess Memory", styles["RepTableCellBold"]), Paragraph("Isolated Process", styles["RepTableCell"]), Paragraph("Child memory space garbage collected upon process exit", styles["RepTableCell"])],
    ]
    t_guard = Table(guard_data, colWidths=[120, 110, 274])
    t_guard.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_guard)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>6.6.3 &nbsp; Process Cleanup and Zombie Prevention</b>", styles["RepSubSection"]))
    story.append(Paragraph("When <code>subprocess.TimeoutExpired</code> is triggered, Python terminates the child process and frees open file descriptors, ensuring no zombie processes consume host CPU or RAM.", styles["RepBody"]))
    story.append(PageBreak())

def page_33_chapter_7_p1(story, styles):
    story.append(Paragraph("<b>Chapter 7</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Model & Tool Schema Declarations</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>7.1 &nbsp; Overview</b>", styles["RepSection"]))
    story.append(Paragraph("Google Gemini function calling requires strongly typed schema declarations defined in JSON Schema format. The model uses these definitions to determine when and how to call tools.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>7.2 &nbsp; Schema Declaration Structure</b>", styles["RepSection"]))
    code_schema = """schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes specified text content to a target file in the workspace.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The complete content to write into the file"
            ),
        },
    ),
)"""
    story.append(code_box(code_schema, styles, width=504))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>7.3 &nbsp; GenAI Schema Properties Explained</b>", styles["RepSection"]))
    story.append(Paragraph("• <b>name:</b> Unique tool identifier matched inside function_map.<br/>• <b>description:</b> Semantic instruction guiding the model on tool capabilities.<br/>• <b>required:</b> Mandatory arguments that must be generated by the model.", styles["RepBullet"]))
    story.append(Spacer(1, 5))
    story.append(Paragraph("<b>Table 7.1: FunctionDeclaration Schema Fields and Gemini Roles</b>", styles["RepSubSection"]))
    fields_data = [
        [Paragraph("<b>Schema Field</b>", styles["RepTableHeader"]), Paragraph("<b>Data Type</b>", styles["RepTableHeader"]), Paragraph("<b>Semantic Role in LLM Planning</b>", styles["RepTableHeader"])],
        [Paragraph("name", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"]), Paragraph("Dispatched to function_map key for execution", styles["RepTableCell"])],
        [Paragraph("description", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"]), Paragraph("Natural language guide explaining tool purpose to model", styles["RepTableCell"])],
        [Paragraph("parameters", styles["RepTableCellBold"]), Paragraph("types.Schema", styles["RepTableCell"]), Paragraph("Defines parameter types, descriptions, and required keys", styles["RepTableCell"])],
    ]
    t_fields = Table(fields_data, colWidths=[110, 110, 284])
    t_fields.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_fields)
    story.append(PageBreak())

def page_34_chapter_7_p2(story, styles):
    story.append(Paragraph("<b>7.4 &nbsp; Schema Properties & Type Validation</b>", styles["RepSection"]))
    story.append(Paragraph("The Google GenAI SDK provides strict typing through <code>types.Type</code>:", styles["RepBody"]))
    types_data = [
        [Paragraph("<b>GenAI Type</b>", styles["RepTableHeader"]), Paragraph("<b>Python Type</b>", styles["RepTableHeader"]), Paragraph("<b>Used In Parameter</b>", styles["RepTableHeader"])],
        [Paragraph("types.Type.STRING", styles["RepTableCellBold"]), Paragraph("str", styles["RepTableCell"]), Paragraph("directory, file_path, content", styles["RepTableCell"])],
        [Paragraph("types.Type.ARRAY", styles["RepTableCellBold"]), Paragraph("list[str]", styles["RepTableCell"]), Paragraph("args (run_python_file)", styles["RepTableCell"])],
        [Paragraph("types.Type.OBJECT", styles["RepTableCellBold"]), Paragraph("dict", styles["RepTableCell"]), Paragraph("Root parameters object", styles["RepTableCell"])],
    ]
    t = Table(types_data, colWidths=[140, 110, 254])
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
    story.append(Paragraph("<b>7.5 &nbsp; Tool Declaration Array</b>", styles["RepSection"]))
    story.append(Paragraph("All schemas are bundled into a single <code>types.Tool</code> container passed to the Gemini configuration:", styles["RepBody"]))
    code_bundle = """available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ],
)"""
    story.append(code_box(code_bundle, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 7.2: Summary of Registered Tools in Tool Declaration Array</b>", styles["RepSubSection"]))
    tool_summary = [
        [Paragraph("<b>Tool Name</b>", styles["RepTableHeader"]), Paragraph("<b>Required Parameters</b>", styles["RepTableHeader"]), Paragraph("<b>Primary Capability</b>", styles["RepTableHeader"])],
        [Paragraph("get_files_info", styles["RepTableCellBold"]), Paragraph("None (directory optional)", styles["RepTableCell"]), Paragraph("Directory layout and file size inspection", styles["RepTableCell"])],
        [Paragraph("get_file_content", styles["RepTableCellBold"]), Paragraph("file_path", styles["RepTableCell"]), Paragraph("Safe file reading capped at 2,000 characters", styles["RepTableCell"])],
        [Paragraph("write_file", styles["RepTableCellBold"]), Paragraph("file_path, content", styles["RepTableCell"]), Paragraph("Atomic source code creation and modification", styles["RepTableCell"])],
        [Paragraph("run_python_file", styles["RepTableCellBold"]), Paragraph("file_path", styles["RepTableCell"]), Paragraph("Subprocess test runner with 30s timeout guard", styles["RepTableCell"])],
    ]
    t_summary = Table(tool_summary, colWidths=[120, 170, 214])
    t_summary.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_summary)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>7.6 &nbsp; Type Safety Enforcement</b>", styles["RepSubSection"]))
    story.append(Paragraph("Because parameters are strictly declared using <code>types.Type</code>, Gemini guarantees type conformance on generated arguments, eliminating type mismatches before function execution.", styles["RepBody"]))
    story.append(PageBreak())

def page_35_chapter_8_p1(story, styles):
    story.append(Paragraph("<b>Chapter 8</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Exception Handling & Boundary Protection</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>8.1 &nbsp; Overview</b>", styles["RepSection"]))
    story.append(Paragraph("Autonomous agents must handle unexpected situations gracefully. Rather than crashing, exceptions are captured, sanitized, and returned as structured tool outputs so the agent can self-diagnose and correct errors.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>8.2 &nbsp; PathTraversalSecurityException</b>", styles["RepSection"]))
    story.append(Paragraph("<b>8.2.1 &nbsp; Purpose & Definition</b>", styles["RepSubSection"]))
    story.append(Paragraph("Prevents any attempts to access files outside the working directory.", styles["RepBody"]))
    code_exc = """class PathTraversalSecurityException(Exception):
    def __init__(self, requested_path, base_directory):
        self.message = f"Path '{requested_path}' escapes sandbox '{base_directory}'"
        super().__init__(self.message)"""
    story.append(code_box(code_exc, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>8.2.2 &nbsp; System Exception Hierarchy</b>", styles["RepSubSection"]))
    exc_data = [
        [Paragraph("<b>Exception Class</b>", styles["RepTableHeader"]), Paragraph("<b>Trigger Condition</b>", styles["RepTableHeader"]), Paragraph("<b>Recovery Strategy</b>", styles["RepTableHeader"])],
        [Paragraph("PathTraversalSecurityException", styles["RepTableCellBold"]), Paragraph("Requested path escapes workspace", styles["RepTableCell"]), Paragraph("Agent retries with relative workspace path", styles["RepTableCell"])],
        [Paragraph("subprocess.TimeoutExpired", styles["RepTableCellBold"]), Paragraph("Script execution exceeds 30 seconds", styles["RepTableCell"]), Paragraph("Agent inspects loop termination conditions", styles["RepTableCell"])],
        [Paragraph("FileNotFoundError", styles["RepTableCellBold"]), Paragraph("Non-existent file passed to read", styles["RepTableCell"]), Paragraph("Agent queries get_files_info() to re-check paths", styles["RepTableCell"])],
        [Paragraph("PermissionError", styles["RepTableCellBold"]), Paragraph("OS read-only file lock or conflict", styles["RepTableCell"]), Paragraph("Agent halts and reports constraint to user", styles["RepTableCell"])],
    ]
    t_exc = Table(exc_data, colWidths=[150, 160, 194])
    t_exc.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_exc)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>8.2.3 &nbsp; Self-Healing Capability</b>", styles["RepSubSection"]))
    story.append(Paragraph("By returning error strings instead of terminating the process, the agent receives clear diagnostic signals, allowing it to inspect directory state and self-correct its mistakes autonomously.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>8.2.4 &nbsp; Automated Fault Recovery in Practice</b>", styles["RepSubSection"]))
    story.append(Paragraph("When a test file is missing, the agent does not throw an unhandled trace; it re-scans the directory tree with <code>get_files_info()</code>, identifies the actual file name, and proceeds seamlessly.", styles["RepBody"]))
    story.append(PageBreak())

def page_36_chapter_8_p2(story, styles):
    story.append(Paragraph("<b>8.2.5 &nbsp; Why Use Explicit Security Exceptions?</b>", styles["RepSubSection"]))
    bullets = [
        "• <b>Clarity:</b> Clearly communicates to the agent that the action violated security boundaries rather than failing due to missing files.",
        "• <b>Audit Logging:</b> Allows the host system to log potential security anomalies or prompt injection attempts.",
        "• <b>Safe Fallback:</b> Enables the agent to recover by choosing an authorized relative path."
    ]
    for b in bullets:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>8.3 &nbsp; Exception Handling Best Practices</b>", styles["RepSection"]))
    story.append(Paragraph("<b>8.3.1 &nbsp; Try-Except in Tool Handlers</b>", styles["RepSubSection"]))
    code_try = """try:
    result = function_map[function_name](**args)
except Exception as e:
    result = f"Error executing {function_name}: {str(e)}"
return types.Content(role="tool", parts=[
    types.Part.from_function_response(name=function_name, response={"result": result})
])"""
    story.append(code_box(code_try, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>8.3.2 &nbsp; Loop Guard & Maximum Turn Handler</b>", styles["RepSubSection"]))
    story.append(Paragraph("To protect developers from infinite billing loops, the ReAct loop terminates with an error after 20 continuous tool iterations without a final text response:", styles["RepBody"]))
    code_guard = """for _ in range(20):
    # Agent execution step ...
else:
    print("\\nError: Maximum iterations (20) reached. The model failed to produce a final response.")
    sys.exit(1)"""
    story.append(code_box(code_guard, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 8.2: Agent State Transitions and Termination Rules</b>", styles["RepSubSection"]))
    term_rules = [
        [Paragraph("<b>State</b>", styles["RepTableHeader"]), Paragraph("<b>Condition</b>", styles["RepTableHeader"]), Paragraph("<b>Action Taken</b>", styles["RepTableHeader"])],
        [Paragraph("Converged", styles["RepTableCellBold"]), Paragraph("Candidate contains natural language text", styles["RepTableCell"]), Paragraph("Print response and cleanly exit loop", styles["RepTableCell"])],
        [Paragraph("Iterating", styles["RepTableCellBold"]), Paragraph("Candidate contains function_calls (turn < 20)", styles["RepTableCell"]), Paragraph("Execute tools and continue ReAct cycle", styles["RepTableCell"])],
        [Paragraph("Exhausted", styles["RepTableCellBold"]), Paragraph("Turn count reaches 20 without final text", styles["RepTableCell"]), Paragraph("Halt with iteration error to protect API budget", styles["RepTableCell"])],
    ]
    t_term = Table(term_rules, colWidths=[100, 194, 210])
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
