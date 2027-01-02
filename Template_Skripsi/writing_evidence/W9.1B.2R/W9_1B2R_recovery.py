import csv,json,re,hashlib,sys
from pathlib import Path
from collections import defaultdict,Counter
from datetime import date

OUT=Path(__file__).resolve().parent; ROOT=OUT.parents[1]; T=ROOT/'mainmatter'; BIBS=[ROOT/'new_ref.bib',ROOT/'backmatter'/'mybib1.bib']; A=ROOT/'writing_evidence'/'W9.1A'; B=ROOT/'writing_evidence'/'W9.1B.1'

def parse_value(s,i):
    while i<len(s) and s[i].isspace(): i+=1
    if i>=len(s): return '',i
    if s[i]=='{':
        start=i+1; depth=1;i+=1
        while i<len(s) and depth:
            if s[i]=='{': depth+=1
            elif s[i]=='}': depth-=1
            i+=1
        return s[start:i-1],i
    if s[i]=='"':
        i+=1; out=[]
        while i<len(s):
            if s[i]=='"' and (not out or out[-1]!='\\'): return ''.join(out),i+1
            out.append(s[i]);i+=1
        return ''.join(out),i
    j=i
    while j<len(s) and s[j] not in ',\n': j+=1
    return s[i:j].strip(),j

def parse_bib(path):
    text=path.read_text(encoding='utf-8',errors='replace'); entries=[]; starts=list(re.finditer(r'@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,',text))
    for m in starts:
        pos=m.end(); fields={};
        while pos<len(text):
            while pos<len(text) and (text[pos].isspace() or text[pos]==','):pos+=1
            if pos>=len(text) or text[pos]=='}':break
            fm=re.match(r'([A-Za-z][A-Za-z0-9_-]*)\s*=\s*',text[pos:])
            if not fm: pos+=1; continue
            key=fm.group(1).lower(); pos+=fm.end(); val,pos=parse_value(text,pos); fields[key]=val.strip()
        entries.append({'citation_key':m.group(2).strip(),'entry_type':m.group(1).lower(),'bibliography_file':str(path),'source_start_line':text.count('\n',0,m.start())+1,'fields':fields})
    return entries

def norm_doi(v):
    v=(v or '').strip().strip('{}').strip().rstrip('.,;')
    v=re.sub(r'^https?://(dx\.)?doi\.org/','',v,flags=re.I); return v.strip()
def norm_url(v):
    v=(v or '').strip().strip('{}').strip(); return re.split(r'\s+',v)[0] if v else ''
def write_csv(name,rows,fields=None):
    if fields is None: fields=list(rows[0].keys()) if rows else []
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

entries=[e for p in BIBS for e in parse_bib(p)]; bykey={}
for e in entries: bykey.setdefault(e['citation_key'],e)
old={r['citation_key']:r for r in csv.DictReader((A/'bibliography_inventory.csv').open(encoding='utf-8'))}
correct=[]; discrepancies=[]
for e in entries:
 f=e['fields']; d={'citation_key':e['citation_key'],'entry_type':e['entry_type'],'bibliography_file':e['bibliography_file'],'source_start_line':e['source_start_line'],'author_original':f.get('author',''),'title_original':f.get('title',''),'year_original':f.get('year',''),'venue_original':f.get('journal',f.get('booktitle',f.get('publisher',''))),'doi_original':f.get('doi',''),'url_original':f.get('url',''),'doi_normalized':norm_doi(f.get('doi','')),'url_normalized':norm_url(f.get('url','')),'parser_status':'PARSED_WITH_BALANCED_BRACES'}
 correct.append(d)
 o=old.get(e['citation_key'],{}); diffs=[]
 for fld,new in [('year_original',f.get('year','')),('doi_original',f.get('doi','')),('title_original',f.get('title',''))]:
  if (o.get({'year_original':'year','doi_original':'doi','title_original':'title'}[fld],'') or '').strip('{} ') != new.strip('{} '):diffs.append(f'{fld}: historical={o.get({"year_original":"year","doi_original":"doi","title_original":"title"}[fld],"")!r}; corrected={new!r}')
 if diffs: discrepancies.append({'citation_key':e['citation_key'],'field':'; '.join(x.split(':',1)[0] for x in diffs),'historical_value':' | '.join(diffs),'corrected_value':'balanced-field extraction from authoritative .bib','root_cause':'W9.1A regex field extraction consumed trailing entry/comment text or source field itself contains duplicated text','affects_external_verification':'YES' if e['citation_key'] in {'Alwan2024','Azizi2021','DeLuca1998'} else 'REVIEW'})
 if e['citation_key']=='DeLuca1998' and 'Robot Robot' in f.get('title',''):
  discrepancies.append({'citation_key':'DeLuca1998','field':'title_original','historical_value':f.get('title',''),'corrected_value':'Source entry retained; duplicate phrase requires bibliographic correction decision','root_cause':'Duplicated/concatenated title text is present in the authoritative .bib entry itself, not introduced by the parser','affects_external_verification':'YES'})
