

VULN_DETAILS = {
    "Missing CSP Header": {
        "impact": "High risk of Cross-Site Scripting (XSS) and data injection.",
        "fix": "Implement a 'Content-Security-Policy' header in your web server configuration.",
        "severity": "Medium"
    },
    "SQL Injection": {
        "impact": "CRITICAL: Attackers can steal your entire database or bypass login security.",
        "fix": "Use Parameterized Queries (Prepared Statements) and sanitize all user inputs.",
        "severity": "Critical"
    },
    "XSS Reflection": {
        "impact": "HIGH: Attackers can hijack user sessions and steal sensitive cookies.",
        "fix": "Sanitize user input and use proper Output Encoding (e.g., htmlspecialchars).",
        "severity": "High"
    },
    "Insecure Connection": {
        "impact": "Data sent over HTTP can be intercepted via Man-in-the-Middle attacks.",
        "fix": "Redirect all traffic to HTTPS and implement HSTS headers.",
        "severity": "Medium"
    },
    "Form Detected": {
        "impact": "HTML forms represent an attack surface for data injection and phishing.",
        "fix": "Ensure server-side validation is active for all fields discovered.",
        "severity": "Info"
    }
}

DEFAULT_ADVICE = {
    "impact": "Undocumented security risk detected during automated fuzzing.",
    "fix": "Conduct a manual code review of this endpoint following OWASP guidelines.",
    "severity": "Unknown"
}