#!/usr/bin/env python3
"""Frozen Foundation blind-solve + editorial-review batches (AI, not human).
No source IDs, keys, objectives or explanations appear in the blind packet.
Editorial packets are separate and only opened after blind answers are saved.
"""
import argparse, hashlib, json, random, re, subprocess
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'ccaf/data'
SOURCES=[DATA/'imported_en.json',DATA/'multi_en.json']
def canonical(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def hash_obj(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()
def read_sources(commit=None):
    if commit is None:
        return {str(p.relative_to(ROOT)):p.read_bytes() for p in SOURCES}
    if not re.fullmatch(r'[0-9a-f]{7,40}',commit):
        raise ValueError('Specify a commit hash for the frozen review source.')
    return {str(p.relative_to(ROOT)):subprocess.check_output(['git','show',f'{commit}:{p.relative_to(ROOT)}'],cwd=ROOT) for p in SOURCES}

def read_bank():
    return [q for raw in read_sources().values() for q in json.loads(raw)]
def build_packets(items=None):
    items=read_bank() if items is None else items
    assert len(items)==485 and len({q['id'] for q in items})==485
    rng=random.Random(2026121702)
    order=list(items);rng.shuffle(order)
    batches={}
    # Stable balanced round-robin assignment, max 81 per reviewer.
    for index,q in enumerate(order):
        reviewer=index%6+1
        position=index//6
        chunk=position//10+1
        tag=f'{reviewer}-{chunk}'
        options=list(q['options']);rng.shuffle(options)
        letters=[chr(65+i) for i in range(len(options))]
        b={'number':index+1,'situation':q['situation'],'question':q['question'],'select':q['select'],
           'options':{l:o['text'] for l,o in zip(letters,options)}}
        e={'number':index+1,'id':q['id'],'task_id':q['task_id'],'objective':q['objective'],
           'key':[l for l,o in zip(letters,options) if o['correct']],
           'explanations':{l:o['explanation'] for l,o in zip(letters,options)},
           'item_sha256':hash_obj(q),'blind_sha256':hash_obj(b)}
        batches.setdefault(tag,{'blind':[],'editorial':[]})
        batches[tag]['blind'].append(b);batches[tag]['editorial'].append(e)
    return batches
def export(dest, batches=None):
    dest.mkdir(parents=True,exist_ok=False)
    if batches is None:
        batches=build_packets()
    for tag,v in batches.items():
        for phase in ('blind','editorial'):
            payload={'phase':phase,'batch':tag,'packet_sha256':hash_obj(v[phase]),'items':v[phase]}
            (dest/f'{tag}-{phase}.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(batches)} batches; {sum(len(b["blind"]) for b in batches.values())} items')
    print('Each reviewer: ',dict(Counter({r:sum(len(v['blind']) for tag,v in batches.items() if tag.startswith(str(r)+'-')) for r in range(1,7)})))
ATTESTATION='Blind choices recorded before reading editorial key.'
def validate_batch(tag, expected, blind, editorial):
    """Fail closed on mismatched packets, incomplete answers or malformed evidence."""
    errors=[]
    if not isinstance(blind,dict) or not isinstance(editorial,dict):
        return ['missing blind or editorial receipt'],[]
    expected_numbers={str(q['number']) for q in expected['blind']}
    reviewer='Foundation AI reviewer '+tag.split('-')[0]
    for phase,receipt in [('blind',blind),('editorial',editorial)]:
        if receipt.get('batch')!=tag or receipt.get('packet_sha256')!=hash_obj(expected[phase]):
            errors.append(phase+' packet mismatch')
        if receipt.get('reviewer')!=reviewer:
            errors.append(phase+' reviewer mismatch')
        answers=receipt.get('answers')
        if not isinstance(answers,dict) or set(answers)!=expected_numbers:
            errors.append(phase+' coverage mismatch')
    if blind.get('attestation')!=ATTESTATION:errors.append('missing blind attestation')
    if errors:return errors,[]
    result=[]
    keys={str(q['number']):q for q in expected['editorial']}
    for q in expected['blind']:
        n=str(q['number']); b=blind['answers'][n]; e=editorial['answers'][n]; k=keys[n]
        if not isinstance(b,dict) or not isinstance(e,dict):
            errors.append(n+' invalid answer data');continue
        choice=b.get('selected')
        if not isinstance(choice,list) or len(choice)!=q['select'] or not all(isinstance(c,str) and c in q['options'] for c in choice) or len(set(choice))!=len(choice):
            errors.append(n+' invalid selected letters');continue
        if not isinstance(b.get('reason'),str) or len(b['reason'].split())<12:
            errors.append(n+' insufficient blind reasoning')
        if not isinstance(b.get('issue'),str) or not b['issue'].strip():
            errors.append(n+' missing blind issue field')
        status=e.get('status')
        if status not in ('pass','revise') or not all(isinstance(e.get(f),str) and e[f].strip() for f in ('issue','proposal')):
            errors.append(n+' invalid editorial fields');continue
        if (status=='pass' and (e['issue']!='none' or e['proposal']!='none')) or (status=='revise' and (e['issue']=='none' or e['proposal']=='none')):
            errors.append(n+' inconsistent editorial status');continue
        agreement=sorted(choice)==sorted(k['key'])
        result.append({'id':k['id'],'number':q['number'],'item_sha256':k['item_sha256'],
                       'blind_sha256':k['blind_sha256'],'key_agrees':agreement,
                       'requires_revision':not agreement or b['issue']!='none' or status!='pass',
                       'blind_issue':b['issue'],'editorial_issue':e['issue'],'proposal':e['proposal']})
    return errors,result if not errors else []

def followup_packets(items, initial, rotation=1):
    old={row['id']:row for row in initial['reviewed_items']}
    if len(old)!=485 or len(items)!=485:
        raise ValueError('Follow-up requires all 485 initial receipts.')
    rng=random.Random(2026121702+rotation)
    count=Counter(); batches={}
    for q in sorted(items,key=lambda q:old[q['id']]['number']):
        previous=old[q['id']]
        if hash_obj(q)==previous['item_sha256']:
            continue
        # Number’s position identifies the initial review assignment. Rotate by one.
        reviewer=(previous['number']-1+rotation)%6+1
        count[reviewer]+=1
        tag=f'{reviewer}-{(count[reviewer]-1)//8+1}'
        options=list(q['options']);rng.shuffle(options)
        letters=[chr(65+i) for i in range(len(options))]
        blind={'number':previous['number'],'situation':q['situation'],'question':q['question'],
               'select':q['select'],'options':{l:o['text'] for l,o in zip(letters,options)}}
        editorial={'number':blind['number'],'id':q['id'],'task_id':q['task_id'],'objective':q['objective'],
                   'key':[l for l,o in zip(letters,options) if o['correct']],
                   'explanations':{l:o['explanation'] for l,o in zip(letters,options)},
                   'item_sha256':hash_obj(q),'blind_sha256':hash_obj(blind)}
        batches.setdefault(tag,{'blind':[],'editorial':[]})
        batches[tag]['blind'].append(blind);batches[tag]['editorial'].append(editorial)
    return batches

def collect(directory, output=None, source_commit=None, initial=None, rotation=1):
    sources=read_sources(source_commit)
    items=[q for raw in sources.values() for q in json.loads(raw)]
    batches=build_packets(items) if initial is None else followup_packets(items,initial,rotation)
    n_expected=sum(len(v['blind']) for v in batches.values())
    receipts={}; rows=[]; missing=[]; invalid=[]
    for tag,expected in batches.items():
        b=directory/f'{tag}-blind-receipt.json';e=directory/f'{tag}-editorial-receipt.json'
        if not b.exists() or not e.exists():
            missing.append({'batch':tag,'count':len(expected['blind']),'blind_received':b.exists(),'editorial_received':e.exists()})
            continue
        try:
            br=json.loads(b.read_bytes());er=json.loads(e.read_bytes())
        except (OSError,ValueError) as exc:
            invalid.append({'batch':tag,'errors':[str(exc)]});continue
        errors,reviewed=validate_batch(tag,expected,br,er)
        if errors:invalid.append({'batch':tag,'errors':errors});continue
        receipts[tag]={'blind':br,'editorial':er}
        rows.extend(reviewed)
    result={'scope':'Independent AI sessions; blind answers self-attested before editorial key disclosure; not human or psychometric evidence.',
            'source_commit':source_commit,
            'rotation':rotation if initial else 0,
            'source_sha256':{name:hashlib.sha256(raw).hexdigest() for name,raw in sources.items()},
            'n_expected':n_expected,'n_reviewed':len(rows),'n_key_agrees':sum(row['key_agrees'] for row in rows),
            'n_clear':sum(not row['requires_revision'] for row in rows),
            'n_open':sum(row['requires_revision'] for row in rows),
            'missing_batches':missing,'invalid_batches':invalid,
            'reviewed_items':rows,'receipts':receipts}
    if output:
        output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('reviewed_items','receipts')},ensure_ascii=False,indent=2))
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    action=parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--export',type=Path);action.add_argument('--collect',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--source-commit',help='Collect receipts against the frozen Git source revision.')
    parser.add_argument('--initial',type=Path,help='Complete digest inventory for follow-up review of changed items.')
    parser.add_argument('--rotation',type=int,choices=range(1,6),default=1,help='Shift reviewer assignments for a later round.')
    args=parser.parse_args()
    initial=json.loads(args.initial.read_bytes()) if args.initial else None
    if args.export:
        export(args.export,followup_packets(read_bank(),initial,args.rotation) if initial else None)
    else:
        result=collect(args.collect,args.output,args.source_commit,initial,args.rotation)
        return int(result['n_reviewed']!=result['n_expected'] or bool(result['n_open']))
    return 0
if __name__=='__main__':raise SystemExit(main())