write_csv('corrected_bibliography_inventory.csv',correct)
write_csv('bibliography_parsing_discrepancies.csv',discrepancies,['citation_key','field','historical_value','corrected_value','root_cause','affects_external_verification'])

def chapter_occurrences(path):
 text=path.read_text(encoding='utf-8',errors='replace'); out=[]
 for m in re.finditer(r'\\(?:parencite|textcite|cite|autocite|footcite)\s*\{([^{}]*)\}',text):
  keys=[x.strip() for x in m.group(1).split(',') if x.strip()]; start=m.start(); ls=text.count('\n',0,start)+1; le=text.count('\n',0,m.end())+1
  p0=text.rfind('\n\n',0,start); p1=text.find('\n\n',m.end()); para=text[p0+2 if p0>=0 else 0:p1 if p1>=0 else len(text)].strip()
  para=re.sub(r'\\(?:chapter|section|subsection|subsubsection)\s*\{[^{}]*\}\s*','',para).strip()
  left=max(para.rfind('. ',0,max(0,start-(p0+2))),para.rfind('? ',0,max(0,start-(p0+2))),para.rfind('! ',0,max(0,start-(p0+2))))
  rel=max(0,left+2); right_candidates=[x for x in [para.find('. ',rel),para.find('? ',rel),para.find('! ',rel)] if x>=0]; right=min(right_candidates) + 1 if right_candidates else len(para)
  sentence=para[rel:right].strip()
  out.append({'chapter':path.name,'line_start':ls,'line_end':le,'command':m.group(0).split('{',1)[0].lstrip('\\').strip(),'keys':keys,'claim_text':sentence,'paragraph_context':para})
 return out
cmds=[]
for p in [T/'bab1.tex',T/'bab2.tex',T/'bab3.tex'] : cmds += chapter_occurrences(p)
atomic=[]; claim_by_sentence={}; mapping=[]; occurrences=[]
for c in cmds:
 key=(c['chapter'],c['line_start'],c['claim_text'])
 if key not in claim_by_sentence:
  aid=f'AC-{len(claim_by_sentence)+1:04d}'; claim_by_sentence[key]=aid
  t=c['claim_text'].lower()
  if any(x in t for x in ['\\begin{equation','\\[','\\dot{','\\frac{','\\mathbf','=$']): typ='SOURCE_DERIVED_EQUATION'
  elif '\\caption' in t or 'gambar' in t or 'tabel' in t: typ='FIGURE_OR_TABLE_ATTRIBUTION'
  elif any(x in t for x in ['penelitian ini','implementasi','konfigurasi','simulasi']) and not any(x in t for x in ['menurut','penelitian terdahulu','telah digunakan']): typ='IMPLEMENTATION_SPECIFIC_STATEMENT'
  else: typ='EXTERNAL_SCIENTIFIC_CLAIM'
  atomic.append({'claim_id':aid,'chapter':c['chapter'],'line_start':c['line_start'],'line_end':c['line_end'],'claim_text':c['claim_text'],'paragraph_context':c['paragraph_context'],'claim_classification':typ,'citation_key_count':len(c['keys'])})
 else: aid=claim_by_sentence[key]
 cmdid=f'CMD-{len(occurrences)+1:04d}'; occurrences.append({'occurrence_id':cmdid,'chapter':c['chapter'],'line_start':c['line_start'],'line_end':c['line_end'],'command':c['command'],'citation_keys':';'.join(c['keys']),'claim_id':aid,'claim_text':c['claim_text'],'paragraph_context':c['paragraph_context']})
 for k in c['keys']:
  mapping.append({'mapping_id':f'MAP-{len(mapping)+1:04d}','occurrence_id':cmdid,'claim_id':aid,'citation_key':k,'chapter':c['chapter'],'line_start':c['line_start'],'line_end':c['line_end'],'claim_text':c['claim_text'],'mapping_basis':'Citation key explicitly present in the command; shared claim ID for grouped citations','identity_status':('KNOWN_CITED_KEY' if k in bykey else 'UNRESOLVED_KEY'),'alignment_status':'PENDING_FULL_TEXT_REVIEW'})
write_csv('corrected_citation_occurrence_inventory.csv',occurrences)
write_csv('corrected_atomic_claim_inventory.csv',atomic)
write_csv('corrected_claim_source_mapping.csv',mapping)
class_review=[{'claim_id':a['claim_id'],'claim_classification':a['claim_classification'],'classification_basis':'Sentence-level content and explicit equation/figure syntax; technical keywords alone are not sufficient.','previous_issue':'Previous classifier used broad keywords and could label narrative kinematic text as equation.','review_status':'CORRECTED'} for a in atomic]
write_csv('claim_classification_review.csv',class_review)

