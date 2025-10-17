#!/usr/bin/env python3
"""
Verify medium and high level vulns
"""

import json
import sys
import os

def check_bandit_results():
    try:
        with open('bandit_results.json', 'r') as f:
            results = json.load(f)
        
        # Contar vulnerabilidades por severidade
        high_severity = 0
        medium_severity = 0
        low_severity = 0
        
        for issue in results.get('results', []):
            severity = issue.get('issue_severity', '').upper()
            confidence = issue.get('issue_confidence', '').upper()
            
            # Considerar apenas issues com alta confiança
            if confidence == 'HIGH':
                if severity == 'HIGH':
                    high_severity += 1
                    print(f"🚨 HIGH SEVERITY: {issue.get('issue_text')}")
                    print(f"   File: {issue.get('filename')}:{issue.get('line_number')}")
                    print(f"   Test: {issue.get('test_name')}")
                elif severity == 'MEDIUM':
                    medium_severity += 1
                    print(f"⚠️ MEDIUM SEVERITY: {issue.get('issue_text')}")
                elif severity == 'LOW':
                    low_severity += 1
        
        print(f"\n📊 Security Scan Summary:")
        print(f"   High Severity: {high_severity}")
        print(f"   Medium Severity: {medium_severity}")
        print(f"   Low Severity: {low_severity}")
        
        # Falhar o pipeline se houver vulnerabilidades de alta severidade
        if high_severity > 0:
            print(f"\n❌ Pipeline failed: {high_severity} high severity vulnerabilities found")
            sys.exit(1)
        elif medium_severity > 0:
            print(f"\n⚠️ Warning: {medium_severity} medium severity vulnerabilities found")
            print("Continuing pipeline...")
        else:
            print(f"\n✅ No high severity vulnerabilities found")
            
    except FileNotFoundError:
        print("Bandit results file not found")
        sys.exit(1)
    except json.JSONDecodeError:
        print("Error parsing Bandit results JSON")
        sys.exit(1)

if __name__ == '__main__':
    check_bandit_results()