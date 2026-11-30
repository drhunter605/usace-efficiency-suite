"""
Weekly self-healing catalog refresher for USACE Publications (ER / EM / EP).
Uses Playwright (real headless Chromium) so Akamai WAF does not 403 block it,
extracts active publication numbers, titles, dates, and direct PDF URLs,
and writes a lightweight hub4_district_utility/usace_catalog.json.
"""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

COLLECTIONS = [
    ("Engineer Regulations", "https://www.publications.usace.army.mil/USACE-Publications/Engineer-Regulations/"),
    ("Engineer Manuals", "https://www.publications.usace.army.mil/USACE-Publications/Engineer-Manuals/"),
    ("Engineer Pamphlets", "https://www.publications.usace.army.mil/USACE-Publications/Engineer-Pamphlets/"),
]

OUT_PATH = Path(__file__).resolve().parents[1] / "hub4_district_utility" / "usace_catalog.json"


def infer_category(num: str, title: str) -> str:
    t = (num + " " + title).lower()
    if "385-" in t or "safety" in t or "accident" in t:
        return "Safety"
    if any(k in t for k in ("1110-2-", "1130-2-520", "1130-2-530", "1165-2-216", "500-1-", "dam", "levee", "lock", "navigation", "flood", "dredg", "ice", "water control")):
        return "Locks, Dams & Water"
    if any(k in t for k in ("415-1-", "1180-1-", "715-1-", "construction", "contract", "submittal", "cpars", "quality")):
        return "Construction & Contracting"
    if any(k in t for k in ("5-1-", "37-1-", "1105-2-", "budget", "cefms", "cost", "planning", "finance")):
        return "Project Mgmt & Finance"
    if any(k in t for k in ("200-2-", "1130-2-540", "1145-2-", "nepa", "environment", "regulatory", "wetland")):
        return "Environmental & Regs"
    if any(k in t for k in ("405-1-", "1130-2-550", "1130-2-500", "real estate", "recreation", "maintenance")):
        return "Real Estate & Rec"
    return "USACE Publications"


def scrape_catalog():
    seen = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/128.0.0.0 Safari/537.36")
        for label, url in COLLECTIONS:
            print(f"Fetching {label}: {url}")
            page.goto(url, wait_until="networkidle", timeout=60000)
            rows = page.evaluate("""() => {
                const out = [];
                document.querySelectorAll('table tr').forEach(tr => {
                    const cells = Array.from(tr.querySelectorAll('td')).map(td => td.innerText.trim());
                    const pdfLink = tr.querySelector('a[href*=".pdf"], a[href*="Portals/76"]');
                    if (cells.length >= 2 && pdfLink) {
                        out.push({
                            num: cells[0],
                            title: cells[1],
                            date: cells[2] || "",
                            pdfUrl: pdfLink.href
                        });
                    }
                });
                return out;
            }""")
            print(f"  Found {len(rows)} rows")
            for r in rows:
                num = re.sub(r"\s+", " ", r["num"]).strip()
                if not num or len(num) > 32:
                    continue
                key = re.sub(r"[^A-Z0-9]", "", num.upper())
                seen[key] = {
                    "num": num,
                    "cat": infer_category(num, r["title"]),
                    "title": r["title"],
                    "desc": f"Official HQ USACE {label[:-1]} ({r['date']})." if r["date"] else f"Official HQ USACE {label[:-1]}.",
                    "tags": f"{label.lower()} {r['title'].lower()}",
                    "pdfUrl": r["pdfUrl"],
                    "updatedAt": r["date"] or None,
                }
        browser.close()

    if not seen:
        raise RuntimeError("Zero publications extracted — skipping write so existing catalog is preserved.")

    payload = {
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "count": len(seen),
        "publications": sorted(seen.values(), key=lambda x: x["num"]),
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote {len(seen)} publications to {OUT_PATH}")


if __name__ == "__main__":
    scrape_catalog()