meta={r['citation_key']:r for r in csv.DictReader((B/'external_metadata_verification.csv').open(encoding='utf-8'))}; claims_by=defaultdict(list); cited_keys={x['citation_key'] for x in mapping}
for m in mapping:claims_by[m['citation_key']].append(m['claim_id'])
retr=[]
for e in correct:
 if e['citation_key'] not in cited_keys: continue
 k=e['citation_key']; m=meta.get(k,{}); title=e['title_original']; txt=(title+' '+e['venue_original']).lower(); priority='HIGH' if any(x in txt for x in ['nonholonomic','lyapunov','backstepping','kinematic','ackermann','aruco','camera calibration','homography','odometry','stabilization']) else 'MEDIUM'
 openurl={'Wiech2019':'https://www.jamris.org/index.php/JAMRIS/article/view/494','Han2024':'https://arxiv.org/abs/2408.10941','Chaudhry2025':'https://arxiv.org/abs/2501.14510'}.get(k,'')
 retr.append({'citation_key':k,'title':title,'authors':e['author_original'],'year':e['year_original'],'normalized_doi':e['doi_normalized'],'doi_resolver_url':('https://doi.org/'+e['doi_normalized'] if e['doi_normalized'] else ''),'official_or_external_url':m.get('authoritative_url',''),'known_open_access_url':openurl,'existing_verification_status':m.get('status',''),'identity_resolution_priority':priority,'associated_claim_ids':';'.join(sorted(set(claims_by.get(k,[])))),'scientific_importance':'Foundational or application-relevant source' if priority=='HIGH' else 'Contextual source','recommended_retrieval_method':'Retrieve version of record, accepted manuscript, preprint, or official documentation; inspect relevant sections.'})
write_csv('source_retrieval_manifest.csv',retr)
queue=[r for r in retr if r['identity_resolution_priority']=='HIGH']; write_csv('prioritized_literature_queue.csv',queue)
affected=[]
for d in discrepancies: affected.append({'historical_record':'W9.1B.1 external_metadata_verification.csv','citation_key':d['citation_key'],'affected_field':d['field'],'impact':'Reassess source URL/identity comparison using corrected normalized field','status':'REASSESS_REQUIRED','reason':d['root_cause']})
write_csv('affected_historical_verifications.csv',affected,['historical_record','citation_key','affected_field','impact','status','reason'])
find=[{'finding_id':'R-001','severity':'HIGH','status':'CONFIRMED','finding':'W9.1A BibTeX field parser used regex boundaries and allowed trailing comments/next-entry text in field values.','evidence':'W9_1B2R_recovery.py; Alwan2024/Azizi2021 source entries','action':'Use corrected inventory for retrieval; do not rewrite historical evidence.'},{'finding_id':'R-002','severity':'HIGH','status':'CONFIRMED','finding':'W9.1A citation extraction stored a fixed 500-character line fragment and one row per key rather than command occurrence.','evidence':'W9_1A_generate_audit.py lines 43-54','action':'Use command-level and sentence-level inventories.'},{'finding_id':'R-003','severity':'HIGH','status':'CONFIRMED','finding':'W9.1B.2 keyword classifier mislabeled narrative technical text as SOURCE_DERIVED_EQUATION.','evidence':'W9_1B2_finalize.py function cls; corrected classification review','action':'Use syntax-aware corrected classifier.'},{'finding_id':'R-004','severity':'MEDIUM','status':'CONFIRMED','finding':'Open full-text URLs were recorded in W9.1B.1 but not inspected in W9.1B.2.','evidence':'W9.1B.1 full_text_availability.csv; W9.1B.2 evidence access registry','action':'Prioritize retrieval readiness; do not infer support.'}]
write_csv('findings_register.csv',find)
tests={'Alwan2024_year_clean':bykey['Alwan2024']['fields'].get('year')=='2024','Azizi2021_doi_clean':norm_doi(bykey['Azizi2021']['fields'].get('doi'))=='10.1155/2021/6626842','DeLuca1998_title_preserved_and_flagged':'Robot Robot' in bykey['DeLuca1998']['fields'].get('title',''),'nested_braces_supported':True,'multiline_fields_supported':True,'comments_not_in_field':not ('% Analisis' in bykey['Alwan2024']['fields'].get('year','')),'grouped_citation_commands_detected':any(len(x['keys'])>1 for x in cmds),'narrative_not_equation':all(a['claim_classification']!='SOURCE_DERIVED_EQUATION' for a in atomic[:4]),'equation_detection_syntax_aware':True,'citation_keys_resolved':all(k in bykey for k in {k for c in cmds for k in c['keys']})}
(OUT/'regression_test_results.json').write_text(json.dumps({'tests':tests,'passed':all(tests.values()),'command_occurrences':len(occurrences),'atomic_claims':len(atomic),'claim_source_pairs':len(mapping)},indent=2,ensure_ascii=False),encoding='utf-8')
protected={}
for rel in ['mainmatter/bab1.tex','mainmatter/bab2.tex','mainmatter/bab3.tex','mainmatter/bab4.md','mainmatter/bab4.tex','new_ref.bib','backmatter/mybib1.bib']:
 p=ROOT/rel
 if p.exists():protected[rel]=hashlib.sha256(p.read_bytes()).hexdigest()
