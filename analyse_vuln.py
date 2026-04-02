import json
import sys


def analyser_vuln(fichier):
    with open(fichier) as f:
        data = json.load(f)

    print("--- Vulnerabilites critiques et hautes ---\n")

    for vuln in data["vulnerabilities"]:
        if vuln["severity"].lower() in ["critical", "high"]:
            print(f"[{vuln['severity'].upper()}] CVSS {vuln['cvss']} - {vuln['host']}")
            print(f"  {vuln['title']}")
            print(f"  Remediation : {vuln['remediation']}\n")


if __name__ == "__main__":
    analyser_vuln(sys.argv[1])