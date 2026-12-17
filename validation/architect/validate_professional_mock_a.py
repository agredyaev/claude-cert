#!/usr/bin/env python3
"""Fail-closed quality gate for the current Professional timed practice, NOT an exam score.
No weights or classifiers are fitted on this form. Report is deterministic and hashes the source.
"""
import collections
import hashlib
import itertools
import json
import math
import re
import statistics
import sys
from pathlib import Path
from urllib.parse import urlparse
import validate_redteam as redteam

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'ccap/data'
REPORT=ROOT/'validation/architect/dec2026-mock-a-audit.json'
SCORED=[11,8,13,10,9,4,5]
TOTAL=[13,9,15,12,11,5,5]
ALLOWED={'cc.sj-cdn.net','platform.claude.com','code.claude.com','modelcontextprotocol.io','www.anthropic.com'}
def read(name):return json.loads((DATA/name).read_text())
def rows(items):
    result=[]
    for q in items:
        r=dict(q,objective=q.get('skill',''),options=[dict(o,letter=chr(65+i)) for i,o in enumerate(q['options'])])
        keys=[o['letter'] for o in r['options'] if o['correct']]
        r['correct']=keys[0] if len(keys)==1 else keys
        result.append(r)
    return result

def expected_top(q,scorer):
    # All-or-nothing selection, ties counted fractionally, no source order bias.
    scores=[scorer(q,o) for o in q['options']]
    combinations=list(itertools.combinations(range(len(scores)),q['select']))
    totals=[sum(scores[i] for i in c) for c in combinations]
    high=max(totals)
    tied=[c for c,s in zip(combinations,totals) if abs(s-high)<1e-10]
    keys={i for i,o in enumerate(q['options']) if o['correct']}
    return sum(set(c)==keys for c in tied)/len(tied)

def accuracy(items,scorer):
    return statistics.mean(expected_top(q,scorer) for q in items)

def numerical_proofs(items):
    """Independently recompute quantitative choices using the actual scenario text.
    No expected answer letters here: bind candidate labels in answer prose to parsed measurements.
    """
    by_id={q['id']:q for q in items}
    out={}
    def winner(id,pattern,feasible,objective,match_option):
        q=by_id[id]
        candidates=[(m[0],*(float(v) for v in m[1:])) for m in re.findall(pattern,q['situation'])]
        assert len(candidates)>=3,(id,'could not parse candidates')
        qualified=[x for x in candidates if feasible(x[1:])]
        assert qualified,(id,'no feasible candidates')
        ranked=sorted(qualified,key=lambda x:objective(x[1:]))
        assert len(ranked)==1 or objective(ranked[0][1:])!=objective(ranked[1][1:]),(id,'tie')
        expected=ranked[0][0]
        keyed=next(o['text'] for o in q['options'] if o['correct'])
        ok=bool(match_option(expected,keyed))
        out[id]={'candidate':expected,'qualifying':[x[0] for x in qualified],'pass':ok}
    # All bounds also appear verbatim as scenario facts. Check them before using.
    assert '$20 and 3.0 s' in by_id['p26m-1-05']['situation']
    winner('p26m-1-05',r'([ABCD]) (\d+)(?: min)?/\$(\d+)/(?:p95 )?([\d.]+) s',lambda v:v[1]<=20 and v[2]<=3,lambda v:-v[0],lambda k,o:o.startswith(k+':'))
    assert '98% correct routing and no more than 90' in by_id['p26m-1-11']['situation']
    winner('p26m-1-11',r'([ABCD]): ([\d.]+)%, (\d+) h, \$(\d+)',lambda v:v[0]>=98 and v[1]<=90,lambda v:v[2],lambda k,o:o.startswith(k+','))
    assert '1.8 s, correctness at least 97%, and cost below $0.010/job' in by_id['p26m-2-01']['situation']
    winner('p26m-2-01',r'(H|M|L|cascade) ([\d.]+)%/([\d.]+) s/\$(\d+(?:\.\d+)?)',lambda v:v[0]>=97 and v[1]<=1.8 and v[2]<.010,lambda v:v[2],lambda k,o:o.lower().startswith(k.lower()+':'))
    assert 'at most 2.5 s' in by_id['p26m-3-03']['situation'] and 'floor 92%' in by_id['p26m-3-03']['situation']
    winner('p26m-3-03',r'(hybrid pilot|larger model|larger top-k) (?:gives )?([\d.]+)%/([\d.]+) s',lambda v:v[0]>=92 and v[1]<=2.5,lambda v:v[1],lambda k,o:o.lower().startswith(k.replace('hybrid pilot','hybrid retrieval')))
    assert 'budget 4.0 s, accuracy 95% against floor 94%' in by_id['p26m-3-11']['situation']
    winner('p26m-3-11',r'(shorter format trial|cheaper model|caching) (?:gives )?([\d.]+)%/([\d.]+) s',lambda v:v[0]>=94 and v[1]<=4,lambda v:v[1],lambda k,o:o.lower().startswith(k.replace('shorter format trial','shorter format')))
    return out

