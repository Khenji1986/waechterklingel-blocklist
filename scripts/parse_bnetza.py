#!/usr/bin/env python3
"""Lädt die Maßnahmenliste der Bundesnetzagentur und extrahiert die
abgeschalteten Rufnummern in eine einfache Textliste (eine Nummer je Zeile).

Reine öffentliche Behördendaten. Kein PDF-Parsing auf dem Handy – das
passiert hier, auf GitHubs Runner."""
import datetime
import re
import subprocess
import sys
import urllib.request

BASE = ("https://www.bundesnetzagentur.de/SharedDocs/Downloads/DE/Sachgebiete/"
        "Telekommunikation/Verbraucher/Rufnummernmissbrauch/Massnahmenlisten/")

def candidate_urls():
    year = datetime.date.today().year
    names = []
    for y in (year, year - 1):
        names.append(f"Ma%C3%9Fnahmenliste{y}.pdf?__blob=publicationFile")
    # bekannter funktionierender Stand als letzter Rückfall
    names.append("Ma%C3%9Fnahmenliste2025.pdf?__blob=publicationFile&v=102")
    return [BASE + n for n in names]

def download_pdf(path):
    for url in candidate_urls():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
            if data[:4] == b"%PDF" and len(data) > 50_000:
                open(path, "wb").write(data)
                print(f"Geladen: {url} ({len(data)} Bytes)")
                return True
        except Exception as e:
            print(f"Fehlschlag {url}: {e}", file=sys.stderr)
    return False

def main():
    pdf = "massnahmen.pdf"
    if not download_pdf(pdf):
        print("Kein PDF ladbar – bestehende Liste bleibt unverändert.", file=sys.stderr)
        sys.exit(1)
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"],
                         capture_output=True, text=True, check=True).stdout
    nums, seen = [], set()
    for n in re.findall(r"0\d{6,14}", txt):
        if n not in seen:
            seen.add(n); nums.append(n)
    if len(nums) < 500:
        print(f"Nur {len(nums)} Nummern – unplausibel, Abbruch.", file=sys.stderr)
        sys.exit(1)
    stamp = datetime.date.today().isoformat()
    with open("blocklist.txt", "w", encoding="utf-8") as f:
        f.write("# Wächterklingel – Basis-Blockliste\n")
        f.write("# Quelle: Maßnahmenliste der Bundesnetzagentur (Rufnummernmissbrauch)\n")
        f.write(f"# Stand: {stamp}  Nummern: {len(nums)}\n")
        for n in nums:
            f.write(n + "\n")
    print(f"Geschrieben: {len(nums)} Nummern, Stand {stamp}")

if __name__ == "__main__":
    main()
