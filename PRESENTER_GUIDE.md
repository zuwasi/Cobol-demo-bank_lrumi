# Amp BankDemo — Presenter Cheat Sheet
### 21 Slides · ~25 min with live demos

---

## Slide 1 — Title
**On screen:** "Amp for Banking — AI-Powered Mainframe Intelligence"
**Say:** Welcome, today we'll see how Amp — an AI coding agent — can instantly understand, audit, and modernize a real COBOL banking application, live.

---

## Slide 2 — The Challenge Every Bank Faces
**On screen:** 5 key pain points (COBOL developer retirement, sparse docs, risky modernization)
**Say:** 80% of global banking runs on COBOL. Developers are retiring. Knowledge lives in people's heads. This is the problem Amp solves.

---

## Slide 3 — What is Amp?
**On screen:** Amp capabilities list (Opus 4.6, GPT-5.4, Oracle, Subagents, Threads)
**Say:** Amp is an AI coding agent that understands COBOL, JCL, BMS, SQL — all in one conversation. It has deep reasoning, parallel workers, and an enterprise audit trail.

---

## Slide 4 — The Demo Project: BankDemo
**On screen:** Two-column layout — what BankDemo is + codebase stats (80+ programs, 30+ copybooks, GitHub URL)
**Say:** We chose a real open-source COBOL banking app from Rocket Software on GitHub. 80+ programs, CICS transactions, dual VSAM/SQL backends. This is exactly what your team maintains.

---

## Slide 5 — Section Header: Instant Codebase Comprehension
**On screen:** Section 01 header with brain emoji
**Say:** Let's start. We'll point Amp at this codebase with zero context and see what it discovers.

---

## Slide 6 — Demo 1a: Architecture Walkthrough ⚡ LIVE
**On screen:** Prompt box + expected result. **Amp runs in terminal.**
**Say:** We're asking Amp to walk through the entire architecture — login flow, account listing, fund transfers. Watch the terminal — it's reading 200+ files and tracing the three-tier program chain in real time.
**Amp shows:** The SBANK→BBANK→DBANK call chain, 6,144-byte COMMAREA, and a Mermaid diagram.

---

## Slide 7 — Demo 1b: Data Structure Translation ⚡ LIVE
**On screen:** Prompt about CBANKDAT.cpy copybook. **Amp runs.**
**Say:** Now we ask Amp to explain that massive 6KB COMMAREA structure in terms a Java developer would understand. COMP-3 packed decimals, REDEFINES, 88-level conditions — all translated to plain English.

---

## Slide 8 — Demo 1c: Call Chain Mapping ⚡ LIVE
**On screen:** Prompt about EXEC CICS LINK chains. **Amp runs.**
**Say:** Amp traces every EXEC CICS LINK statement across all 80 programs and generates a dependency diagram. A new developer would spend 2 days doing this manually — Amp does it in under a minute.

---

## Slide 9 — Section Header: Automated Bug & Risk Detection
**On screen:** Section 02 header with bug emoji
**Say:** Now let's see what Amp finds when we ask it to look for problems.

---

## Slide 10 — Demo 2a: Bug Detection ⚡ LIVE
**On screen:** Prompt to review SBANK00P.cbl + finding cards (typo, GO TO spaghetti). **Amp runs.**
**Say:** We ask Amp to review the main entry controller for bugs. Watch — it finds a real typo in an ABEND message: "Inavlid" instead of "Invalid". It also flags non-structured GO TO statements. These are real findings in real code.

---

## Slide 11 — Demo 2b: Hidden Business Rules ⚡ LIVE
**On screen:** Prompt about copybook secrets + finding cards (PROBLEM-USER, GUEST). **Amp runs.**
**Say:** Here's where it gets interesting. Amp digs into the copybooks and finds hidden rules: any user ID starting with 'Z' is secretly flagged as a "problem user" — buried in an 88-level condition. There's also a hardcoded GUEST account. No documentation anywhere. Only Amp found this.

---

## Slide 12 — Demo 2c: Security Audit ⚡ LIVE
**On screen:** Prompt about auth flow + finding cards (clear-text PIN, no lockout). **Amp runs.**
**Say:** Now a security audit. Amp discovers the PIN is stored and transmitted in clear text through a 6KB shared memory area — the COMMAREA. And there's no account lockout after failed logins. Unlimited brute-force attempts. A security consultant would charge weeks for this — Amp did it in minutes.

