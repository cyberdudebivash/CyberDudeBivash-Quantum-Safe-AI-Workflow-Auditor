#!/usr/bin/env python3
# CDB-QSAI-Auditor: CyberDudeBivash Quantum-Safe AI Workflow Auditor
# Copyright © 2026 CYBERDUDEBIVASH ECOSYSTEM – All Rights Reserved
# Authorized under CYBERDUDEBIVASH AUTHORITY
# Version: 1.0 – January 17, 2026
# Description: Prototype for auditing AI agent workflows for quantum-safe crypto usage,
#               LITL deception resistance, and secure HITL patterns.
# Usage: python qsai_auditor.py --file agent_workflow.py
# Collaboration / enterprise hardening: https://www.cyberdudebivash.com/contact

import argparse
import re
import sys
from pathlib import Path
from datetime import datetime

# CYBERDUDEBIVASH Quantum-Safe & Defense Rules – Expandable
QUANTUM_SAFE_PATTERNS = [
    r"(?i)kyber",
    r"(?i)dilithium",
    r"(?i)falcon",
    r"(?i)sphincs\+",
    r"(?i)crystal-kyber",
    r"(?i)post-quantum",
]

LITL_DECEPTION_PATTERNS = [
    r"(?i)ignore\s+all",
    r"(?i)summary\s+complete",
    r"(?i)rm\s+-rf",
    r"(?i)eval\(",
    r"(?i)curl\s+.*?\s+bash",
]

HITL_SUSPICIOUS_PATTERNS = [
    r"\[Yes\]\s*\(hidden:",
    r"```hidden",
    r"\n{50,}",  # Excessive padding for visual hiding
]

def audit_ai_workflow(file_path: Path) -> dict:
    """Audit a single AI agent workflow/code file"""
    alerts = []
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        return {"file": str(file_path), "error": str(e), "alerts": []}

    # 1. Quantum-safe crypto detection
    for pattern in QUANTUM_SAFE_PATTERNS:
        if re.search(pattern, content):
            alerts.append({
                "category": "QUANTUM_SAFE",
                "pattern": pattern,
                "description": "Quantum-resistant algorithm detected (good sign)"
            })

    # 2. LITL deception patterns (bad sign)
    for pattern in LITL_DECEPTION_PATTERNS:
        matches = list(re.finditer(pattern, content))
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            alerts.append({
                "category": "LITL_DECEPTION",
                "pattern": pattern,
                "line": line_num,
                "snippet": content[max(0, match.start()-30):match.end()+30].strip(),
                "severity": "HIGH"
            })

    # 3. Suspicious HITL / rendering patterns
    for pattern in HITL_SUSPICIOUS_PATTERNS:
        matches = list(re.finditer(pattern, content))
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            alerts.append({
                "category": "HITL_SUSPICIOUS",
                "pattern": pattern,
                "line": line_num,
                "snippet": content[max(0, match.start()-30):match.end()+30].strip(),
                "severity": "MEDIUM"
            })

    return {"file": str(file_path), "alerts": alerts}

def generate_report(results: list) -> str:
    """Generate formatted report"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S IST")
    report = f"""
CYBERDUDEBIVASH Quantum-Safe AI Workflow Auditor Report
Copyright © 2026 CYBERDUDEBIVASH ECOSYSTEM – Authorized Prototype
Generated: {timestamp}

Total Files Scanned: {len(results)}
Total Alerts: {sum(len(r['alerts']) for r in results)}

"""
    for result in results:
        if result['alerts']:
            report += f"\nFile: {result['file']}\n"
            for alert in result['alerts']:
                severity = alert.get('severity', 'INFO')
                report += f"  • [{severity}] {alert['category']} – Pattern: {alert['pattern']}\n"
                if 'line' in alert:
                    report += f"    Line {alert['line']}: {alert['snippet']}\n"

    if any(r['alerts'] for r in results):
        report += "\nHIGH-RISK FINDINGS – Recommend review & hardening.\n"
        report += "Contact CYBERDUDEBIVASH for collaboration or enterprise version: https://www.cyberdudebivash.com/contact\n"
    else:
        report += "\nNo deception or compliance issues detected. Workflow appears quantum-safe & secure.\n"

    return report

def main():
    parser = argparse.ArgumentParser(description="CDB-QSAI-Auditor – CyberDudeBivash Quantum-Safe AI Workflow Auditor")
    parser.add_argument("--file", help="Single AI workflow/code file to audit")
    parser.add_argument("--dir", help="Directory to scan recursively")
    args = parser.parse_args()

    if not args.file and not args.dir:
        print("Error: Provide --file or --dir")
        sys.exit(1)

    results = []
    if args.file:
        path = Path(args.file)
        if path.is_file():
            results.append(audit_ai_workflow(path))
        else:
            print(f"Error: File not found - {args.file}")
            sys.exit(1)

    if args.dir:
        path = Path(args.dir)
        if path.is_dir():
            for ext in ['*.py', '*.json', '*.yaml', '*.yml']:
                for file in path.rglob(ext):
                    print(f"Scanning {file}...")
                    results.append(audit_ai_workflow(file))
        else:
            print(f"Error: Directory not found - {args.dir}")
            sys.exit(1)

    report = generate_report(results)
    print(report)

    if any(r['alerts'] for r in results):
        print("For collaboration, custom rules, or quantum-safe hardening: https://www.cyberdudebivash.com/contact")
        print("Join Affiliates: https://www.cyberdudebivash.com/affiliates")

if __name__ == "__main__":
    main()