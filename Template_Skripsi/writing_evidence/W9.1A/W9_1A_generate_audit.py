import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAIN = ROOT / "mainmatter"
OUT = Path(__file__).resolve().parent
CHAPTERS = [MAIN / "bab1.tex", MAIN / "bab2.tex", MAIN / "bab3.tex"]
BIBS = [ROOT / "new_ref.bib", ROOT / "backmatter" / "mybib1.bib"]

def write_csv(name, fieldnames, rows):
    with (OUT / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def parse_bib(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    entries = []
    starts = list(re.finditer(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,", text))
    for index, match in enumerate(starts):
        end = starts[index + 1].start() if index + 1 < len(starts) else len(text)
        block = text[match.start():end]
        fields = {}
        for field_match in re.finditer(r"(?im)^\s*([A-Za-z][A-Za-z0-9_-]*)\s*=", block):
            field = field_match.group(1).lower()
            value_start = field_match.end()
            next_field = re.search(r"(?im)^\s*[A-Za-z][A-Za-z0-9_-]*\s*=", block[value_start:])
            value_end = value_start + next_field.start() if next_field else len(block)
            fields[field] = block[value_start:value_end].strip().rstrip(",}").strip()
        entries.append({"key": match.group(2).strip(), "type": match.group(1).lower(), "file": str(path), "fields": fields})
    return entries

entries = [entry for bib in BIBS for entry in parse_bib(bib)]
entry_by_key = {}
for entry in entries:
    entry_by_key.setdefault(entry["key"], entry)

citation_rows = []
for chapter in CHAPTERS:
    for line_number, line in enumerate(chapter.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for match in re.finditer(r"\\(?:parencite|textcite|cite|autocite|footcite)\{([^}]*)\}", line):
            for key in [part.strip() for part in match.group(1).split(",") if part.strip()]:
                entry = entry_by_key.get(key)
                citation_rows.append({
                    "citation_id": f"CIT-{len(citation_rows)+1:04d}",
                    "chapter": chapter.name, "line": line_number,
                    "command": match.group(0).split("{")[0].lstrip("\\"),
                    "citation_key": key, "resolved": "YES" if entry else "NO",
                    "bibliography_file": entry["file"] if entry else "",
                    "claim_excerpt": line.strip()[:500],
                })

used_keys = Counter(row["citation_key"] for row in citation_rows)
metadata_rows = []
for entry in entries:
    fields = entry["fields"]
    missing = sorted({"author", "title", "year"} - set(fields))
    if entry["type"] in {"article", "inproceedings", "incollection"} and not (fields.get("journal") or fields.get("booktitle")):
        missing.append("venue")
    metadata_rows.append({
        "citation_key": entry["key"], "entry_type": entry["type"], "bibliography_file": entry["file"],
        "author_present": "YES" if "author" in fields else "NO",
        "title_present": "YES" if "title" in fields else "NO",
        "year_present": "YES" if "year" in fields else "NO",
        "venue_present": "YES" if (fields.get("journal") or fields.get("booktitle") or fields.get("publisher")) else "NO",
        "doi_present": "YES" if "doi" in fields else "NO", "url_present": "YES" if "url" in fields else "NO",
        "volume_present": "YES" if "volume" in fields else "NO",
        "pages_or_article_number_present": "YES" if (fields.get("pages") or fields.get("number")) else "NO",
        "missing_required_fields": ";".join(missing),
    })

def write_if_rows(name, rows, fallback):
    write_csv(name, list(rows[0]) if rows else fallback, rows)

write_if_rows("citation_inventory.csv", citation_rows, ["citation_id"])
write_csv("bibliography_inventory.csv",
          ["citation_key","entry_type","bibliography_file","author","title","year","venue","doi","url"],
          [{"citation_key": e["key"], "entry_type": e["type"], "bibliography_file": e["file"],
            "author": e["fields"].get("author",""), "title": e["fields"].get("title",""),
            "year": e["fields"].get("year",""),
            "venue": e["fields"].get("journal", e["fields"].get("booktitle", e["fields"].get("publisher",""))),
            "doi": e["fields"].get("doi",""), "url": e["fields"].get("url","")} for e in entries])
write_if_rows("bibliography_metadata_audit.csv", metadata_rows, ["citation_key"])

alignment_rows = []
for row in citation_rows:
    alignment_rows.append({
        "alignment_id": f"AL-{len(alignment_rows)+1:04d}", "chapter": row["chapter"], "line": row["line"],
        "claim_excerpt": row["claim_excerpt"], "citation_key": row["citation_key"],
        "source_identity": row["citation_key"],
        "source_verification_status": "UNVERIFIED" if row["resolved"] == "YES" else "UNRESOLVED_KEY",
        "alignment_assessment": "NOT_FULL_TEXT_AUDITED",
        "severity": "HIGH" if row["resolved"] == "NO" else "MEDIUM",
        "limitation": "Full text/publisher verification not completed in W9.1A" if row["resolved"] == "YES" else "No matching bibliography entry",
    })
write_if_rows("claim_source_alignment.csv", alignment_rows, ["alignment_id"])

coverage_rows = [
    {"finding_id":"COV-001","chapter":"I-III","location":"all cited claim occurrences","finding":"Full-text source alignment remains unverified","severity":"HIGH","recommended_action":"Verify each source in W9.1B","status":"OPEN"},
    {"finding_id":"COV-002","chapter":"III","location":"camera calibration, homography, Monte Carlo methodology","finding":"Some methodological claims have no citation occurrence in Chapter III","severity":"MEDIUM","recommended_action":"Assess citation need and add only verified sources","status":"OPEN"},
    {"finding_id":"COV-003","chapter":"II","location":"MRE/RMSE definitions","finding":"Definitions are implementation-consistent; source attribution still requires full-text audit","severity":"MEDIUM","recommended_action":"Verify OpenCV and calibration references","status":"OPEN"},
]
write_csv("citation_coverage_findings.csv", list(coverage_rows[0]), coverage_rows)

verification_rows = []
for key in sorted(set(entry_by_key) | set(used_keys)):
    entry = entry_by_key.get(key)
    verification_rows.append({
        "source_id": key, "citation_key": key, "bibliography_entry_present": "YES" if entry else "NO",
        "local_metadata_status": "PRESENT" if entry else "MISSING",
        "external_verification_status": "UNVERIFIED" if entry else "UNRESOLVED",
        "verification_method": "Local bibliography parse only; no full-text claim verification",
        "limitation": "W9.1B required" if entry else "Missing bibliography entry",
    })
write_if_rows("source_verification_log.csv", verification_rows, ["source_id"])

unresolved = sorted({row["citation_key"] for row in citation_rows if row["resolved"] == "NO"})
unused = sorted(set(entry_by_key) - set(used_keys))
title_groups = defaultdict(list)
for entry in entries:
    title = re.sub(r"[^a-z0-9]", "", entry["fields"].get("title", "").lower())
    if title:
        title_groups[(title, entry["fields"].get("year",""))].append(entry["key"])
duplicate_reference_groups = [";".join(keys) for keys in title_groups.values() if len(keys) > 1]

findings = [
    {"finding_id":"F-001","severity":"HIGH","category":"source_verification","scope":"I-III","summary":f"{len(set(used_keys))} cited keys have not received full-text source verification","status":"OPEN","action":"Perform publisher/DOI/full-text verification in W9.1B"},
    {"finding_id":"F-002","severity":"MEDIUM","category":"metadata","scope":"bibliography","summary":f"{sum(1 for row in metadata_rows if row['missing_required_fields'])} entries lack one or more required local metadata fields","status":"OPEN","action":"Check entry type and complete applicable metadata"},
    {"finding_id":"F-003","severity":"MEDIUM","category":"duplicate_reference","scope":"bibliography","summary":f"{len(duplicate_reference_groups)} possible duplicate title-year groups found","status":"OPEN","action":"Confirm identity before consolidating keys"},
    {"finding_id":"F-004","severity":"INFO","category":"unused_entry","scope":"bibliography","summary":f"{len(unused)} bibliography entries are not cited in Chapters I-III","status":"INFO","action":"Review intentional template/future entries; do not delete automatically"},
]
if unresolved:
    findings.insert(0, {"finding_id":"F-000","severity":"HIGH","category":"citation_integrity","scope":"I-III","summary":f"Unresolved citation keys: {', '.join(unresolved)}","status":"OPEN","action":"Resolve or remove only after source review"})
write_csv("findings_register.csv", list(findings[0]), findings)

summary = {
    "status":"W9_1A_COMPLETE_WITH_DOCUMENTED_LIMITATIONS",
    "citation_occurrences":len(citation_rows), "unique_citation_keys":len(set(used_keys)),
    "resolved_citation_keys":len(set(used_keys)-set(unresolved)), "unresolved_citation_keys":unresolved,
    "bibliography_entries":len(entries), "unused_bibliography_entries":unused,
    "duplicate_reference_groups":duplicate_reference_groups, "audited_claim_occurrences":len(alignment_rows),
    "source_verification_counts":{"UNVERIFIED":len(set(used_keys)-set(unresolved)),"UNRESOLVED":len(unresolved),"VERIFIED_FULL_TEXT":0,"VERIFIED_METADATA_ONLY":0},
    "finding_counts":dict(Counter(row["severity"] for row in findings)),
    "notes":["No manuscript or bibliography files were modified","External source verification was not completed; W9.1B is required","AGENTS.md, repository README.md, and PROGRESS.md were not present at the thesis recovery root"],
}
(OUT / "validation_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

