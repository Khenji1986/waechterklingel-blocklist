# Wächterklingel – Blockliste

Automatisch gepflegte Basis-Blockliste für die App **Wächterklingel**.

- Quelle: [Maßnahmenliste der Bundesnetzagentur](https://www.bundesnetzagentur.de/DE/Vportal/TK/Aerger/Aktuelles/Maßnahmen/artikel_RM.html) (Rufnummernmissbrauch, § 123 TKG) – öffentliche Behördendaten.
- Eine GitHub-Action läuft **monatlich** (`.github/workflows/update.yml`), lädt das offizielle PDF, extrahiert die abgeschalteten Rufnummern und schreibt sie nach `blocklist.txt`.
- Die App holt sich ausschließlich `blocklist.txt` (reiner Text) – kein PDF-Parsing auf dem Gerät.

Format: eine Rufnummer je Zeile, Zeilen mit `#` sind Kommentare.