def main():
    bp=read('blueprint_dec2026.json');form=read('dec2026_mock_a.json');diag=read('dec2026_diagnostic.json')
    items=form['items'];checks={};failures=[]
    def check(name,passed,details):
        checks[name]={'pass':bool(passed),'details':details}
        if not passed:failures.append(name)
    expected={f"{d['id']}.{i}":(d['id'],skill) for d in bp['domains'] for i,skill in enumerate(d['skills'],1)}
    check('blueprint',bp['effective']=='2026-12-07' and [bp[k] for k in ('items','scored_items','unscored_items','minutes')]==[70,60,10,120] and [d['weight'] for d in bp['domains']]==[18,13,21,17,16,7,8] and len(expected)==39,{'skills':len(expected)})
    counts=collections.Counter(q['domain'] for q in items);scored=collections.Counter(q['domain'] for q in items if q['scored'])
    check('draw',len(items)==70 and [counts[i] for i in range(1,8)]==TOTAL and [scored[i] for i in range(1,8)]==SCORED,{'total':dict(counts),'scored':dict(scored),'pilot':sum(not q['scored'] for q in items)})
    bad_meta=[q['id'] for q in items if expected.get(q['task_id'])!=(q['domain'],q['skill']) or type(q['scored']) is not bool]
    covered={q['task_id'] for q in items if q['scored']}
    check('coverage_and_ids',not bad_meta and covered==set(expected) and len({q['id'] for q in items})==len(items) and not ({q['id'] for q in items}&{q['id'] for q in diag['items']}),{'scored_skills':len(covered),'bad_meta':bad_meta})
    bad_keys=[];bad_rationales=[];bad_sources=[];bad_situations=[]
    for q in items:
        opts=q['options']
        if q['select'] not in (1,2) or len(opts)!=(4 if q['select']==1 else 5) or sum(o['correct'] is True for o in opts)!=q['select'] or any(type(o['correct']) is not bool for o in opts) or len({o['text'].strip().lower() for o in opts})!=len(opts):bad_keys.append(q['id'])
        if len(q['situation'].split())<25 or not q['question'].strip():bad_situations.append(q['id'])
        for i,o in enumerate(opts):
            if len(o['text'].split())<4 or len(o['explanation'].split())<8 or o['text'].strip()==o['explanation'].strip():bad_rationales.append((q['id'],i))
        src=q['sources']
        if not src or src[0]['url']!=bp['source_url'] or src[0]['section']!=f"5, Domain {q['domain']}" or any(urlparse(s['url']).scheme!='https' or urlparse(s['url']).hostname not in ALLOWED or not s['section'].strip() for s in src):bad_sources.append(q['id'])
    check('key_and_option_contract',not bad_keys and sum(q['select']>1 for q in items)==9,bad_keys)
    check('scenario_and_rationale_floor',not bad_rationales and not bad_situations,{'bad_situations':bad_situations,'bad_rationales':bad_rationales,'rationales':sum(len(q['options']) for q in items)})
    check('source_reference_contract',not bad_sources,{'bad':bad_sources,'note':'Source presence and scope; does not prove semantic correctness.'})
    proofs=numerical_proofs(items)
    check('numeric_recomputation',all(v['pass'] for v in proofs.values()),proofs)
    legacy=redteam.TRACKS['Professional']['full']
    other=diag['items']+legacy
    comparisons=[(q,t) for q in items for t in other]+list(itertools.combinations(items,2))
    severe=[];suspicious=[];max_js=max_sh=0.
    # Same published near-copy thresholds as lens 11, applied cross-objective.
    for q,t in comparisons:
        a,b=redteam.stem(q),redteam.stem(t)
        js=redteam.jaccard(redteam.tokens(a),redteam.tokens(b))
        x,y=redteam.shingles(a),redteam.shingles(b)
        sh=len(x&y)/max(1,min(len(x),len(y)))
        max_js=max(max_js,js);max_sh=max(max_sh,sh)
        if js>=.78 or sh>=.58:severe.append((q['id'],t['id'],round(js,3),round(sh,3)))
        elif js>=.62 or sh>=.42:suspicious.append((q['id'],t['id'],round(js,3),round(sh,3)))
    rate=len({q[0] for q in suspicious})/70
    check('near_copy',not severe and rate<=.08,{'pairs':len(comparisons),'max_jaccard':round(max_js,4),'max_shingle':round(max_sh,4),'severe':severe,'suspicious':suspicious})
    normalized=rows(items);singles=[q for q in normalized if q['select']==1];multi=[q for q in normalized if q['select']>1]
    fits={'legacy_train':redteam.train_surface_attack(redteam.TRACKS['Professional']['train'])[0],
          'dec_diagnostic':redteam.train_surface_attack(rows(diag['items']))[0]}
    metrics={}
    for name,f in fits.items():
        opt=lambda q,o:f(dict(q,situation='',question='',objective=''),o)
        surface=lambda q,o:f(dict(q,objective=''),o)
        metrics[name+'_surface']=accuracy(singles,surface)
        metrics[name+'_options_only']=accuracy(singles,opt)
        metrics[name+'_mr_options_only']=accuracy(multi,opt)
    metrics['longest']=accuracy(singles,lambda q,o:len(redteam.tokens(o['text'])))
    metrics['shortest']=accuracy(singles,lambda q,o:-len(redteam.tokens(o['text'])))
    metrics['stem_overlap']=accuracy(singles,lambda q,o:redteam.jaccard(redteam.tokens(redteam.stem(q)),redteam.tokens(o['text'])))
    single_limits={k:(.39 if k=='stem_overlap' else .35) for k in metrics if '_mr_' not in k}
    mr_chance=statistics.mean(1/math.comb(len(q['options']),q['select']) for q in multi)
    limits={**single_limits,**{k:mr_chance+.10 for k in metrics if '_mr_' in k}}
    for k,value in metrics.items():
        check('cue_'+k,value<=limits[k]+1e-10,{'accuracy':round(value,4),'ceiling':limits[k],'chance':mr_chance if '_mr_' in k else .25,'n':len(multi) if '_mr_' in k else len(singles)})
    from review_professional_mock_a import RECEIPT, validate_receipt
    receipt_problems=validate_receipt(json.loads(RECEIPT.read_text())) if RECEIPT.exists() else ['No independent blind review receipt for this form revision.']
    check('independent_blind_review',not receipt_problems,receipt_problems)
    # A new form is authored, not independently calibrated. Never imply that a structural gate is expert review.
    report={'form_sha256':hashlib.sha256((DATA/'dec2026_mock_a.json').read_bytes()).hexdigest(),
            'checks':checks,'passed':sum(v['pass'] for v in checks.values()),'total':len(checks),'failed':failures,
            'review_status':('No valid independent review receipt; actual-exam calibration not performed.' if receipt_problems else 'Independent blind review attested (current panel: AI); actual-exam calibration not performed.'),
            'release_status':'BLOCKED' if failures else 'CHECKS PASS; actual-exam calibration not established'}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    for k,v in checks.items():print(('PASS' if v['pass'] else 'FAIL'),k,json.dumps(v['details']))
    print(f"{report['passed']}/{report['total']} automated checks; {report['release_status']}")
    return 1 if failures else 0
if __name__=='__main__':sys.exit(main())
