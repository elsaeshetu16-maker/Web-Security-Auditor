Web Security Audit Framework v12.0

A modular Python-based security auditing tool designed for automated vulnerability discovery and risk assessment. The framework utilizes a "Soldier-Judge" architecture to deliver payloads to web endpoints and analyze server responses for security deviations

Technical Capabilities

- **Passive Protocol Analysis:** Evaluates HTTP response headers to identify missing defensive configurations, such as Content-Security-Policy (CSP).
- **Active Parameter Fuzzing:** Implements an extensive database of heavyweight SQL Injection (SQLi) payloads designed to trigger error-based signatures across multiple DBMS architectures (MySQL, PostgreSQL, Oracle, SQLite).
- **DOM Vector Analysis:** Utilizes BeautifulSoup to parse the Document Object Model (DOM) and test HTML forms for Reflected Cross-Site Scripting (XSS) vulnerabilities.
- **Resilient Handshake Engine:** Features high-timeout thresholds and customized User-Agent headers to ensure reliable connections across high-latency network environments.
- **Consolidated Reporting:** Generates dual-output artifacts, including a human-readable executive summary and a technical JSON forensic log for machine-level integration.

Architecture & Logic

The system is built on a modular design pattern to ensure scalability and separation of concerns:
- **Engine Layer:** Manages network requests, session persistence, and SSL verification bypass for internal auditing.
- **Detection Logic:** Employs heuristic signature matching against a pre-loaded database of database error strings and script reflections.
- **Knowledge Base (KB):** An externalized data module (`knowledge_base.py`) that maps technical findings to real-world impact and remediation steps.
- **Concurrency:** Leverages background threading to perform intensive fuzzer operations without interrupting the primary user interface.

 Installation & Setup

Prerequisites
- Python 3.10 or higher
- Required Libraries:
  ```bash
  pip install requests beautifulsoup4