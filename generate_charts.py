import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Set high DPI and aesthetic fonts
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

def generate_midterm_chart():
    fig, ax = plt.subplots(figsize=(9.2, 5.2), dpi=300)
    
    phases = [
        ("Requirement Analysis & LLM Research", 1, 2, "completed"),
        ("Gemini API, Tools & Schema Design", 3, 4, "completed"),
        ("System Architecture & Security Sandbox", 5, 6, "completed"),
        ("Core Workspace Tools (FS, Read, Write)", 7, 8, "completed"),
        ("Execution Sandbox & CLI Agent Loop", 9, 10, "completed"),
        ("Desktop UI Design & Framework Setup", 11, 13, "in_progress", "55%"),
        ("Interactive Chat & File Tree GUI", 13, 15, "pending"),
        ("Execution Terminal & Diff Viewer", 15, 16, "pending"),
        ("Testing & Security Validation", 17, 18, "pending"),
        ("Desktop Packaging & GitHub Release", 19, 19, "pending"),
        ("Final Documentation & Report", 19, 20, "pending")
    ]
    
    y_positions = list(range(len(phases)-1, -1, -1))
    
    colors = {
        "completed": "#198754",   # Clean Green
        "in_progress": "#0d6efd", # Bright Blue
        "pending": "#c5d7f2"     # Soft light blue
    }
    
    for i, (name, start, end, status, *extra) in enumerate(phases):
        y = y_positions[i]
        duration = end - start + 1
        color = colors[status]
        bar = ax.barh(y, duration, left=start - 0.45, height=0.62, color=color, edgecolor="none", zorder=3)
        
        # Add labels inside bars
        if status == "completed":
            ax.text(start + duration/2 - 0.45, y, "Completed", ha="center", va="center", color="white", fontsize=6.8, fontweight="bold", zorder=4)
        elif status == "in_progress":
            pct = extra[0] if extra else "55%"
            ax.text(start + duration/2 - 0.45, y, pct, ha="center", va="center", color="white", fontsize=7.2, fontweight="bold", zorder=4)
        else:
            ax.text(start + duration/2 - 0.45, y, "Pending", ha="center", va="center", color="#3b5998", fontsize=6.5, zorder=4)

    # Red dashed status line at Week 11
    ax.axvline(x=11.0, color="#d9534f", linestyle="--", linewidth=1.5, zorder=5)
    ax.text(11.05, len(phases) - 0.15, "12 Oct 2026", color="#d9534f", fontsize=8, fontweight="bold", va="bottom", ha="left")

    ax.set_yticks(y_positions)
    ax.set_yticklabels([p[0] for p in phases], fontsize=8)
    ax.set_xticks(range(1, 21))
    ax.set_xticklabels([str(x) for x in range(1, 21)], fontsize=8)
    ax.set_xlabel("Week number (Week 1 = 3 Aug 2026)", fontsize=8.5, labelpad=8)
    ax.set_xlim(0.3, 21.2)
    ax.set_ylim(-0.8, len(phases) + 0.6)
    
    # Grid
    ax.xaxis.grid(True, linestyle=":", alpha=0.6, color="#cccccc", zorder=1)
    ax.set_axisbelow(True)
    
    # Spines styling
    for spine in ['top', 'right', 'left']:
        ax.spines[spine].set_visible(False)
    ax.spines['bottom'].set_color('#888888')
    
    # Legend
    leg_handles = [
        patches.Patch(facecolor="#198754", label="Completed"),
        patches.Patch(facecolor="#0d6efd", label="In progress"),
        patches.Patch(facecolor="#c5d7f2", label="Remaining")
    ]
    ax.legend(handles=leg_handles, loc="upper right", frameon=True, fontsize=8, facecolor="white", edgecolor="#e0e0e0")
    
    plt.tight_layout()
    plt.savefig("midterm_progress_chart.png", dpi=300)
    plt.close()
    print("midterm_progress_chart.png generated successfully.")

