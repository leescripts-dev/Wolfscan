from cve_lookup import lookup_cves

results = lookup_cves("OpenSSH", "6.6.1p1")

for vuln in results:
    print("=" * 70)
    print("CVE       :", vuln["cve"])
    print("Severity  :", vuln["severity"])
    print("CVSS      :", vuln["score"])
    print("Title     :", vuln["title"])
    print("URL       :", vuln["url"])