---

## Slide 13 — Section Header: Modernization Assistance
**On screen:** Section 03 header with rocket emoji
**Say:** Amp doesn't just analyze — it helps you modernize. Let's generate actual code.

---

## Slide 14 — Demo 3a: REST API Generation ⚡ LIVE
**On screen:** Prompt about OpenAPI spec from BBANK30P. **Amp runs.**
**Say:** We ask Amp to generate an OpenAPI specification wrapping the COBOL business logic. It maps COMMAREA fields to JSON, handles COMP-3 decimal conversion, and produces a ready-to-use Swagger spec.

---

## Slide 15 — Demo 3b: VSAM to SQL Conversion ⚡ LIVE
**On screen:** Prompt comparing VSAM vs SQL versions. **Amp runs.**
**Say:** This codebase actually has both VSAM and SQL versions of its data programs. Amp compares them side by side and explains the transformation — EXEC CICS READ FILE becomes EXEC SQL SELECT. It can generate these conversions for any module.

---

## Slide 16 — Section Header: Documentation Generation
**On screen:** Section 04 header with book emoji
**Say:** The "tribal knowledge" problem — when your COBOL expert retires, the knowledge goes with them. Unless Amp captures it first.

---

## Slide 17 — Demo 4: Complete Documentation Suite ⚡ LIVE
**On screen:** Prompt about onboarding guide. **Amp runs.**
**Say:** We ask Amp to generate a complete developer onboarding guide. Architecture overview, data flow, screen navigation — a document that would take a senior developer 2-4 weeks to write manually. And it can be regenerated whenever the code changes — living documentation.

---

## Slide 18 — The Result: A Modern Banking App 🚀 APP LAUNCHES
**On screen:** COBOL→REST mapping table. **The modernized web app opens in browser.**
**Say:** And here's the result of everything Amp helped us build. A modern REST API with 6 endpoints, mapped directly from the COBOL program chains, with a modern web dashboard. Let me show you...
**Walk through the app:**
1. **Login** — Customer C0001, PIN 1234
2. **Dashboard** — notice the green-screen comparison at the bottom
3. **Accounts** — click an account to see transactions
4. **Transfer** — do a live transfer between accounts
5. **API Docs** — every endpoint shows its COBOL origin program

---

## Slide 19 — Return on Investment
**On screen:** ROI comparison table (Without Amp vs With Amp)
**Say:** Let's talk numbers. Understanding a new COBOL codebase goes from 2-5 days to 30 minutes. A security audit from 1-2 weeks to 1 hour. And knowledge transfer from months of shadowing to captured in shareable threads.

---

## Slide 20 — Enterprise-Ready for Banking
**On screen:** 8-card grid (SOC 2, Zero Retention, Audit Trail, IP Allowlisting, MCP, etc.)
**Say:** Amp is built for regulated industries. SOC 2 Type II certified, zero data retention in LLM inference, full audit trail through threads, IP allowlisting, per-user cost controls, and it works in VS Code, JetBrains, Neovim — plus CLI.

---

## Slide 21 — Closing
**On screen:** "Your COBOL Experts Retire. Their Knowledge Doesn't Have To."
**Say:** Your COBOL experts are retiring. Their knowledge doesn't have to go with them. Amp captures institutional knowledge, generates living documentation, finds hidden risks, and accelerates modernization — all in one tool. Visit ampcode.com. Thank you.

---

## Quick Reference — Demo Accounts
| Customer ID | PIN  | Name           |
|-------------|------|----------------|
| C0001       | 1234 | Sarah Mitchell |
| C0002       | 5678 | James Rivera   |
| C0003       | 9012 | Diana Chen     |

## Key Talking Points to Remember
- **"80 programs in under 60 seconds"** — emphasize speed
- **"Typo: Inavlid"** — a real bug in real code, gets a laugh
- **"Problem user starting with Z"** — undocumented, hidden in a copybook
- **"PIN in clear text through 6KB shared memory"** — security wake-up call
- **"2-4 weeks → 30 minutes"** — documentation generation ROI
- **"Green screen at the bottom"** — show the before/after in the app
- **"Every endpoint shows its COBOL origin"** — full traceability
