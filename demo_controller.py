"""
Amp BankDemo - Demo Controller GUI
Shows progress, current step, and live Amp console output.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import subprocess
import threading
import time
import os
import ctypes
import webbrowser

# =================== CONFIGURATION ===================

BANKDEMO_PATH = r"C:\Users\danie\BankDemo"
SLIDES_PATH = r"C:\Users\danie\Documents\AmpBankDemo\slides.html"
AMP_EXE = r"C:\Users\danie\AppData\Roaming\npm\amp.cmd"
SLIDE_DISPLAY_TIME = 8
POST_PROMPT_PAUSE = 10
SECTION_SLIDE_TIME = 6

# =================== DEMO STEPS ===================

DEMO_STEPS = [
    {"slide": 0,  "type": "slide",  "pause": SECTION_SLIDE_TIME, "desc": "Title Slide",
     "detail": "Opening title — Amp for Banking"},
    {"slide": 1,  "type": "slide",  "pause": SLIDE_DISPLAY_TIME, "desc": "The Challenge",
     "detail": "Why banks need AI for legacy COBOL systems"},
    {"slide": 2,  "type": "slide",  "pause": SLIDE_DISPLAY_TIME, "desc": "What is Amp?",
     "detail": "Amp capabilities overview"},
    {"slide": 3,  "type": "slide",  "pause": SLIDE_DISPLAY_TIME + 4, "desc": "The Demo Project",
     "detail": "BankDemo by Rocket Software — real-world COBOL banking application from GitHub"},

    {"slide": 4,  "type": "slide",  "pause": SECTION_SLIDE_TIME, "desc": "Section 1: Comprehension",
     "detail": "Section header — Instant Codebase Comprehension"},
    {"slide": 5,  "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "Architecture Walkthrough",
     "detail": "Amp traces the 3-tier COBOL architecture and generates a diagram",
     "prompt": "Walk me through the architecture of this BankDemo COBOL application. Show me how a customer logs in, views their accounts, and transfers funds. Generate a mermaid diagram of the program call flow."},
    {"slide": 6,  "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "Data Structure Translation",
     "detail": "Amp explains the 6,144-byte COMMAREA to a Java developer",
     "prompt": "Explain the CBANKDAT.cpy copybook in sources/copybook/ - what does the 6,144-byte BANK-EVERYTHING structure contain? Make it understandable for a Java developer. Describe each major section."},
    {"slide": 7,  "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "Call Chain Mapping",
     "detail": "Amp maps all EXEC CICS LINK calls across 80+ programs",
     "prompt": "Create a mermaid diagram showing all program call chains in sources/cobol/core/ - which programs EXEC CICS LINK to which other programs. Trace every LINK statement."},

    {"slide": 8,  "type": "slide",  "pause": SECTION_SLIDE_TIME, "desc": "Section 2: Bug Detection",
     "detail": "Section header — Automated Bug & Risk Detection"},
    {"slide": 9,  "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "Bug Detection",
     "detail": "Amp reviews SBANK00P.cbl for bugs and typos",
     "prompt": "Review sources/cobol/core/SBANK00P.cbl for bugs, typos, code quality issues, and potential problems. Be thorough - this is a production banking system. List every finding with line numbers."},
    {"slide": 10, "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "Hidden Business Rules",
     "detail": "Amp finds buried rules in copybooks (PROBLEM-USER, GUEST, etc.)",
     "prompt": "Find any hidden or unusual business rules buried in the copybooks in sources/copybook/. Look for 88-level conditions, REDEFINES, and hardcoded values that might surprise a new developer."},
    {"slide": 11, "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "Security Audit",
     "detail": "Amp audits authentication flow for vulnerabilities",
     "prompt": "Do a security audit of the authentication flow. Check sources/cobol/core/SBANK10P.cbl, sources/cobol/core/BBANK10P.cbl, and sources/copybook/CBANKDAT.cpy for vulnerabilities like clear-text credentials, missing lockout, input validation gaps."},

    {"slide": 12, "type": "slide",  "pause": SECTION_SLIDE_TIME, "desc": "Section 3: Modernization",
     "detail": "Section header — Modernization Assistance"},
    {"slide": 13, "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "REST API Generation",
     "detail": "Amp generates OpenAPI spec from COBOL COMMAREA fields",
     "prompt": "Generate a REST API specification in OpenAPI/Swagger YAML format that wraps the BBANK30P account listing business logic in sources/cobol/core/BBANK30P.cbl. Map the COBOL COMMAREA fields from CBANKDAT.cpy to JSON request/response objects."},
    {"slide": 14, "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "VSAM to SQL Conversion",
     "detail": "Amp compares VSAM vs SQL data access modules",
     "prompt": "Compare the VSAM version at sources/cobol/data/vsam/DBANK03P.cbl with the SQL version at sources/cobol/data/sql/DBANK03P.cbl. Explain the differences and what it takes to convert VSAM data access to SQL."},

    {"slide": 15, "type": "slide",  "pause": SECTION_SLIDE_TIME, "desc": "Section 4: Documentation",
     "detail": "Section header — Documentation Generation"},
    {"slide": 16, "type": "prompt", "pause": POST_PROMPT_PAUSE,  "desc": "Documentation Suite",
     "detail": "Amp generates a full developer onboarding guide",
     "prompt": "Generate a developer onboarding guide for this BankDemo application. Include: architecture overview, how the three-tier pattern works (Screen/Business/Data), the COMMAREA data flow, key copybooks to know, and the screen navigation flow from login to fund transfer."},

    {"slide": 17, "type": "app",    "pause": 30,                  "desc": "The Result: Live App",
     "detail": "Opening the modernized banking app — live REST API + modern dashboard",
     "app_url": "http://127.0.0.1:8899"},
    {"slide": 18, "type": "slide",  "pause": SLIDE_DISPLAY_TIME, "desc": "ROI Slide",
     "detail": "Return on Investment comparison table"},
    {"slide": 19, "type": "slide",  "pause": SLIDE_DISPLAY_TIME, "desc": "Enterprise Features",
     "detail": "SOC 2, Zero Retention, Audit Trail, MCP, etc."},
    {"slide": 20, "type": "slide",  "pause": SECTION_SLIDE_TIME, "desc": "Closing",
     "detail": "Your COBOL Experts Retire. Their Knowledge Doesn't Have To."},
]

# =================== BROWSER CONTROL ===================

user32 = ctypes.windll.user32

def find_browser_hwnd():
    """Find the main browser window handle."""
    import ctypes.wintypes
    result = []
    def callback(hwnd, _):
        if user32.IsWindowVisible(hwnd):
            length = user32.GetWindowTextLengthW(hwnd)
            if length > 0:
                buf = ctypes.create_unicode_buffer(length + 1)
                user32.GetWindowTextW(hwnd, buf, length + 1)
                title = buf.value.lower()
                if any(b in title for b in ["edge", "chrome", "firefox", "amp for banking", "live demo"]):
                    result.append(hwnd)
        return True
    WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.wintypes.HWND, ctypes.wintypes.LPARAM)
    user32.EnumWindows(WNDENUMPROC(callback), 0)
    return result[0] if result else None

def send_right_arrow():
    """Send Right Arrow key to browser to advance slide."""
    hwnd = find_browser_hwnd()
    if hwnd:
        user32.SetForegroundWindow(hwnd)
        time.sleep(0.3)
        # VK_RIGHT = 0x27
        user32.keybd_event(0x27, 0, 0, 0)
        user32.keybd_event(0x27, 0, 2, 0)  # KEYEVENTF_KEYUP
        time.sleep(0.2)


# =================== GUI APPLICATION ===================

class DemoController:
    def __init__(self, root):
        self.root = root
        self.root.title("Amp BankDemo — Demo Controller")
        self.root.geometry("900x700")
        self.root.configure(bg="#0a0e27")
        self.root.attributes("-topmost", True)

        self.current_step = 0
        self.total_steps = len(DEMO_STEPS)
        self.running = False
        self.paused = False
        self.amp_process = None
        self.demo_thread = None

        self._build_ui()

    def _build_ui(self):
        # --- Top: Controls + Title bar ---
        ctrl_bar = tk.Frame(self.root, bg="#111633", padx=12, pady=8)
        ctrl_bar.pack(fill="x", padx=8, pady=(8, 0))

        tk.Label(ctrl_bar, text="⚡ AMP DEMO CONTROLLER", font=("Segoe UI", 12, "bold"),
                 fg="#00d9ff", bg="#111633").pack(side="left", padx=(0, 16))

        btn_style = {"font": ("Segoe UI", 11, "bold"), "width": 10, "relief": "flat",
                     "cursor": "hand2", "pady": 4}

        self.start_btn = tk.Button(ctrl_bar, text="▶ START", bg="#00d9ff", fg="#0a0e27",
                                   activebackground="#48cae4", command=self.start_demo, **btn_style)
        self.start_btn.pack(side="left", padx=3)

        self.pause_btn = tk.Button(ctrl_bar, text="⏸ PAUSE", bg="#ff9f43", fg="#0a0e27",
                                   activebackground="#ffb347", command=self.toggle_pause,
                                   state="disabled", **btn_style)
        self.pause_btn.pack(side="left", padx=3)

        self.skip_btn = tk.Button(ctrl_bar, text="⏭ SKIP", bg="#1e3a5f", fg="#e0e0e0",
                                  activebackground="#2a4a7f", command=self.skip_step,
                                  state="disabled", **btn_style)
        self.skip_btn.pack(side="left", padx=3)

        self.stop_btn = tk.Button(ctrl_bar, text="⏹ STOP", bg="#ff6b6b", fg="#ffffff",
                                  activebackground="#ff4444", command=self.stop_demo,
                                  state="disabled", **btn_style)
        self.stop_btn.pack(side="left", padx=3)

        self.timer_label = tk.Label(ctrl_bar, text="", font=("Consolas", 12),
                                    fg="#4a5568", bg="#111633")
        self.timer_label.pack(side="right", padx=8)

        # --- Status Panel ---
        top = tk.Frame(self.root, bg="#111633", padx=16, pady=10)
        top.pack(fill="x", padx=8, pady=(2, 4))

        self.step_label = tk.Label(top, text="Ready to start",
                                   font=("Segoe UI", 18, "bold"), fg="#ffffff", bg="#111633")
        self.step_label.pack(anchor="w", pady=(4, 2))

        self.detail_label = tk.Label(top, text="Press Start to begin the demo",
                                     font=("Segoe UI", 12), fg="#8892b0", bg="#111633")
        self.detail_label.pack(anchor="w")

        # Progress bar
        prog_frame = tk.Frame(top, bg="#111633")
        prog_frame.pack(fill="x", pady=(10, 4))

        self.progress_var = tk.DoubleVar(value=0)
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("cyan.Horizontal.TProgressbar",
                        troughcolor="#1e2a3a", background="#00d9ff",
                        darkcolor="#00d9ff", lightcolor="#00d9ff", bordercolor="#1e2a3a")
        self.progress_bar = ttk.Progressbar(prog_frame, variable=self.progress_var,
                                            maximum=100, style="cyan.Horizontal.TProgressbar")
        self.progress_bar.pack(fill="x", side="left", expand=True)

        self.progress_text = tk.Label(prog_frame, text="0 / 21", font=("Segoe UI", 11, "bold"),
                                      fg="#00d9ff", bg="#111633", width=10)
        self.progress_text.pack(side="right", padx=(10, 0))

        # --- Phase indicator ---
        mid = tk.Frame(self.root, bg="#0a0e27")
        mid.pack(fill="x", padx=8, pady=4)

        self.phase_label = tk.Label(mid, text="", font=("Consolas", 11),
                                    fg="#76c893", bg="#0d1117",
                                    anchor="w", padx=10, pady=6)
        self.phase_label.pack(fill="x")

        # --- Console output ---
        console_frame = tk.Frame(self.root, bg="#0d1117", padx=2, pady=2)
        console_frame.pack(fill="both", expand=True, padx=8, pady=(4, 8))

        tk.Label(console_frame, text=" AMP CONSOLE OUTPUT", font=("Consolas", 10, "bold"),
                 fg="#00d9ff", bg="#0d1117", anchor="w").pack(fill="x", padx=4, pady=(4, 0))

        self.console = scrolledtext.ScrolledText(
            console_frame, wrap="word", font=("Cascadia Code", 11),
            bg="#0d1117", fg="#e0e0e0", insertbackground="#00d9ff",
            selectbackground="#1e3a5f", relief="flat", borderwidth=0,
            state="disabled"
        )
        self.console.pack(fill="both", expand=True, padx=4, pady=4)

        # Console text tags
        self.console.tag_config("cyan", foreground="#00d9ff")
        self.console.tag_config("green", foreground="#76c893")
        self.console.tag_config("yellow", foreground="#ff9f43")
        self.console.tag_config("red", foreground="#ff6b6b")
        self.console.tag_config("dim", foreground="#4a5568")
        self.console.tag_config("white", foreground="#ffffff")
        self.console.tag_config("prompt_text", foreground="#79c0ff")

        self._skip_event = threading.Event()

    # ---------- Console helpers ----------

    def _log(self, text, tag="white"):
        self.console.configure(state="normal")
        self.console.insert("end", text + "\n", tag)
        self.console.see("end")
        self.console.configure(state="disabled")

    def _log_separator(self):
        self._log("─" * 80, "dim")

    def _clear_console(self):
        self.console.configure(state="normal")
        self.console.delete("1.0", "end")
        self.console.configure(state="disabled")

    # ---------- UI updates ----------

    def _update_step(self, step_idx, step):
        slide_num = step['slide'] + 1  # 1-based to match HTML counter
        pct = ((step_idx + 1) / self.total_steps) * 100
        self.progress_var.set(pct)
        self.progress_text.config(text=f"{slide_num} / {self.total_steps}")
        self.step_label.config(text=f"Slide {slide_num}:  {step['desc']}")
        self.detail_label.config(text=step["detail"])

    def _set_phase(self, text, color="#76c893"):
        self.phase_label.config(text=f"  {text}", fg=color)

    def _countdown(self, seconds, label="Next step"):
        """Blocking countdown with UI updates. Can be interrupted by skip."""
        for i in range(seconds, 0, -1):
            if not self.running:
                return
            if self._skip_event.is_set():
                self._skip_event.clear()
                return
            self._set_phase(f"{label} in {i}s...", "#4a5568")
            self.timer_label.config(text=f"{i}s")
            time.sleep(1)
        self.timer_label.config(text="")

    # ---------- Amp execution ----------

    def _run_amp(self, prompt):
        self._log_separator()
        self._log(f"❯ amp -x \"{prompt[:80]}...\"", "cyan")
        self._log("")
        self._set_phase("⚡ Amp is analyzing...", "#00d9ff")

        try:
            self.amp_process = subprocess.Popen(
                [AMP_EXE, "-x", prompt],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                cwd=BANKDEMO_PATH, text=True, bufsize=1,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            for line in iter(self.amp_process.stdout.readline, ""):
                if not self.running:
                    self.amp_process.kill()
                    return
                self.root.after(0, self._log, line.rstrip(), "white")

            self.amp_process.wait()
            self._log("")
            self._log("✓ Amp finished", "green")
            self._set_phase("✓ Amp analysis complete", "#76c893")

        except FileNotFoundError:
            self._log("ERROR: 'amp' not found. Install from https://ampcode.com/install", "red")
            self._set_phase("✗ Amp not found", "#ff6b6b")
        except Exception as e:
            self._log(f"ERROR: {e}", "red")
        finally:
            self.amp_process = None

    # ---------- Demo flow ----------

    def _demo_loop(self):
        slides_url = "file:///" + SLIDES_PATH.replace("\\", "/") + "#slide-0"
        self._log("Opening slides in browser...", "cyan")
        webbrowser.open(slides_url)
        time.sleep(4)

        browser_slide = 0  # Track what slide the browser is currently showing

        for idx, step in enumerate(DEMO_STEPS):
            if not self.running:
                break

            # Wait if paused
            while self.paused and self.running:
                self._set_phase("⏸ PAUSED — click Resume to continue", "#ff9f43")
                time.sleep(0.5)

            self.current_step = idx
            self.root.after(0, self._update_step, idx, step)

            target_slide = step["slide"]

            # Advance browser to match the target slide
            while browser_slide < target_slide:
                send_right_arrow()
                browser_slide += 1
                time.sleep(0.4)

            if browser_slide != 0 or idx != 0:
                self._log(f"\n→ Slide {target_slide + 1}: {step['desc']}", "cyan")

            # Bring controller back on top
            time.sleep(0.3)
            self.root.after(0, self.root.lift)
            self.root.after(0, self.root.focus_force)

            if step["type"] == "slide":
                self._set_phase(f"📺 Showing: {step['desc']}", "#00d9ff")
                self._log(f"📺 Slide {step['slide'] + 1}: {step['desc']}", "green")
                self._countdown(step["pause"], "Next slide")

            elif step["type"] == "prompt":
                self._set_phase(f"📋 Prompt slide shown — launching Amp in 3s...", "#ff9f43")
                self._log(f"\n📋 Slide {step['slide'] + 1}: {step['desc']}", "yellow")
                self._log(f"   {step['detail']}", "dim")
                time.sleep(3)

                self._clear_console()
                self._log(f"🔍 DEMO {step['desc'].upper()}", "cyan")
                self._log(f"   {step['detail']}", "dim")
                self._log("")

                self._run_amp(step["prompt"])

                self._countdown(step["pause"], "Next step")

            elif step["type"] == "app":
                self._set_phase(f"🚀 Opening modernized app...", "#76c893")
                self._log(f"\n🚀 Slide {step['slide'] + 1}: {step['desc']}", "green")
                self._log(f"   {step['detail']}", "dim")
                self._log(f"   Opening {step['app_url']}", "cyan")
                time.sleep(3)

                # Open the app in browser
                webbrowser.open(step["app_url"])
                self._log("")
                self._log("🏦 Modernized Banking App is now open in the browser", "green")
                self._log("   Walk through: Login → Dashboard → Accounts → Transfer → API Docs", "dim")
                self._set_phase(f"🏦 LIVE APP — Walk through the modernized banking dashboard", "#76c893")

                self._countdown(step["pause"], "Next slide")

        # Done
        self.running = False
        self._set_phase("🎬 DEMO COMPLETE", "#76c893")
        self._log_separator()
        self._log("🎬 Demo finished! Stop your recording.", "green")
        self.root.after(0, self._reset_buttons)

    # ---------- Button handlers ----------

    def start_demo(self):
        if self.running:
            return
        self.running = True
        self.paused = False
        self.start_btn.config(state="disabled")
        self.pause_btn.config(state="normal")
        self.skip_btn.config(state="normal")
        self.stop_btn.config(state="normal")
        self._clear_console()
        self._log("⚡ Amp BankDemo — Live Demo Started", "cyan")
        self._log_separator()

        self.demo_thread = threading.Thread(target=self._demo_loop, daemon=True)
        self.demo_thread.start()

    def toggle_pause(self):
        if not self.running:
            return
        self.paused = not self.paused
        if self.paused:
            self.pause_btn.config(text="▶ RESUME", bg="#76c893")
            self._log("⏸ Demo paused", "yellow")
        else:
            self.pause_btn.config(text="⏸  PAUSE", bg="#ff9f43")
            self._log("▶ Demo resumed", "green")

    def skip_step(self):
        self._skip_event.set()
        if self.amp_process:
            self.amp_process.kill()
        self._log("⏭ Skipping to next step...", "yellow")

    def stop_demo(self):
        self.running = False
        if self.amp_process:
            self.amp_process.kill()
        self._skip_event.set()
        self._log("⏹ Demo stopped", "red")
        self._reset_buttons()

    def _reset_buttons(self):
        self.start_btn.config(state="normal")
        self.pause_btn.config(state="disabled", text="⏸  PAUSE", bg="#ff9f43")
        self.skip_btn.config(state="disabled")
        self.stop_btn.config(state="disabled")


# =================== MAIN ===================

if __name__ == "__main__":
    root = tk.Tk()

    # Dark title bar on Windows 11
    try:
        from ctypes import windll
        DWMWA_USE_IMMERSIVE_DARK_MODE = 20
        windll.dwmapi.DwmSetWindowAttribute(
            int(root.wm_frame(), 16), DWMWA_USE_IMMERSIVE_DARK_MODE,
            ctypes.byref(ctypes.c_int(1)), ctypes.sizeof(ctypes.c_int)
        )
    except Exception:
        pass

    app = DemoController(root)
    root.mainloop()
