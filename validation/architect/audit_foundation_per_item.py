#!/usr/bin/env python3
"""Reproducible, per-item Foundation structural and evidence audit.

This is NOT a fresh independent semantic review, nor human calibration.
No item or held-out membership is changed by this audit.
"""
import collections
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse
import validate_course as course

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'ccaf/data'
EVIDENCE = ROOT / 'validation/architect/question_evidence.json'
REPORT = ROOT / 'validation/architect/foundation-per-item-audit.json'

def load(p):
    return json.loads(p.read_bytes())

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def norm(s):
    return ' '.join(s.casefold().split())

def audit():
    sources = [DATA / name for name in ('imported_en.json','multi_en.json','blueprint.json','readiness_ids.json')] + [EVIDENCE]
    singles, multi, blueprint, manifest, evidence = [load(p) for p in sources]
    items = singles + multi
    id_counts = collections.Counter(q['id'] for q in items)
    stem_counts = collections.Counter(norm(q['situation']+' '+q['question']) for q in items)
    forms = {name:set(form['ids']) for name,form in manifest['forms'].items()}
    assert len(items)==485 and len(forms)==3
    assert all(len(ids)==60 for ids in forms.values())
    held = set().union(*forms.values())
    assert len(held)==180 and held==set(manifest['ids']) and held<=set(id_counts)
    gate = course.validator_05_key_integrity_and_defensibility()
    volatility = gate['metrics']['volatile_claims']['foundation']
    volatile = {v['id']:v for v in volatility['review']+volatility['critical']}
    evidence_review = evidence['reviewed_by_track']['foundation']
    rows=[]
    for q in items:
        qid=q['id']
        opts=q['options']
        labels=[o['letter'] for o in opts]
        selected=sorted(o['letter'] for o in opts if o['correct'] is True)
        declared=q['correct']
        declared=[declared] if isinstance(declared,str) else sorted(declared)
        domain=str(q['domain'])
        task_domains={f"{k}.{i}":obj for k,d in blueprint['domains'].items() for i,obj in enumerate(d['objectives'],1)}
        rationale_counts=[len(o['explanation'].split()) for o in opts]
        ev=evidence['questions'].get(qid)
        mapping_ok=bool(ev and ev['track']=='foundation' and ev['task_id']==q['task_id'] and ev['verified']==evidence_review and ev.get('claim_scope') and ev.get('source_ids') and all(s in evidence['sources'] and evidence['sources'][s]['kind']=='first_party' and urlparse(evidence['sources'][s]['url']).scheme=='https' and urlparse(evidence['sources'][s]['url']).hostname in evidence['allowed_hosts'] for s in ev['source_ids']))
        checks={
            'unique_id':id_counts[qid]==1,
            'distinct_exact_stem':stem_counts[norm(q['situation']+' '+q['question'])]==1,
            'stem_nonempty':bool(q['question'].strip()),  # standalone scenario-in-question is valid
            'blueprint_binding':q['task_id'].startswith(domain+'.') and task_domains.get(q['task_id'])==q['objective'],
            'option_contract':len(opts)==(4 if q['select']==1 else 5) and labels==list('ABCDE'[:len(opts)]) and all(type(o['correct']) is bool and o['text'].strip() for o in opts),
            'distinct_options':len({norm(o['text']) for o in opts})==len(opts),
            'key_consistency':q['select'] in (1,2,3) and len(selected)==q['select'] and declared==selected,
            'rationales_present':all(n>0 for n in rationale_counts),
            'product_sensitive_evidence_mapping':(qid not in volatile and ev is None) or mapping_ok,
        }
        lengths=[len(o['text'].split()) for o in opts]
        longest=[o['letter'] for o,n in zip(opts,lengths) if n==max(lengths)]
        shortest=[o['letter'] for o,n in zip(opts,lengths) if n==min(lengths)]
        rows.append({
            'id':qid,'sha256':hashlib.sha256(json.dumps(q,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest(),
            'task_id':q['task_id'],'split':next(('held_out_'+name for name,ids in forms.items() if qid in ids),'training'),
            'select':q['select'],'standalone_question':not bool(q['situation'].strip()),'checks':checks,'minimum_rationale_words':min(rationale_counts),
            'unique_longest_is_key':len(longest)==1 and longest[0] in selected,
            'unique_shortest_is_key':len(shortest)==1 and shortest[0] in selected,
            'volatility_signals':volatile.get(qid,{}).get('signals',[]),
            'evidence_mapping':{'state':'mapped_current_snapshot' if mapping_ok else 'not_required_by_detector' if qid not in volatile else 'missing_or_invalid','source_ids':ev['source_ids'] if ev else [],'verified':ev.get('verified') if ev else None},
            'fresh_independent_semantic_review':'not_performed'
        })
    failed=[{'id':r['id'],'checks':[k for k,v in r['checks'].items() if not v]} for r in rows if not all(r['checks'].values())]
    return {
        'scope':'Automated per-item contract, source-map traceability and style diagnostics; no new semantic or human review.',
        'inputs_sha256':{str(p.relative_to(ROOT)):digest(p) for p in sources},
        'counts':{'total':len(rows),'imported_bank':len(singles),'curated_mr_bank':len(multi),'single':sum(r['select']==1 for r in rows),'multiple_response':sum(r['select']>1 for r in rows),'training':len(items)-len(held),'held_out':len(held),'objectives':len({r['task_id'] for r in rows}),'structural_and_mapping_pass':len(rows)-len(failed),'flagged_product_sensitive':len(volatile),'valid_question_specific_mappings':sum(r['evidence_mapping']['state']=='mapped_current_snapshot' for r in rows),'fresh_independent_semantic_review':0},
        'existing_key_evidence_gate':gate['status'],
        'failed':failed,'items':rows
    }

if __name__=='__main__':
    report=audit()
    REPORT.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('items','inputs_sha256')},indent=2))
    raise SystemExit(bool(report['failed']) or report['existing_key_evidence_gate']!='PASS')