def generate_synopsis_flowchart():
    fig, ax = plt.subplots(figsize=(8.2, 3.8), dpi=300)
    ax.axis('off')
    
    # Draw flowchart similar to Figure 1 in sample
    # Rows:
    # Top Start badge
    # Row 1: (1) -> (2) -> (3)
    # Row 2: (6) <- (5) <- (4)
    # Row 3: (7) -> (8) -> (9)
    # Row 4: End badge <- (11) <- (10)
    
    # Start badge
    start_box = patches.FancyBboxPatch((0.5, 3.4), 2.2, 0.35, boxstyle="round,pad=0.08,rounding_size=0.15", facecolor="#198754", edgecolor="none")
    ax.add_patch(start_box)
    ax.text(1.6, 3.57, "START – 3 Aug 2026", color="white", weight="bold", fontsize=8.5, ha="center", va="center")
    
    steps = [
        # (id, title, sub, x, y, width, height, color)
        (1, "Requirement\nAnalysis & Study", "Wk 1–2", 0.5, 2.7, 2.0, 0.52, "#0d6efd"),
        (2, "Gemini API &\nTool Calling", "Wk 3–4", 3.1, 2.7, 2.0, 0.52, "#0d6efd"),
        (3, "Architecture &\nSecurity Sandbox", "Wk 5–6", 5.7, 2.7, 2.0, 0.52, "#0d6efd"),
        
        (4, "Core Workspace\nTools (FS/IO)", "Wk 7–8", 5.7, 1.9, 2.0, 0.52, "#0d6efd"),
        (5, "Subprocess Sandbox\n& CLI Agent Loop", "Wk 9–10", 3.1, 1.9, 2.0, 0.52, "#6f42c1"),
        (6, "Desktop UI Design\n& Architecture", "Wk 11–13", 0.5, 1.9, 2.0, 0.52, "#6f42c1"),
        
        (7, "Chat & Workspace\nExplorer GUI", "Wk 13–15", 0.5, 1.1, 2.0, 0.52, "#6f42c1"),
        (8, "Execution Terminal\n& Diff Viewer", "Wk 15–16", 3.1, 1.1, 2.0, 0.52, "#0dcaf0"),
        (9, "Testing & Security\nValidation", "Wk 17–18", 5.7, 1.1, 2.0, 0.52, "#0dcaf0"),
        
        (10, "Desktop Packaging\n& GitHub Release", "Wk 19", 5.7, 0.3, 2.0, 0.52, "#198754"),
        (11, "Final Report &\nDocumentation", "Wk 19–20", 3.1, 0.3, 2.0, 0.52, "#fd7e14"),
    ]
    
    for sid, title, sub, x, y, w, h, col in steps:
        box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.08", facecolor="white", edgecolor=col, linewidth=1.8)
        ax.add_patch(box)
        # ID badge
        id_badge = patches.Circle((x + 0.22, y + h/2), 0.16, facecolor=col, edgecolor="none")
        ax.add_patch(id_badge)
        ax.text(x + 0.22, y + h/2, str(sid), color="white", weight="bold", fontsize=7.5, ha="center", va="center")
        # Text
        ax.text(x + 1.12, y + h/2 + 0.08, title, color="#212529", weight="bold", fontsize=7, ha="center", va="center")
        # Sub badge
        sub_box = patches.FancyBboxPatch((x + 0.7, y + 0.05), 0.85, 0.14, boxstyle="round,pad=0.02,rounding_size=0.04", facecolor=col, edgecolor="none")
        ax.add_patch(sub_box)
        ax.text(x + 1.12, y + 0.12, sub, color="white", weight="bold", fontsize=6, ha="center", va="center")

    # Connectors (arrows)
    arrow_style = dict(arrowstyle="->,head_width=0.3,head_length=0.4", color="#495057", lw=1.3)
    # Start to 1
    ax.annotate("", xy=(1.5, 3.22), xytext=(1.5, 3.4), arrowprops=arrow_style)
    # 1 -> 2 -> 3
    ax.annotate("", xy=(3.1, 2.96), xytext=(2.5, 2.96), arrowprops=arrow_style)
    ax.annotate("", xy=(5.7, 2.96), xytext=(5.1, 2.96), arrowprops=arrow_style)
    # 3 down to 4
    ax.annotate("", xy=(6.7, 2.42), xytext=(6.7, 2.7), arrowprops=arrow_style)
    # 4 -> 5 -> 6
    ax.annotate("", xy=(5.1, 2.16), xytext=(5.7, 2.16), arrowprops=arrow_style)
    ax.annotate("", xy=(2.5, 2.16), xytext=(3.1, 2.16), arrowprops=arrow_style)
    # 6 down to 7
    ax.annotate("", xy=(1.5, 1.62), xytext=(1.5, 1.9), arrowprops=arrow_style)
    # 7 -> 8 -> 9
    ax.annotate("", xy=(3.1, 1.36), xytext=(2.5, 1.36), arrowprops=arrow_style)
    ax.annotate("", xy=(5.7, 1.36), xytext=(5.1, 1.36), arrowprops=arrow_style)
    # 9 down to 10
    ax.annotate("", xy=(6.7, 0.82), xytext=(6.7, 1.1), arrowprops=arrow_style)
    # 10 -> 11
    ax.annotate("", xy=(5.1, 0.56), xytext=(5.7, 0.56), arrowprops=arrow_style)
    # 11 -> End badge
    end_box = patches.FancyBboxPatch((0.5, 0.38), 2.0, 0.35, boxstyle="round,pad=0.08,rounding_size=0.15", facecolor="#dc3545", edgecolor="none")
    ax.add_patch(end_box)
    ax.text(1.5, 0.55, "END – 18 Dec 2026", color="white", weight="bold", fontsize=8.5, ha="center", va="center")
    ax.annotate("", xy=(2.5, 0.56), xytext=(3.1, 0.56), arrowprops=arrow_style)

    ax.set_xlim(0, 8.2)
    ax.set_ylim(0, 3.9)
    plt.tight_layout()
    plt.savefig("synopsis_flowchart.png", dpi=300)
    plt.close()
    print("synopsis_flowchart.png generated successfully.")

