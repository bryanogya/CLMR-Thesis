import csv, json, re, sys, time
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parent
BASE = OUT.parent / "W9.1A"
CHECKPOINT = OUT / "verification_checkpoint.json"
RESULTS = OUT / "external_metadata_verification.csv"
REGISTRY = OUT / "authoritative_source_registry.csv"
BATCH = int(sys.argv[1]) if len(sys.argv) > 1 else 1
BATCH_SIZE = 10

with (BASE / "bibliography_inventory.csv").open(encoding="utf-8") as f:
    bib = {row["citation_key"]: row for row in csv.DictReader(f)}
with (BASE / "citation_inventory.csv").open(encoding="utf-8") as f:
    keys = sorted({row["citation_key"] for row in csv.DictReader(f)})

if not CHECKPOINT.exists():
    checkpoint = {"batch_size": BATCH_SIZE, "total_keys": len(keys), "completed_keys": [], "pending_keys": keys, "last_batch": 0}
else:
    checkpoint = json.loads(CHECKPOINT.read_text(encoding="utf-8"))

def clean(text):
    return re.sub(r"[^a-z0-9]", "", (text or "").lower())

def get_json(url):
    req = Request(url, headers={"User-Agent": "W9.1B.1 bibliographic audit; mailto:thesis-audit@example.invalid"})
    with urlopen(req, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))

def local_year(value):
    m = re.search(r"(19|20)\d{2}", value or "")
    return int(m.group(0)) if m else None

def compare(key):
    row = bib[key]
    title = row.get("title", "").strip("{} ")
    year = local_year(row.get("year", ""))
    doi = row.get("doi", "").strip("{} ").strip()
    authority = "Crossref"
    url = ""
    status = "UNVERIFIED_ACCESS_LIMITATION"
    full_text = "FULL_TEXT_NOT_LOCATED"
    notes = ""
    external = {}
    try:
        if doi:
            url = "https://api.crossref.org/works/" + quote(doi, safe="/")
            external = get_json(url).get("message", {})
        else:
            query = quote(title)
            url = f"https://api.crossref.org/works?query.bibliographic={query}&rows=3"
            items = get_json(url).get("message", {}).get("items", [])
            target = clean(title)
            ranked = sorted(items, key=lambda item: SequenceMatcher(None, target, clean(item.get("title", [""])[0] if item.get("title") else "")).ratio(), reverse=True)
            external = ranked[0] if ranked else {}
        ext_title = external.get("title", [""])[0] if external.get("title") else ""
        ext_year = None
        for field in ("published-print", "published-online", "issued", "created"):
            values = external.get(field, {}).get("date-parts", [])
            if values and values[0]:
                ext_year = int(values[0][0])
                break
        title_score = SequenceMatcher(None, clean(title), clean(ext_title)).ratio() if ext_title else 0
        year_match = year is not None and ext_year is not None and abs(year - ext_year) <= 1
        if doi and external:
            status = "VERIFIED_METADATA_MATCH" if title_score >= 0.90 and year_match else "VERIFIED_METADATA_WITH_DISCREPANCIES"
        elif external and title_score >= 0.90 and year_match:
            status = "VERIFIED_METADATA_MATCH"
        elif external and title_score >= 0.75:
            status = "PARTIALLY_VERIFIED"
        elif external:
            status = "AMBIGUOUS_IDENTITY"
        else:
            status = "UNVERIFIED_SOURCE_NOT_LOCATED"
        notes = f"title_similarity={title_score:.3f}; local_year={year}; external_year={ext_year}"
        if external.get("URL") or external.get("link"):
            full_text = "OPEN_FULL_TEXT"
    except Exception as exc:
        status = "UNVERIFIED_ACCESS_LIMITATION"
        notes = str(exc)[:300]
    return {
        "citation_key": key, "status": status, "full_text_availability": full_text,
        "local_title": title, "local_authors": row.get("author", ""), "local_year": row.get("year", ""),
        "local_venue": row.get("venue", ""), "local_doi": doi,
        "external_title": external.get("title", [""])[0] if external.get("title") else "",
        "external_authors": "; ".join(a.get("family", "") for a in external.get("author", [])),
        "external_year": str(next((v[0][0] for v in [external.get(f, {}).get("date-parts", []) for f in ("published-print","published-online","issued","created")] if v and v[0]), "")),
        "external_venue": (external.get("container-title", [""])[0] if external.get("container-title") else ""),
        "external_doi": external.get("DOI", ""),
        "authoritative_url": url, "authority_level": authority,
        "verification_date": str(date.today()), "notes": notes,
    }

pending = [key for key in keys if key not in checkpoint["completed_keys"]]
# The checkpoint is the source of truth.  Each invocation consumes the next
# pending batch so that shrinking pending lists cannot skip records.
batch_keys = pending[:BATCH_SIZE]
records = checkpoint.get("records", {})
for key in batch_keys:
    records[key] = compare(key)
    time.sleep(0.2)
checkpoint["records"] = records
checkpoint["completed_keys"] = sorted(records)
checkpoint["pending_keys"] = [key for key in keys if key not in records]
checkpoint["last_batch"] = BATCH
CHECKPOINT.write_text(json.dumps(checkpoint, indent=2, ensure_ascii=False), encoding="utf-8")

fields = ["citation_key","status","full_text_availability","local_title","local_authors","local_year","local_venue","local_doi","external_title","external_authors","external_year","external_venue","external_doi","authoritative_url","authority_level","verification_date","notes"]
with RESULTS.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
    for key in sorted(records): writer.writerow(records[key])
with REGISTRY.open("w", newline="", encoding="utf-8") as f:
    fields2 = ["citation_key","authority_level","authoritative_url","verification_date","status"]
    writer = csv.DictWriter(f, fieldnames=fields2); writer.writeheader()
    for key in sorted(records):
        r = records[key]; writer.writerow({k:r[k] for k in fields2})

print(json.dumps({"batch": BATCH, "processed": batch_keys, "completed": len(records), "pending": len(checkpoint["pending_keys"])}, indent=2))

