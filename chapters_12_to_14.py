# Chapters 12 to 14 page generators (Pages 47 to 57) with balanced page distribution
import os
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors

TABLE_BORDER = colors.HexColor("#b0bec5")
NAVY = colors.HexColor("#1b365d")
CERTIFICATE_PATH = "bluestock_certificate.jpg"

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

def page_47_chapter_12_p1(story, styles):
    story.append(Paragraph("<b>Chapter 12</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Output Screens and User Interface</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>12.1 &nbsp; Screen 1: Interactive Agent CLI Console</b>", styles["RepSection"]))
    story.append(Paragraph("<b>12.1.1 &nbsp; What User Sees</b>", styles["RepSubSection"]))
    story.append(Paragraph("The CLI interface prints a structured execution log detailing prompt evaluation, tool invocations, token metadata, and final synthesis.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.1.2 &nbsp; Components</b>", styles["RepSubSection"]))
    comp_data = [
        [Paragraph("<b>Component</b>", styles["RepTableHeader"]), Paragraph("<b>Description</b>", styles["RepTableHeader"])],
        [Paragraph("User Prompt Header", styles["RepTableCellBold"]), Paragraph("Echoes the submitted developer prompt with timestamp", styles["RepTableCell"])],
        [Paragraph("Tool Invocation Log", styles["RepTableCellBold"]), Paragraph("Displays - Calling function: name(args) for every tool", styles["RepTableCell"])],
        [Paragraph("Tool Output Result", styles["RepTableCellBold"]), Paragraph("Shows formatted -> {result: ...} in verbose mode", styles["RepTableCell"])],
        [Paragraph("Token Telemetry", styles["RepTableCellBold"]), Paragraph("Reports prompt tokens and candidate tokens consumed", styles["RepTableCell"])],
        [Paragraph("Final Synthesis", styles["RepTableCellBold"]), Paragraph("Prints final natural language response upon completion", styles["RepTableCell"])],
    ]
    t = Table(comp_data, colWidths=[140, 364])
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
    story.append(Paragraph("<b>12.1.3 &nbsp; Example Terminal Display</b>", styles["RepSubSection"]))
    cli_disp = """$ python main.py "Run unit tests and check if they pass" --verbose
User prompt: Run unit tests and check if they pass
Prompt tokens: 142
Response tokens: 18
 - Calling function: run_python_file({'file_path': 'tests.py'})
-> {'result': 'STDOUT: All 4 unit tests passed\\nSTDERR: \\nEXIT: 0'}
I executed tests.py in the calculator workspace. All 4 unit tests passed with exit code 0."""
    story.append(code_box(cli_disp, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.1.4 &nbsp; CLI Telemetry Stream Features</b>", styles["RepSubSection"]))
    story.append(Paragraph("In verbose mode (<code>--verbose</code>), developers can trace the exact token consumption per reasoning turn and examine raw return values from dispatched tool handlers in real time.", styles["RepBody"]))
    story.append(PageBreak())

def page_48_chapter_12_p2(story, styles):
    story.append(Paragraph("<b>12.1.5 &nbsp; User Interactions in CLI</b>", styles["RepSubSection"]))
    story.append(Paragraph("• <code>--verbose</code>: Toggles full token telemetry and function call payload dumps<br/>• Command argument pass-through: Forwards custom flags to test scripts<br/>• Ctrl+C graceful abort: Safely halts execution loop without corrupting disk state", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.2 &nbsp; Screen 2: Desktop Workspace & File Tree Interface</b>", styles["RepSection"]))
    story.append(Paragraph("<b>12.2.1 &nbsp; What User Sees</b>", styles["RepSubSection"]))
    story.append(Paragraph("A two-pane desktop window with an interactive workspace tree on the left and a conversation console on the right.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.2.2 &nbsp; Form & Panel Fields</b>", styles["RepSubSection"]))
    panel_data = [
        [Paragraph("<b>Panel / Field</b>", styles["RepTableHeader"]), Paragraph("<b>Details</b>", styles["RepTableHeader"])],
        [Paragraph("Workspace Navigator", styles["RepTableCellBold"]), Paragraph("Hierarchical tree showing ./calculator directories and files", styles["RepTableCell"])],
        [Paragraph("Prompt Input Box", styles["RepTableCellBold"]), Paragraph("Multi-line text editor supporting keyboard shortcuts (Ctrl+Enter)", styles["RepTableCell"])],
        [Paragraph("Run Agent Button", styles["RepTableCellBold"]), Paragraph("Dispatches prompt to asynchronous agent worker thread", styles["RepTableCell"])],
        [Paragraph("Active Status Badge", styles["RepTableCellBold"]), Paragraph("Displays Idle, Planning, Tool Executing, or Completed", styles["RepTableCell"])],
    ]
    t = Table(panel_data, colWidths=[140, 364])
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
    story.append(Paragraph("<b>12.2.3 &nbsp; Example Graphical UI Layout</b>", styles["RepSubSection"]))
    gui_disp = """+-------------------------+----------------------------------------------+
| WORKSPACE: ./calculator | AGENT CONSOLE                    [Status: Idle] |
| > pkg/                  | Developer: Fix tests in main.py              |
|   - morelorem.txt       | Agent: Inspected main.py and patched logic.  |
| - main.py [MODIFIED]    | Tool Output: All 4 tests passed!             |
| - tests.py              +----------------------------------------------+
| - README.md             | [Enter coding instruction...     ] [RUN AGENT]|
+-------------------------+----------------------------------------------+"""
    story.append(code_box(gui_disp, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.2.4 &nbsp; Non-Blocking Desktop Architecture</b>", styles["RepSubSection"]))
    story.append(Paragraph("By separating GUI rendering from agent reasoning via Qt signals, developer interactions (scrolling, clicking, resizing) remain buttery smooth throughout long-running script tests.", styles["RepBody"]))
    story.append(PageBreak())

def page_49_chapter_12_p3(story, styles):
    story.append(Paragraph("<b>12.2.5 &nbsp; UI Behavior & Live State Updates</b>", styles["RepSubSection"]))
    story.append(Paragraph("• Instant status notification when files are created or edited<br/>• Non-blocking UI thread: File browsing remains fluid during agent reasoning<br/>• Automatic scroll-to-bottom on chat output stream", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.3 &nbsp; Screen 3: Visual Code Diff Inspector & Confirmation</b>", styles["RepSection"]))
    story.append(Paragraph("<b>12.3.1 &nbsp; What User Sees</b>", styles["RepSubSection"]))
    story.append(Paragraph("A modal dialog showing proposed file modifications before changes are committed to disk.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.3.2 &nbsp; Key Diff Features</b>", styles["RepSubSection"]))
    story.append(Paragraph("• Green background for lines added by the agent<br/>• Red background for deprecated or deleted code lines<br/>• Single-click \"Approve & Apply\" or \"Reject Changes\" buttons", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.3.3 &nbsp; Example Unified Diff Modal Display</b>", styles["RepSubSection"]))
    diff_disp = """PROPOSED FILE MODIFICATIONS: calculator/main.py
--- original/main.py
+++ modified/main.py
@@ -1,4 +1,4 @@
 def add(a, b):
-    return a - b   # [REMOVED BUGGY LOGIC]
+    return a + b   # [APPLIED AGENT FIX]

[ APPROVE AND SAVE ]      [ REJECT ]      [ EDIT MANUALLY ]"""
    story.append(code_box(diff_disp, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 12.1: Code Diff Inspector Display Elements</b>", styles["RepSubSection"]))
    diff_elements = [
        [Paragraph("<b>Element</b>", styles["RepTableHeader"]), Paragraph("<b>Visual Styling</b>", styles["RepTableHeader"]), Paragraph("<b>Semantic Meaning</b>", styles["RepTableHeader"])],
        [Paragraph("Target File Banner", styles["RepTableCellBold"]), Paragraph("Top bar with file path", styles["RepTableCell"]), Paragraph("Identifies exact target workspace file", styles["RepTableCell"])],
        [Paragraph("Deletion Line (-)", styles["RepTableCellBold"]), Paragraph("Light Red background", styles["RepTableCell"]), Paragraph("Code scheduled to be removed or replaced", styles["RepTableCell"])],
        [Paragraph("Insertion Line (+)", styles["RepTableCellBold"]), Paragraph("Light Green background", styles["RepTableCell"]), Paragraph("New code proposed by Gemini reasoning", styles["RepTableCell"])],
        [Paragraph("Action Bar", styles["RepTableCellBold"]), Paragraph("Bottom control buttons", styles["RepTableCell"]), Paragraph("Enforces developer consent before disk writes", styles["RepTableCell"])],
    ]
    t_diff_el = Table(diff_elements, colWidths=[120, 160, 224])
    t_diff_el.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_diff_el)
    story.append(PageBreak())

def page_50_chapter_12_p4(story, styles):
    story.append(Paragraph("<b>12.4 &nbsp; Iteration Trace Example</b>", styles["RepSection"]))
    story.append(Paragraph("<b>12.4.1 &nbsp; Multi-Step Reasoning Cycle</b>", styles["RepSubSection"]))
    story.append(Paragraph("• Iteration 1: Agent calls get_files_info(\".\") -> Discovers workspace layout<br/>• Iteration 2: Agent calls get_file_content(\"tests.py\") -> Discovers expectations<br/>• Iteration 3: Agent calls write_file(\"main.py\", content) -> Patches logic<br/>• Iteration 4: Agent calls run_python_file(\"tests.py\") -> Confirms passing tests<br/>• Iteration 5: Agent produces final confirmation text -> Loop terminates cleanly", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.5 &nbsp; Screen 4: Confirmation and Success Messages</b>", styles["RepSection"]))
    story.append(Paragraph("<b>12.5.1 &nbsp; After Successful File Write</b>", styles["RepSubSection"]))
    succ_write = """Successfully wrote to "main.py" (34 characters written)
File checksum: a4f8e91b
Status: Committed to disk"""
    story.append(code_box(succ_write, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.5.2 &nbsp; After Successful Test Run</b>", styles["RepSubSection"]))
    succ_test = """STDOUT: test_addition ... ok
        test_subtraction ... ok
        test_multiplication ... ok
STDERR: 
EXIT: 0 (Process completed in 0.24 seconds)"""
    story.append(code_box(succ_test, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 12.2: Multi-Turn Iteration State Telemetry Across Turns</b>", styles["RepSubSection"]))
    iter_trace = [
        [Paragraph("<b>Turn</b>", styles["RepTableHeader"]), Paragraph("<b>Dispatched Action</b>", styles["RepTableHeader"]), Paragraph("<b>Payload Tokens</b>", styles["RepTableHeader"]), Paragraph("<b>Result Status</b>", styles["RepTableHeader"])],
        [Paragraph("Turn 1", styles["RepTableCellBold"]), Paragraph("get_files_info('.')", styles["RepTableCell"]), Paragraph("142 in / 14 out", styles["RepTableCell"]), Paragraph("Success: 3 files found", styles["RepTableCell"])],
        [Paragraph("Turn 2", styles["RepTableCellBold"]), Paragraph("get_file_content('tests.py')", styles["RepTableCell"]), Paragraph("210 in / 16 out", styles["RepTableCell"]), Paragraph("Success: Read 310 chars", styles["RepTableCell"])],
        [Paragraph("Turn 3", styles["RepTableCellBold"]), Paragraph("write_file('main.py', ...)", styles["RepTableCell"]), Paragraph("340 in / 28 out", styles["RepTableCell"]), Paragraph("Success: 34 bytes written", styles["RepTableCell"])],
        [Paragraph("Turn 4", styles["RepTableCellBold"]), Paragraph("run_python_file('tests.py')", styles["RepTableCell"]), Paragraph("412 in / 18 out", styles["RepTableCell"]), Paragraph("Success: Exit code 0", styles["RepTableCell"])],
    ]
    t_it = Table(iter_trace, colWidths=[60, 160, 120, 164])
    t_it.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_it)
    story.append(PageBreak())

def page_51_chapter_12_p5(story, styles):
    story.append(Paragraph("<b>12.6 &nbsp; Error Scenarios & Safety Alerts</b>", styles["RepSection"]))
    story.append(Paragraph("<b>12.6.1 &nbsp; Path Traversal Blocked</b>", styles["RepSubSection"]))
    story.append(Paragraph("When an LLM hallucination or malicious input requests a file outside the workspace:", styles["RepBody"]))
    err_path = """Error: Cannot access "../../system/config.ini" as it is outside
permitted working directory ("C:\\Users\\...\\calculator").
Security Action: Operation rejected. Security alert logged."""
    story.append(code_box(err_path, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.6.2 &nbsp; Subprocess Execution Timeout</b>", styles["RepSubSection"]))
    story.append(Paragraph("When executed code encounters an infinite loop or deadlock:", styles["RepBody"]))
    err_time = """Error: Command ['python', 'calculator/infinite_loop.py']
exceeded maximum execution timeout of 30 seconds.
Subprocess Status: Process terminated by SIGKILL.
Agent Action: Notified model to inspect while/for loops."""
    story.append(code_box(err_time, styles, width=504))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>12.6.3 &nbsp; Loop Guard Limit Reached</b>", styles["RepSubSection"]))
    story.append(Paragraph("When 20 iterative turns occur without producing a final answer, the loop halts with an error, preventing infinite billing and API exhaustion.", styles["RepBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 12.3: Safety Alert Classification and System Response</b>", styles["RepSubSection"]))
    alert_data = [
        [Paragraph("<b>Alert Event</b>", styles["RepTableHeader"]), Paragraph("<b>Trigger Reason</b>", styles["RepTableHeader"]), Paragraph("<b>System Containment Action</b>", styles["RepTableHeader"])],
        [Paragraph("Path Traversal", styles["RepTableCellBold"]), Paragraph("Attempt to navigate via '..'", styles["RepTableCell"]), Paragraph("Reject with traversal error; host protected", styles["RepTableCell"])],
        [Paragraph("Process Timeout", styles["RepTableCellBold"]), Paragraph("Execution time > 30s", styles["RepTableCell"]), Paragraph("Terminate child process with SIGKILL", styles["RepTableCell"])],
        [Paragraph("Iteration Cap", styles["RepTableCellBold"]), Paragraph("Turn count reaches 20", styles["RepTableCell"]), Paragraph("Halt agent loop; protect developer API quota", styles["RepTableCell"])],
    ]
    t_alert = Table(alert_data, colWidths=[120, 160, 224])
    t_alert.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_alert)
    story.append(PageBreak())

def page_52_chapter_13_p1(story, styles):
    story.append(Paragraph("<b>Chapter 13</b>", styles["RepChapNum"]))
    story.append(Paragraph("<b>Key Features</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>13.1 &nbsp; Dynamic Function Calling & ReAct Execution</b>", styles["RepSection"]))
    story.append(Paragraph("The system features native support for Google Gemini 2.5 Flash function calling, enabling dynamic schema-driven tool execution without fragile regex parsing:", styles["RepBody"]))
    feat_data = [
        [Paragraph("<b>Operation</b>", styles["RepTableHeader"]), Paragraph("<b>Method</b>", styles["RepTableHeader"]), Paragraph("<b>Description</b>", styles["RepTableHeader"])],
        [Paragraph("Inspect Hierarchy", styles["RepTableCellBold"]), Paragraph("get_files_info()", styles["RepTableCell"]), Paragraph("Discovers directory structure and file sizes", styles["RepTableCell"])],
        [Paragraph("Read Content", styles["RepTableCellBold"]), Paragraph("get_file_content()", styles["RepTableCell"]), Paragraph("Retrieves code safely with 2,000-character cap", styles["RepTableCell"])],
        [Paragraph("Write / Modify", styles["RepTableCellBold"]), Paragraph("write_file()", styles["RepTableCell"]), Paragraph("Writes source files with auto directory creation", styles["RepTableCell"])],
        [Paragraph("Execute / Test", styles["RepTableCellBold"]), Paragraph("run_python_file()", styles["RepTableCell"]), Paragraph("Runs Python scripts with subprocess isolation", styles["RepTableCell"])],
        [Paragraph("Dynamic Route", styles["RepTableCellBold"]), Paragraph("call_function()", styles["RepTableCell"]), Paragraph("Dispatches tools and injects working directory", styles["RepTableCell"])],
    ]
    t = Table(feat_data, colWidths=[110, 130, 264])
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
    story.append(Paragraph("<b>13.2 &nbsp; Directory Boundary Sandboxing</b>", styles["RepSection"]))
    story.append(Paragraph("• Strictly enforces containment via os.path.commonpath<br/>• Automatically rejects paths attempting directory traversal (e.g. ../../)<br/>• Guarantees host machine integrity while granting full workspace autonomy", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>13.3 &nbsp; Subprocess Execution Safety</b>", styles["RepSection"]))
    story.append(Paragraph("• Enforces a rigid 30-second execution timeout on all child processes<br/>• Captures stdout and stderr streams independently<br/>• Restricts execution strictly to regular Python (.py) files", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 13.1: Security Containment Metrics and Validation Boundaries</b>", styles["RepSubSection"]))
    sec_metrics = [
        [Paragraph("<b>Security Feature</b>", styles["RepTableHeader"]), Paragraph("<b>Enforcement Point</b>", styles["RepTableHeader"]), Paragraph("<b>Host Protection Guarantee</b>", styles["RepTableHeader"])],
        [Paragraph("Path Sanitization", styles["RepTableCellBold"]), Paragraph("call_function.py", styles["RepTableCell"]), Paragraph("Zero unauthorized directory escapes", styles["RepTableCell"])],
        [Paragraph("Timeout Enforcement", styles["RepTableCellBold"]), Paragraph("run_python_file.py", styles["RepTableCell"]), Paragraph("Guaranteed termination of runaway processes", styles["RepTableCell"])],
        [Paragraph("Buffer Capping", styles["RepTableCellBold"]), Paragraph("get_file_content.py", styles["RepTableCell"]), Paragraph("Max 2,000 characters per file read", styles["RepTableCell"])],
    ]
    t_sec_m = Table(sec_metrics, colWidths=[130, 160, 214])
    t_sec_m.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_sec_m)
    story.append(PageBreak())

def page_53_chapter_13_p2(story, styles):
    story.append(Paragraph("<b>13.4 &nbsp; Cross-Platform Desktop GUI Integration</b>", styles["RepSection"]))
    story.append(Paragraph("• Interactive PyQt6 / CustomTkinter desktop interface<br/>• Real-time workspace file tree explorer with live change synchronization<br/>• Side-by-side visual code diff viewer with developer approval controls<br/>• Asynchronous worker threads preventing UI stutter during LLM inference", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>13.5 &nbsp; Robust Token Management & Error Containment</b>", styles["RepSection"]))
    story.append(Paragraph("• 2,000-character truncation ceiling on file reads to preserve token budget<br/>• Truncation warnings signal the model to inspect specific line ranges<br/>• Hard 20-iteration boundary eliminates infinite loop runaway costs", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>13.6 &nbsp; Extensible Tool Architecture</b>", styles["RepSection"]))
    story.append(Paragraph("• Centralized function_map enables adding new tools in minutes<br/>• Clear separation between LLM communication and filesystem operations<br/>• Comprehensive unit test coverage for each individual tool handler", styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 13.2: Comprehensive Feature Matrix and System Capabilities</b>", styles["RepSubSection"]))
    feat_matrix = [
        [Paragraph("<b>Capability</b>", styles["RepTableHeader"]), Paragraph("<b>Implementation Mechanism</b>", styles["RepTableHeader"]), Paragraph("<b>Developer Value</b>", styles["RepTableHeader"])],
        [Paragraph("Autonomous Editing", styles["RepTableCellBold"]), Paragraph("write_file with os.makedirs", styles["RepTableCell"]), Paragraph("Zero manual boilerplate creation", styles["RepTableCell"])],
        [Paragraph("Sandboxed Testing", styles["RepTableCellBold"]), Paragraph("subprocess.run(timeout=30)", styles["RepTableCell"]), Paragraph("Immediate automated verification", styles["RepTableCell"])],
        [Paragraph("Visual Review", styles["RepTableCellBold"]), Paragraph("PyQt6 Unified Diff Modal", styles["RepTableCell"]), Paragraph("Total sovereignty over repository edits", styles["RepTableCell"])],
        [Paragraph("Token Economy", styles["RepTableCellBold"]), Paragraph("2,000-char read truncation", styles["RepTableCell"]), Paragraph("Cost-effective high-speed inference", styles["RepTableCell"])],
    ]
    t_fm = Table(feat_matrix, colWidths=[120, 180, 204])
    t_fm.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_fm)
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>13.7 &nbsp; Extensibility Guidelines for Developers</b>", styles["RepSubSection"]))
    story.append(Paragraph("To add custom domain tools (e.g., Git branch helpers, SQL queries, or HTTP fetchers), developers simply declare a <code>types.FunctionDeclaration</code> in <code>call_function1.py</code> and register the callable inside <code>function_map</code>.", styles["RepBody"]))
    story.append(PageBreak())

def page_54_chapter_14_p1(story, styles):
    story.append(Paragraph("<b>Chapter 14 Conclusion</b>", styles["RepChapTitle"]))
    story.append(Paragraph("<b>14.1 &nbsp; What We've Learned</b>", styles["RepSection"]))
    story.append(Paragraph("This documentation and project implementation has covered all key aspects of the Autonomous AI Coding Agent:", styles["RepBody"]))
    story.append(Spacer(1, 4))
    points = [
        "1. <b>Agent Architecture:</b> ReAct (Reason–Act–Observe) iterative execution loop",
        "2. <b>Project Structure:</b> Modular Python folder layout following industry standards",
        "3. <b>LLM Orchestration:</b> Google Gemini 2.5 Flash with native function declarations",
        "4. <b>Tool Dispatcher:</b> Dynamic function mapping and working directory injection",
        "5. <b>Filesystem Inspection:</b> Safe directory scanning and character-capped file reading",
        "6. <b>Workspace Modification:</b> Atomic file creation and directory structure building",
        "7. <b>Subprocess Execution:</b> Sandboxed Python script runner with 30s timeout guards",
        "8. <b>Security Sandboxing:</b> Strict path canonicalization preventing directory escape",
        "9. <b>Desktop UI:</b> Asynchronous desktop GUI with chat, file explorer, and diff viewer",
        "10. <b>Configuration:</b> Clean environment management using .env and pyproject.toml",
        "11. <b>Complete Flow:</b> End-to-end multi-turn bug diagnosis and automated test verification"
    ]
    for p in points:
        story.append(Paragraph(p, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 14.1: Summary of Core Competencies and Technical Milestones</b>", styles["RepSubSection"]))
    milestones = [
        [Paragraph("<b>Domain</b>", styles["RepTableHeader"]), Paragraph("<b>Competency Mastered</b>", styles["RepTableHeader"]), Paragraph("<b>Practical Deliverable</b>", styles["RepTableHeader"])],
        [Paragraph("Agentic AI", styles["RepTableCellBold"]), Paragraph("ReAct loop & Function Calling", styles["RepTableCell"]), Paragraph("Automated reasoning in main.py", styles["RepTableCell"])],
        [Paragraph("Systems Security", styles["RepTableCellBold"]), Paragraph("Sandbox Confinement", styles["RepTableCell"]), Paragraph("Zero-escape commonpath verification", styles["RepTableCell"])],
        [Paragraph("Desktop Software", styles["RepTableCellBold"]), Paragraph("Multi-threaded GUI", styles["RepTableCell"]), Paragraph("PyQt6 Chat, File Tree & Diff UI", styles["RepTableCell"])],
        [Paragraph("Process Automation", styles["RepTableCellBold"]), Paragraph("Subprocess Sandboxing", styles["RepTableCell"]), Paragraph("Isolated execution with 30s timeout", styles["RepTableCell"])],
    ]
    t_ms = Table(milestones, colWidths=[110, 180, 214])
    t_ms.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_ms)
    story.append(PageBreak())

def page_55_chapter_14_p2(story, styles):
    story.append(Paragraph("<b>14.2 &nbsp; Why This Project is Important</b>", styles["RepSection"]))
    story.append(Paragraph("<b>14.2.1 &nbsp; Learning Value</b>", styles["RepSubSection"]))
    bullets1 = [
        "• Hands-on mastery of cutting-edge LLM function calling and agentic workflows",
        "• Deep practical experience in systems security, path containment, and sandboxing",
        "• Mastery of asynchronous UI architectures (threading + GUI event queues)",
        "• Experience in robust error recovery and token-efficient context management",
        "• Practical exposure to financial data pipelines during the Bluestock internship"
    ]
    for b in bullets1:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>14.2.2 &nbsp; Real-World Application</b>", styles["RepSubSection"]))
    bullets2 = [
        "• Accelerating software development cycles through autonomous bug fixing",
        "• Automating repetitive test suite execution and test failure diagnosis",
        "• Enabling non-technical developers to edit and test software safely",
        "• Providing a blueprint for secure desktop AI coding companions"
    ]
    for b in bullets2:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>14.3 &nbsp; Next Steps for Enhancement</b>", styles["RepSection"]))
    story.append(Paragraph("<b>14.3.1 &nbsp; Possible Improvements</b>", styles["RepSubSection"]))
    improvs = [
        "1. <b>Multi-File Diff Engine:</b> Patching partial line edits instead of full file overwrites",
        "2. <b>Git Integration:</b> Automated branch creation, commit generation, and pull requests",
        "3. <b>Multi-Language Support:</b> Execution runners for JavaScript, Rust, C++, and Go",
        "4. <b>Semantic Code Search:</b> Vector embedding index for large multi-thousand-file codebases",
        "5. <b>Custom Docker Containers:</b> Full container isolation for untrusted external scripts",
        "6. <b>Interactive Debugger:</b> Stepping through runtime breakpoints with LLM explanation",
        "7. <b>Offline Local LLM Support:</b> Fallback to Ollama or local GGML models when offline",
        "8. <b>Session Export:</b> Saving conversation transcripts and diff logs as markdown reports",
        "9. <b>Voice Input:</b> Voice-to-text dictation for developer prompts",
        "10. <b>Standalone Desktop Installer:</b> Packaged .exe and .dmg installers via PyInstaller"
    ]
    for imp in improvs:
        story.append(Paragraph(imp, styles["RepBullet"]))
    story.append(PageBreak())

def page_56_chapter_14_p3(story, styles):
    story.append(Paragraph("<b>14.4 &nbsp; Final Thoughts</b>", styles["RepSection"]))
    story.append(Paragraph("The Autonomous AI Coding Agent is a complete, functional software application that demonstrates all fundamental concepts of agentic AI development. By understanding and building this system, you have mastered:", styles["RepBody"]))
    story.append(Spacer(1, 4))
    bullets = [
        "• How to structure an autonomous LLM agent professionally",
        "• How to implement structured function declarations and dynamic tool calling",
        "• How to manage filesystem operations and subprocess executions safely",
        "• How to prevent security vulnerabilities and directory traversal attacks",
        "• How to build responsive desktop development tools with live execution telemetry",
        "• How to follow software design patterns and industry best practices"
    ]
    for b in bullets:
        story.append(Paragraph(b, styles["RepBullet"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 14.2: Comprehensive Project Technology Stack Summary</b>", styles["RepSubSection"]))
    tech_stack = [
        [Paragraph("<b>Component</b>", styles["RepTableHeader"]), Paragraph("<b>Technology Used</b>", styles["RepTableHeader"]), Paragraph("<b>Version</b>", styles["RepTableHeader"]), Paragraph("<b>Purpose</b>", styles["RepTableHeader"])],
        [Paragraph("Core Runtime", styles["RepTableCellBold"]), Paragraph("Python", styles["RepTableCell"]), Paragraph("3.13+", styles["RepTableCell"]), Paragraph("Primary programming language", styles["RepTableCell"])],
        [Paragraph("LLM Model", styles["RepTableCellBold"]), Paragraph("Gemini 2.5 Flash", styles["RepTableCell"]), Paragraph("API", styles["RepTableCell"]), Paragraph("High-speed ReAct reasoning engine", styles["RepTableCell"])],
        [Paragraph("AI SDK", styles["RepTableCellBold"]), Paragraph("google-genai", styles["RepTableCell"]), Paragraph("1.12.1", styles["RepTableCell"]), Paragraph("Structured tool call interfaces", styles["RepTableCell"])],
        [Paragraph("Desktop GUI", styles["RepTableCellBold"]), Paragraph("PyQt6", styles["RepTableCell"]), Paragraph("6.7+", styles["RepTableCell"]), Paragraph("Cross-platform desktop application", styles["RepTableCell"])],
        [Paragraph("Packaging", styles["RepTableCellBold"]), Paragraph("uv / pip", styles["RepTableCell"]), Paragraph("Latest", styles["RepTableCell"]), Paragraph("Reproducible virtual environment", styles["RepTableCell"])],
    ]
    t_tech = Table(tech_stack, colWidths=[110, 130, 74, 190])
    t_tech.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_tech)
    story.append(Spacer(1, 5))
    story.append(Paragraph("This knowledge forms the foundation for building advanced artificial intelligence tools and autonomous systems in the future. Continue exploring AI agents, experiment with the codebase, and practice building intelligent developer tools to solidify your understanding.", styles["RepBody"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Happy coding!</b>", ParagraphStyle("hc", fontName="Helvetica-Bold", fontSize=13, leading=17, textColor=NAVY)))
    story.append(PageBreak())

def page_57_appendix_a(story, styles):
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>APPENDIX A – TRAINING CERTIFICATE</b>", ParagraphStyle("app_t", fontName="Helvetica-Bold", fontSize=15, leading=19, alignment=1, spaceAfter=15)))
    if os.path.exists(CERTIFICATE_PATH):
        story.append(Image(CERTIFICATE_PATH, width=504, height=356))
        story.append(Spacer(1, 15))
        cert_data = [
            [Paragraph("<b>Certificate Parameter</b>", styles["RepTableHeader"]), Paragraph("<b>Verified Training Record</b>", styles["RepTableHeader"])],
            [Paragraph("Student Name", styles["RepTableCellBold"]), Paragraph("DEV KUMAR PAL (Roll No. 2314092)", styles["RepTableCell"])],
            [Paragraph("Training Organization", styles["RepTableCellBold"]), Paragraph("Bluestock Fintech, Pune, Maharashtra", styles["RepTableCell"])],
            [Paragraph("Internship Role", styles["RepTableCellBold"]), Paragraph("Data Analyst Intern", styles["RepTableCell"])],
            [Paragraph("Internship Duration", styles["RepTableCellBold"]), Paragraph("28 May 2026 – 28 July 2026 (2 Months)", styles["RepTableCell"])],
            [Paragraph("Certificate Identifier", styles["RepTableCellBold"]), Paragraph("Certificate No. BFDA87555 &nbsp;|&nbsp; Issue Date: 28th July 2026", styles["RepTableCell"])],
            [Paragraph("Industry Mentor", styles["RepTableCellBold"]), Paragraph("Mr. Yash Kale, Bluestock Fintech", styles["RepTableCell"])],
        ]
        t_cert = Table(cert_data, colWidths=[160, 344])
        t_cert.setStyle(TableStyle([
            ('GRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f4f7fb")),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ]))
        story.append(t_cert)
    else:
        story.append(Paragraph("Certificate Image Not Found.", styles["RepBody"]))
