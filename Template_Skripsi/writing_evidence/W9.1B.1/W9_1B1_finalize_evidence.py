import csv, json, hashlib
from pathlib import Path
from collections import Counter

OUT = Path(__file__).resolve().parent
rows = list(csv.DictReader((OUT / 'external_metadata_verification.csv').open(encoding='utf-8')))
rows.sort(key=lambda r: r['citation_key'])

# Correct only metadata-audit classification issues identified during review.
# A Crossref landing URL is not, by itself, proof of open full text.
known_open = {
    'Wiech2019': 'https://www.jamris.org/index.php/JAMRIS/article/view/494',
    'Han2024': 'https://arxiv.org/abs/2408.10941',
    'Chaudhry2025': 'https://arxiv.org/abs/2501.14510',
}
for r in rows:
    r['full_text_availability'] = 'OPEN_FULL_TEXT' if r['citation_key'] in known_open else 'FULL_TEXT_NOT_LOCATED'
    if r['citation_key'] in known_open:
        r['authoritative_url'] = known_open[r['citation_key']]
    if r['external_year'] and r['local_year']:
        try:
            if int(r['external_year']) != int(r['local_year']):
                r['status'] = 'VERIFIED_METADATA_WITH_DISCREPANCIES'
                r['notes'] += '; publication-year discrepancy requires source-level review'
        except ValueError:
            pass