def generate_synopsis_gantt():
    fig, ax = plt.subplots(figsize=(8.5, 4.4), dpi=300)
    
    phases = [
        ("Requirement Analysis & Topic Study", 1, 2, "#1b365d", "W1–2"),
        ("Gemini API, Tools & Schema Design", 3, 4, "#1b365d", "W3–4"),
        ("System Architecture & Security Sandbox", 5, 6, "#29528f", "W5–6"),
        ("Project Setup & Workspace File Tools", 7, 7, "#29528f", "W7"),
        ("Subprocess Sandbox & CLI Agent Loop", 8, 10, "#6f42c1", "W8–10"),
        ("Desktop UI Design & Architecture", 11, 13, "#6f42c1", "W11–13"),
        ("Interactive Chat & File Tree GUI", 12, 14, "#6f42c1", "W12–14"),
        ("Execution Terminal & Diff Viewer", 15, 16, "#0dcaf0", "W15–16"),
        ("Testing & Bug Fixing", 17, 18, "#0dcaf0", "W17–18"),
        ("GitHub Update & Final Review", 19, 19, "#198754", "W19"),
        ("Documentation & Report", 19, 20, "#fd7e14", "W19–20")
    ]
    
    y_positions = list(range(len(phases)-1, -1, -1))
    
    for i, (name, start, end, col, tag) in enumerate(phases):
        y = y_positions[i]
        dur = end - start + 1
        ax.barh(y, dur, left=start - 0.45, height=0.58, color=col, edgecolor="none", zorder=3)
        ax.text(start + dur/2 - 0.45, y, tag, ha="center", va="center", color="white", fontsize=7.5, fontweight="bold", zorder=4)

    # Top month headers
    # Aug: W1-4, Sep: W5-8, Oct: W9-13, Nov: W14-17, Dec: W18-20
    ax.set_yticks(y_positions)
    ax.set_yticklabels([f"{idx+1}  {p[0]}" for idx, p in enumerate(phases)], fontsize=8)
    ax.set_xticks(range(1, 21))
    ax.set_xticklabels([str(x) for x in range(1, 21)], fontsize=8)
    ax.set_xlabel("Week number (Week 1 = 3 Aug 2026, Week 20 ends 18 Dec 2026)", fontsize=8.5, labelpad=8)
    ax.set_xlim(0.3, 21.2)
    ax.set_ylim(-0.8, len(phases))
    
    # Month headers above
    month_data = [("August", 1, 4), ("September", 5, 8), ("October", 9, 13), ("November", 14, 17), ("Dec", 18, 20)]
    for mname, mstart, mend in month_data:
        mid = (mstart + mend) / 2
        ax.text(mid, len(phases) - 0.2, mname, ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#333333")
    
    ax.xaxis.grid(True, linestyle=":", alpha=0.5, color="#b0b0b0", zorder=1)
    ax.set_axisbelow(True)
    
    for spine in ['top', 'right', 'left']:
        ax.spines[spine].set_visible(False)
    ax.spines['bottom'].set_color('#888888')
    
    plt.tight_layout()
    plt.savefig("synopsis_gantt.png", dpi=300)
    plt.close()
    print("synopsis_gantt.png generated successfully.")

if __name__ == "__main__":
    generate_midterm_chart()
    generate_synopsis_flowchart()
    generate_synopsis_gantt()
