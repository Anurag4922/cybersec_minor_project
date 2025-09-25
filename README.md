# Web Recon & Security Posture Scanner (Major Project)

**Short description:** A defensive tool for automated reconnaissance and security posture checks of web applications. It performs non-exploitative checks such as security headers, form detection, cookie attributes, and basic fingerprinting, then generates a Markdown report.  
**Intended use:** For **authorized** security assessments, bug bounty programs where you have permission, academic projects, and learning. **Do NOT** run this against systems you do not own or have explicit permission to test.

## Features
- Fetches pages and records HTTP headers and cookies
- Detects presence of HTML forms and input fields (potential injection/XSS touchpoints)
- Reports missing recommended security headers (CSP, HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy)
- Captures server and powered-by headers for fingerprinting
- Outputs a simple Markdown report and a JSON results file
- Example targets file for testing on localhost or deliberately vulnerable VMs (DVWA, Juice Shop)

## Files included
- `scanner.py` — main scanner script
- `report_generator.py` — converts results to a Markdown report
- `utils.py` — helper functions
- `requirements.txt` — Python dependencies
- `example_targets.txt` — suggested safe targets (use only authorized targets)
- `LICENSE` — MIT License
- `.gitignore` — typical ignores
- `sample_report.md` — example output

## Quick start (Python 3.10+)
1. Create a virtualenv: `python -m venv venv && source venv/bin/activate` (Linux/macOS) or `venv\Scripts\activate` (Windows)
2. Install dependencies: `pip install -r requirements.txt`
3. Edit `example_targets.txt` with authorized targets (or pass `--target` to the scanner)
4. Run: `python scanner.py --target https://example.com`
5. Report saved as `reports/<host>_report.md` and JSON results.

## Notes & Ethics
- This tool intentionally avoids destructive or exploit code. It's a reconnaissance and posture-checking tool.
- Always obtain written permission before scanning any system you do not own.
- Use this for learning, authorized assessments, or as a baseline for further development.

---