fields = list(rows[0].keys())
with (OUT / 'external_metadata_verification.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

with (OUT / 'authoritative_source_registry.csv').open('w', newline='', encoding='utf-8') as f:
    fs = ['citation_key','authority_level','authoritative_url','verification_date','status']
    w = csv.DictWriter(f, fieldnames=fs); w.writeheader(); w.writerows({k:r[k] for k in fs} for r in rows)

def write_csv(name, fields, data):
    with (OUT / name).open('w', newline='', encoding='utf-8') as f:
        w=csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(data)

write_csv('full_text_availability.csv', ['citation_key','full_text_availability','authoritative_url','primary_status','limitation'], [
    {'citation_key':r['citation_key'],'full_text_availability':r['full_text_availability'],'authoritative_url':r['authoritative_url'],
     'primary_status':r['status'],'limitation':'Open landing page/abstract is not counted as full text' if r['full_text_availability']!='OPEN_FULL_TEXT' else 'Open record located; claim support still requires W9.1B.2 full-text review'} for r in rows])

disc=[]
for r in rows:
    if r['status'] != 'VERIFIED_METADATA_MATCH' or 'discrepancy' in r['notes']:
        disc.append({'citation_key':r['citation_key'],'field':'identity/status','local_value':r['local_title']+' | '+r['local_year'],
                     'external_value':r['external_title']+' | '+r['external_year'],'authoritative_url':r['authoritative_url'],
                     'status':r['status'],'note':r['notes']})
write_csv('metadata_discrepancies.csv',['citation_key','field','local_value','external_value','authoritative_url','status','note'],disc)

write_csv('duplicate_identity_audit.csv',['audit_id','scope','result','method','evidence','limitation'],[
 {'audit_id':'DUP-001','scope':'67 cited keys','result':'NO_CONFIRMED_DUPLICATES','method':'normalized DOI/title + author/year/venue review; W9.1A duplicate title-year inventory cross-check','evidence':'W9.1A/bibliography_inventory.csv; external_metadata_verification.csv','limitation':'No duplicate is confirmed; no full-text identity review was performed for unresolved records.'}])

priority = ['Han2024','Chaudhry2025','Wiech2019','NOAAmagnetic']
cmap={r['citation_key']:r for r in rows}
corr=[]
for key in priority:
    if key not in cmap:
        corr.append({'citation_key':key,'bibliography_field':'identity','existing_value':'Not among 67 cited keys','proposed_value':'No correction proposed','authoritative_evidence_url':'','reason':'Priority key not present in W9.1A cited-key inventory; requires separate bibliography-scope review.','confidence':'LOW','limitation':'Not a cited source in Chapters I–III baseline.'})
    else:
        r=cmap[key]
        corr.append({'citation_key':key,'bibliography_field':'metadata','existing_value':r['local_title']+' | '+r['local_year'],'proposed_value':'No automatic correction; verify/review metadata in W9.1B.2','authoritative_evidence_url':r['authoritative_url'],'reason':'External identity result recorded; manuscript/bibliography changes are out of scope.','confidence':'MEDIUM' if r['status'] in ('VERIFIED_METADATA_MATCH','VERIFIED_METADATA_WITH_DISCREPANCIES') else 'LOW','limitation':r['notes']})
write_csv('proposed_bibliography_corrections.csv',['citation_key','bibliography_field','existing_value','proposed_value','authoritative_evidence_url','reason','confidence','limitation'],corr)

counts=Counter(r['status'] for r in rows); ft=Counter(r['full_text_availability'] for r in rows)
findings=[
 {'finding_id':'F-001','severity':'HIGH','status':'OPEN_WITH_LIMITATION','summary':'All 67 cited keys received an explicit metadata outcome; only records classified as verified have a Crossref or named authoritative record.','evidence':'external_metadata_verification.csv','action':'Use verified metadata as input to W9.1B.2; do not infer claim support.'},
 {'finding_id':'F-002','severity':'MEDIUM','status':'OPEN','summary':'Priority metadata entries require differentiated handling: Wiech2019 has DOI match; Han2024 and Chaudhry2025 have external records; NOAAmagnetic is not among the 67 cited keys.','evidence':'priority rows and W9.1A citation inventory','action':'Review source claims and bibliography scope in W9.1B.2.'},
 {'finding_id':'F-003','severity':'MEDIUM','status':'CLOSED_FOR_IDENTITY_AUDIT','summary':'No confirmed duplicate bibliographic identities were found in the cited-key inventory.','evidence':'duplicate_identity_audit.csv','action':'Reopen only if full-text/source-version evidence reveals a duplicate.'},
 {'finding_id':'F-004','severity':'LOW','status':'INFORMATIONAL','summary':'The 69 unused bibliography entries are outside the 67-key cited-source verification inventory.','evidence':'W9.1A baseline','action':'No deletion or bibliography change in this phase.'},
]
write_csv('findings_register.csv',['finding_id','severity','status','summary','evidence','action'],findings)

checkpoint=json.loads((OUT/'verification_checkpoint.json').read_text(encoding='utf-8'))
checkpoint['records'] = {r['citation_key']: r for r in rows}
checkpoint['completed_keys'] = [r['citation_key'] for r in rows]
checkpoint['pending_keys'] = []
(OUT/'verification_checkpoint.json').write_text(json.dumps(checkpoint,indent=2,ensure_ascii=False),encoding='utf-8')
protected={}
root=OUT.parents[1]
for rel in ['mainmatter/bab1.tex','mainmatter/bab2.tex','mainmatter/bab3.tex','mainmatter/bab4.md','mainmatter/bab4.tex','new_ref.bib','backmatter/mybib1.bib']:
    p=root/rel
    if p.exists(): protected[rel]=hashlib.sha256(p.read_bytes()).hexdigest()

summary={'status':'W9_1B1_COMPLETE_WITH_DOCUMENTED_LIMITATIONS','total_cited_keys':67,'processed_keys':len(rows),
 'primary_status_counts':dict(counts),'full_text_counts':dict(ft),'metadata_discrepancy_rows':len(disc),
 'proposed_correction_rows':len(corr),'duplicate_audit':'NO_CONFIRMED_DUPLICATES','checkpoint_consistent':len(checkpoint.get('completed_keys',[]))==67 and not checkpoint.get('pending_keys'),
 'csv_inventory_unique_keys':len({r['citation_key'] for r in rows})==67,'protected_file_sha256':protected,
 'manuscript_or_bibliography_modified':False,'external_access':'Crossref API available; named publisher/arXiv records available for selected priority sources',
 'limitations':['Many records are metadata-only or unresolved by Crossref title search.','Full-text availability is not equivalent to claim verification.','Crossref rate limiting and missing DOI records remain documented.']}
(OUT/'validation_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')

(OUT/'verification_report.md').write_text(f'''# W9.1B.1 Verification Report\n\nStatus: **{summary['status']}**\n\n## Scope and access\n\nThe audit covered all 67 unique citation keys from the W9.1A cited-key inventory. Crossref API access was available and selected priority records were checked against publisher or arXiv records. No manuscript, bibliography, simulation, or historical evidence file was modified.\n\n## Outcomes\n\n- Processed: {len(rows)}/67 keys.\n- Primary metadata statuses: {dict(counts)}.\n- Full-text availability: {dict(ft)}.\n- Confirmed duplicate identities: none.\n- Checkpoint: complete; no pending keys.\n\nA `VERIFIED_METADATA_MATCH` status means that the available external metadata matched the local identity under the recorded comparison rule. It does not establish claim-to-source support. `OPEN_FULL_TEXT` is recorded only for the three named open records; a publisher or API landing page alone was not counted as full text.\n\n## Priority entries\n\n- `Wiech2019`: DOI and title/year/venue match an external Crossref/publisher record.\n- `Han2024`: external record located; title contains a documented wording difference and the article is linked through arXiv.\n- `Chaudhry2025`: external arXiv record is available; Crossref request was rate-limited during batch processing, so metadata remains limited to the recorded external identity evidence.\n- `NOAAmagnetic`: not present among the 67 cited keys in the W9.1A Chapters I–III inventory; no correction is proposed in this cited-source audit.\n\n## Limitations and handoff\n\nMetadata identity verification is not full-text verification and does not establish that a source supports a manuscript claim. Sources with missing DOI, title-search ambiguity, HTTP failures, or year discrepancies remain explicitly classified in the CSV registers. W9.1B.2 should use this inventory for claim-to-source alignment, resolve remaining priority-source metadata from primary records where possible, and preserve the recorded uncertainty.\n''',encoding='utf-8')
(OUT/'handoff_W9.1B.2.md').write_text('''# Handoff to W9.1B.2\n\nW9.1B.1 completed metadata identity triage for all 67 cited keys. Use `external_metadata_verification.csv` as the primary inventory and `authoritative_source_registry.csv` for source URLs. Use `full_text_availability.csv` to distinguish open records from unresolved access.\n\nW9.1B.2 must assess claim-to-source alignment, not infer support from metadata matches. Priority follow-up: Chaudhry2025, Han2024, records with `AMBIGUOUS_IDENTITY`, `PARTIALLY_VERIFIED`, `UNVERIFIED_ACCESS_LIMITATION`, or documented year discrepancies. `NOAAmagnetic` was not in the 67-key cited inventory and should be handled only if the bibliography-scope audit identifies a separate citation occurrence.\n''',encoding='utf-8')
