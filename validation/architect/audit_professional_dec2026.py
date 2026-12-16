#!/usr/bin/env python3
"""Verify December diagnostic coverage and report test-wise guessing; no scaled score."""
import collections
import json
from pathlib import Path
import validate_redteam as redteam
from audit_scenario_content import attack

ROOT=Path(__file__).resolve().parents[2]
def main():
    bp=json.loads((ROOT/'ccap/data/blueprint_dec2026.json').read_text())
    bank=json.loads((ROOT/'ccap/data/dec2026_diagnostic.json').read_text())
    assert (bp['items'],bp['scored_items'],bp['unscored_items'],bp['minutes'])==(70,60,10,120)
    assert [d['weight'] for d in bp['domains']]==[18,13,21,17,16,7,8]
    expected={f"{d['id']}.{i}":(d['id'],skill) for d in bp['domains'] for i,skill in enumerate(d['skills'],1)}
    assert len(expected)==39
    rows=bank['items']
    assert len(rows)==len({q['id'] for q in rows})==39
    assert {q['task_id']:(q['domain'],q['skill']) for q in rows}==expected
    positions=collections.Counter()
    for q in rows:
        assert q['select']==1 and q['situation'].strip() and q['question'].strip()
        assert len(q['options'])==len({o['text'] for o in q['options']})==4
        assert sum(o['correct'] for o in q['options'])==1
        for i,o in enumerate(q['options']):
            assert len(o['explanation'].split())>=8,(q['id'],i)
            o['letter']=chr(65+i)
        positions.update(o['letter'] for o in q['options'] if o['correct'])
        q['correct']=next(o['letter'] for o in q['options'] if o['correct'])
    assert sorted(positions.values())==[9,10,10,10]
    scorer,_=redteam.train_surface_attack(redteam.TRACKS['Professional']['train'])
    metrics={'surface':attack(rows,scorer),'options_only':attack(rows,lambda q,o:scorer(dict(q,situation='',question=''),o)),
             'shortest':attack(rows,lambda q,o:-len(redteam.tokens(o['text']))),
             'longest':attack(rows,lambda q,o:len(redteam.tokens(o['text'])))}
    print('PASS December blueprint coverage: 39/39; 156 rationales; balanced source positions')
    print(json.dumps({'chance':.25,'attack':metrics,'source_positions':dict(positions)},indent=2))
    print('Diagnostic only; above-chance cues require editorial review. Legacy 63-item readiness not validated against December blueprint.')
if __name__=='__main__':main()