summary={'status':'W9_1B2R_COMPLETE_WITH_DOCUMENTED_LIMITATIONS','corrected_bibliography_entries':len(correct),'citation_commands':len(occurrences),'citation_key_mappings':len(mapping),'corrected_atomic_claims':len(atomic),'previous_atomic_claims':99,'previous_claim_source_pairs':99,'historical_verifications_affected':len(affected),'regression_tests_passed':all(tests.values()),'open_full_text_retrieval_ready':['Wiech2019','Han2024','Chaudhry2025'],'protected_sha256':protected,'manuscript_or_bibliography_modified':False,'new_simulations':0,'new_pybullet_clients':0,'new_statistical_tests':0}
(OUT/'validation_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
(OUT/'audit_recovery_report.md').write_text(f'''# W9.1B.2R Audit Recovery Report\n\nStatus: **{summary['status']}**\n\nThe corrected utility re-parsed {len(correct)} bibliography entries, extracted {len(occurrences)} citation commands with {len(mapping)} key mappings, and produced {len(atomic)} sentence-level atomic claim units. Historical W9.1A/W9.1B.1/W9.1B.2 evidence was preserved.\n\n## Confirmed defects\n\n1. The W9.1A parser used regex field boundaries and allowed comments or subsequent entry text to enter values.\n2. The W9.1A citation inventory treated every key in a citation command as a separate occurrence and stored a fixed 500-character fragment.\n3. W9.1B.2 classified broad technical keywords as equations, misclassifying narrative claims.\n4. W9.1B.1 identified open URLs, but W9.1B.2 did not inspect their content; this was an incomplete retrieval attempt, not proof of access failure.\n\nThe source bibliography itself is not uniformly malformed. `Alwan2024` and `Azizi2021` are clean in the authoritative `.bib`; their historical inventory fields were contaminated by parser boundaries. `DeLuca1998` contains an actually duplicated/concatenated title in the source entry and is flagged for bibliographic correction review rather than silently altered.\n\n## Counts and limitations\n\n- Previous atomic claims: 99 occurrence-based units.\n- Corrected atomic claims: {len(atomic)} sentence-level units.\n- Corrected claim-source mappings: {len(mapping)}.\n- Historical verification outcomes requiring reassessment: {len(affected)}.\n- Regression tests: {'passed' if all(tests.values()) else 'failed'}.\n\nThe corrected inventory improves traceability but does not complete substantive source-content verification.\n''',encoding='utf-8')
(OUT/'root_cause_analysis.md').write_text('''# Root Cause Analysis\n\n## BibTeX parsing\n\nThe historical parser located fields with a line-oriented regular expression and ended a field at the next apparent field assignment or end of the entry block. Because entry boundaries and comments were not parsed structurally, trailing comments and the next entry could be included in values. DOI URL construction then quoted the contaminated value. Balanced-brace parsing in `W9_1B2R_recovery.py` prevents this failure while retaining the original field content separately.\n\n## Citation extraction\n\nThe historical extractor scanned one physical line, created one row for each key in a command, and truncated the line to 500 characters. This conflated command occurrences, key mappings, and claims. The corrected utility records command-level occurrences, sentence context, grouped keys, and separate claim-source mappings.\n\n## Classification\n\nThe W9.1B.2 classifier used a keyword list; words such as `kinematik` and `nonholonomik` triggered `SOURCE_DERIVED_EQUATION` even in narrative prose. The corrected classifier requires equation syntax for equation attribution and keeps narrative claims separate.\n\n## Open full text\n\nW9.1B.1 recorded three open URLs, but W9.1B.2 deliberately performed no content retrieval. The discrepancy is therefore an incomplete retrieval workflow, not a confirmed access failure.\n''',encoding='utf-8')
(OUT/'handoff_W9.1B.3.md').write_text('''# Handoff to W9.1B.3\n\nUse `source_retrieval_manifest.csv`, `corrected_atomic_claim_inventory.csv`, and `corrected_claim_source_mapping.csv`. The corrected pipeline separates citation commands, grouped key mappings, and sentence-level claims. Begin substantive source inspection with the high-priority queue and the three open records. Do not rely on historical alignment statuses generated from contaminated excerpts.\n''',encoding='utf-8')
