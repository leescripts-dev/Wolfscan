import os
import re
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("VULNERS_API_KEY")

URL = "https://vulners.com/api/v3/search/lucene/"


def lookup_cves(product, version):
    """
    Lookup CVEs for a given product and version.

    Returns:
        [
            {
                "cve": "CVE-2024-6387",
                "title": "...",
                "severity": "HIGH",
                "score": 8.1,
                "url": "..."
            }
        ]
    """

    if not API_KEY:
        return []

    if not product or product == "-":
        return []

    if not version or version == "-":
        return []

    # Remove distro-specific suffixes
    version = version.split()[0]

    headers = {
        "X-Api-Key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "query": f'title:"{product}" AND "{version}"',
        "size": 10,
        "fields": [
            "id",
            "title",
            "description",
            "cvss"
        ]
    }

    try:
        response = requests.post(
            URL,
            headers=headers,
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if data.get("result") != "OK":
            return []

        search_results = data.get("data", {}).get("search", [])

        vulnerabilities = []
        seen_cves = set()

        for item in search_results:

            source = item.get("_source", {})

            title = source.get("title", "")
            description = source.get("description", "")

            cvss = source.get("cvss", {})

            cves = sorted(set(
                re.findall(
                    r"CVE-\d{4}-\d+",
                    title + " " + description
                )
            ))

            if not cves:
                continue

            for cve in cves:

                if cve in seen_cves:
                    continue

                seen_cves.add(cve)

                vulnerabilities.append({
                    "cve": cve,
                    "title": title,
                    "severity": cvss.get("severity", "Unknown"),
                    "score": cvss.get("score", "N/A"),
                    "url": source.get("vhref", "")
                })

        return vulnerabilities

    except requests.exceptions.RequestException:
        return []