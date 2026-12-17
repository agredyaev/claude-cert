#!/usr/bin/env python3
"""Generate a blind reviewer packet and check a completed independent review.
The packet excludes domain/skill, scoring status and answer keys.
Reviewers must solve from the stem/options without opening the bank or audit.
"""
import argparse
import hashlib
import json
import random
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BANK=ROOT/'ccap/data/dec2026_mock_a.json'
RECEIPT=ROOT/'validation/architect/dec2026-mock-a-independent-review.json'

def packet():
    raw=BANK.read_bytes()
    form=json.loads(raw)
    # Reproducible order independent of the source option order and answer flags.
    rng=random.Random(20261217)
    items=list(form['items']);rng.shuffle(items)
    records=[];expected={}
    for n,q in enumerate(items,1):
        ordered=list(q['options']);rng.shuffle(ordered)
        records.append({'number':n,'situation':q['situation'],'question':q['question'],'select':q['select'],
                        'options':{chr(65+i):o['text'] for i,o in enumerate(ordered)}})
        expected[str(n)]=sorted(chr(65+i) for i,o in enumerate(ordered) if o['correct'])
    return {'form_sha256':hashlib.sha256(raw).hexdigest(),
            'instructions':'Solve every item WITHOUT viewing the source bank, key, rationales, item skill or scoring status. For each, provide selected letter(s), why the decision meets the binding scenario constraints, and any ambiguity or factual error. Use publicly available primary documentation for product-specific claims. Never copy actual exam content.',
            'items':records},expected

def validate_receipt(receipt):
    blind,expected=packet()
    problems=[]
    if not isinstance(receipt,dict):return ['Receipt is not an object.']
    if receipt.get('form_sha256')!=blind['form_sha256']:problems.append('Stale or wrong form digest.')
    if not isinstance(receipt.get('reviewer'),str) or not receipt['reviewer'].strip():problems.append('Named reviewer required.')
    if receipt.get('independence_attestation')!='I did not author the form or see its key before answering.':problems.append('Independent blind review attestation required.')
    answers=receipt.get('answers')
    if not isinstance(answers,dict) or set(answers)!=set(expected):return problems+['All 70 review answers required.']
    for n,key in expected.items():
        a=answers[n]
        if not isinstance(a,dict):problems.append(f'{n}: invalid review entry');continue
        choice=a.get('selected')
        if not isinstance(choice,list) or sorted(choice)!=key:problems.append(f'{n}: independent answer disagrees with author key.')
        if not isinstance(a.get('reason'),str) or len(a['reason'].split())<12:problems.append(f'{n}: scenario-grounded reasoning missing.')
        if a.get('issue')!='none':problems.append(f'{n}: unresolved reviewer issue: {a.get("issue")!r}')
    return problems

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--export',type=Path);parser.add_argument('--check',type=Path);args=parser.parse_args()
    if args.export:
        blind,_=packet();args.export.write_text(json.dumps(blind,indent=2)+'\n');print('Exported 70 blind items; no source key, skill or scored metadata.')
    elif args.check:
        errors=validate_receipt(json.loads(args.check.read_text()));print('\n'.join(errors) if errors else 'PASS: 70/70 independently reviewed, no reported ambiguities. Attestation is self-reported, not psychometric calibration.');return int(bool(errors))
    else:parser.error('choose --export or --check')
    return 0
if __name__=='__main__':raise SystemExit(main())
