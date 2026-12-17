#!/usr/bin/env python3
"""Generate a blind reviewer packet and check a completed independent review.
The packet excludes domain/skill, scoring status and answer keys.
Reviewers must solve from the stem/options without opening the bank or audit.
"""
import argparse
import hashlib
import json
import random
import re
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BANK=ROOT/'ccap/data/dec2026_mock_a.json'
RECEIPT=ROOT/'validation/architect/dec2026-mock-a-independent-review.json'

def packet_details(raw=None):
    raw=BANK.read_bytes() if raw is None else raw
    form=json.loads(raw)
    # Reproducible order independent of the source option order and answer flags.
    rng=random.Random(20261217)
    items=list(form['items']);rng.shuffle(items)
    records=[];expected={};fingerprints={};ids={}
    for n,q in enumerate(items,1):
        ordered=list(q['options']);rng.shuffle(ordered)
        records.append({'number':n,'situation':q['situation'],'question':q['question'],'select':q['select'],
                        'options':{chr(65+i):o['text'] for i,o in enumerate(ordered)}})
        fingerprints[str(n)]=hashlib.sha256(json.dumps({'item':q,'blind':records[-1]},sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
        ids[str(n)]=q['id']
        expected[str(n)]=sorted(chr(65+i) for i,o in enumerate(ordered) if o['correct'])
    return {'form_sha256':hashlib.sha256(raw).hexdigest(),
            'instructions':'Solve every item WITHOUT viewing the source bank, key, rationales, item skill or scoring status. For each, provide selected letter(s), why the decision meets the binding scenario constraints, and any ambiguity or factual error. Use publicly available primary documentation for product-specific claims. Never copy actual exam content.',
            'items':records},expected,fingerprints,ids

def packet():
    blind,expected,_,_=packet_details()
    return blind,expected

def validate_receipt(receipt):
    blind,expected,fingerprints,_=packet_details()
    problems=[]
    if not isinstance(receipt,dict):return ['Receipt is not an object.']
    if receipt.get('form_sha256')!=blind['form_sha256']:problems.append('Stale or wrong form digest.')
    reviews=receipt.get('reviews')
    if reviews is None:
        reviews=[dict(receipt,item_sha256_by_number=fingerprints)]
    if not isinstance(reviews,list) or not reviews:return problems+['Review panel required.']
    current={}
    names=set()
    historical={}
    for review in reviews:
        if not isinstance(review,dict):
            problems.append('Invalid review object.');continue
        name=review.get('reviewer')
        if not isinstance(name,str) or not name.strip() or name in names:
            problems.append('Unique named reviewer required.')
        else:names.add(name)
        if review.get('independence_attestation')!='I did not author the form or see its key before answering.':problems.append('Independent blind review attestation required.')
        digest=review.get('form_sha256')
        if not isinstance(digest,str) or len(digest)!=64 or any(c not in '0123456789abcdef' for c in digest):
            problems.append('Invalid reviewer form digest.')
        answers=review.get('answers'); hashes=review.get('item_sha256_by_number')
        if not isinstance(answers,dict) or not isinstance(hashes,dict) or set(answers)!=set(hashes) or not set(answers)<=set(expected):
            problems.append('Review answer/fingerprint coverage mismatch.');continue
        if digest!=blind['form_sha256']:
            commit=review.get('source_commit')
            if not isinstance(commit,str) or not re.fullmatch(r'[0-9a-f]{40}',commit):
                problems.append('Historical review requires a pinned source commit.');continue
            if commit not in historical:
                try:
                    raw=subprocess.check_output(['git','show',commit+':ccap/data/dec2026_mock_a.json'],cwd=ROOT,stderr=subprocess.PIPE)
                    old,_,old_hashes,_=packet_details(raw)
                    historical[commit]=(old['form_sha256'],old_hashes)
                except (OSError,ValueError,subprocess.CalledProcessError):
                    historical[commit]=(None,{})
            old_digest,old_hashes=historical[commit]
            if digest!=old_digest or any(hashes[n]!=old_hashes.get(n) for n in answers):
                problems.append('Historical review fingerprint or digest does not match pinned source.');continue
        for n,a in answers.items():
            if hashes[n]!=fingerprints[n]:
                if digest==blind['form_sha256']:problems.append(f'{n}: fingerprint differs on current form.')
                continue  # historical evidence cannot certify a revised item
            if n in current:problems.append(f'{n}: duplicate current review.')
            current[n]=a
    if set(current)!=set(expected):problems.append('All 70 review answers required; missing current items: '+', '.join(sorted(set(expected)-set(current),key=int)))
    for n,a in current.items():
        key=expected[n]
        if not isinstance(a,dict):problems.append(f'{n}: invalid review entry');continue
        choice=a.get('selected')
        if not isinstance(choice,list) or not all(isinstance(c,str) for c in choice) or sorted(choice)!=key:problems.append(f'{n}: independent answer disagrees with author key.')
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
