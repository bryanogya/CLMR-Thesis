import csv, json, sys
from pathlib import Path
from datetime import date

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
A=ROOT/'writing_evidence'/'W9.1A'
B=ROOT/'writing_evidence'/'W9.1B.1'
BATCH_SIZE=10
batch=int(sys.argv[1]) if len(sys.argv)>1 else 1

def read(name, base=A):
    with (base/name).open(encoding='utf-8') as f: return list(csv.DictReader(f))
cit=read('citation_inventory.csv')
bib={r['citation_key']:r for r in read('bibliography_inventory.csv')}
meta={r['citation_key']:r for r in read('external_metadata_verification.csv',B)}
keys=sorted({r['citation_key'] for r in cit})
cp_path=OUT/'verification_checkpoint.json'
cp=json.loads(cp_path.read_text(encoding='utf-8')) if cp_path.exists() else {'batch_size':BATCH_SIZE,'total_sources':len(keys),'completed_source_keys':[],'pending_source_keys':keys,'completed_citation_occurrences':[],'records':{}}
pending=[k for k in keys if k not in cp.get('completed_source_keys',[])]
batch_keys=pending[:BATCH_SIZE]

def access(m):
    if not m: return 'SOURCE_IDENTITY_UNRESOLVED'
    if m['status'] in ('AMBIGUOUS_IDENTITY',): return 'SOURCE_IDENTITY_UNRESOLVED'
    if m['status']=='UNVERIFIED_ACCESS_LIMITATION': return 'SOURCE_INACCESSIBLE'
    return 'METADATA_ONLY'
def classify(text):
    t=text.lower()
    if any(x in t for x in ['persamaan','lyapunov','ackermann','reprojection','rmse','mre','kinematik','nonholonomik']): return 'SOURCE_DERIVED_EQUATION'
    if any(x in t for x in ['simulasi','implementasi','konfigurasi','penelitian ini','pengujian']): return 'IMPLEMENTATION_SPECIFIC_STATEMENT'
    return 'EXTERNAL_SCIENTIFIC_CLAIM'

for k in batch_keys:
    m=meta.get(k,{})
    occ=[r for r in cit if r['citation_key']==k]
    cp['records'][k]={'citation_key':k,'access_level':access(m),'status':m.get('status','UNVERIFIED_SOURCE_IDENTITY'),'occurrence_ids':[r['citation_id'] for r in occ], 'processed_date':str(date.today())}
cp['completed_source_keys']=sorted(cp['records'])
cp['pending_source_keys']=[k for k in keys if k not in cp['records']]
cp['completed_citation_occurrences']=sorted({o for rec in cp['records'].values() for o in rec['occurrence_ids']})
cp['last_batch']=batch
cp_path.write_text(json.dumps(cp,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'batch':batch,'processed_sources':batch_keys,'completed_sources':len(cp['completed_source_keys']),'pending_sources':len(cp['pending_source_keys']),'completed_occurrences':len(cp['completed_citation_occurrences'])},ensure_ascii=False))
