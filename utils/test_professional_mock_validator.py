#!/usr/bin/env python3
"""Regression tests for the audit itself, including intentionally synthetic negative receipts."""
import copy
import importlib
import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'validation/architect'))
audit=importlib.import_module('validate_professional_mock_a')
review=importlib.import_module('review_professional_mock_a')
items=json.loads((ROOT/'ccap/data/dec2026_mock_a.json').read_text())['items']
class GateTests(unittest.TestCase):
    def test_numeric_mutation(self):
        self.assertTrue(all(x['pass'] for x in audit.numerical_proofs(items).values()))
        corrupt=copy.deepcopy(items)
        q=next(q for q in corrupt if q['id']=='p26m-1-05')
        expected=next(o for o in q['options'] if o['correct']);expected['correct']=False
        next(o for o in q['options'] if o['text'].startswith('B:'))['correct']=True
        self.assertFalse(audit.numerical_proofs(corrupt)[q['id']]['pass'])
    def test_blind_tie_probability_and_mr_exactness(self):
        normalized=audit.rows(items)
        for q in normalized:
            expected=.25 if q['select']==1 else .1
            self.assertAlmostEqual(audit.expected_top(q,lambda q,o:0),expected)
            self.assertEqual(audit.expected_top(q,lambda q,o:float(o['correct'])),1)
    def test_packet_no_key_or_metadata(self):
        packet,expected=review.packet()
        self.assertEqual(len(packet['items']),70)
        for q in packet['items']:
            self.assertEqual(set(q),{'number','situation','question','select','options'})
        self.assertEqual(set(expected),set(str(i) for i in range(1,71)))
        self.assertEqual(packet,review.packet()[0])
    def test_missing_stale_or_incomplete_review_rejected(self):
        p,_=review.packet()
        self.assertTrue(review.validate_receipt({}))
        self.assertTrue(review.validate_receipt({'form_sha256':p['form_sha256'],'reviewer':'synthetic negative fixture','independence_attestation':'I did not author the form or see its key before answering.','answers':{}}))
    def test_composite_receipt_and_tamper(self):
        # Actual receipts are checked unchanged. Mutations below are test fixtures only.
        receipt=json.loads(review.RECEIPT.read_text())
        self.assertEqual(review.validate_receipt(receipt),[])
        p,_,hashes,_=review.packet_details()
        current=next(r for r in receipt['reviews'] if r['form_sha256']==p['form_sha256'])
        n=next(iter(current['answers']))
        stale=copy.deepcopy(receipt)
        stale['reviews'].remove(next(r for r in stale['reviews'] if r['reviewer']==current['reviewer']))
        self.assertTrue(any('missing current items' in x for x in review.validate_receipt(stale)))
        corrupt=copy.deepcopy(receipt)
        r=next(r for r in corrupt['reviews'] if r['reviewer']==current['reviewer'])
        r['item_sha256_by_number'][n]='0'*64
        self.assertTrue(review.validate_receipt(corrupt))
        issue=copy.deepcopy(receipt)
        r=next(r for r in issue['reviews'] if r['reviewer']==current['reviewer'])
        r['answers'][n]['issue']='Synthetic unresolved alternative interpretation'
        self.assertTrue(any('unresolved reviewer issue' in x for x in review.validate_receipt(issue)))
        # Even a rationale-only change invalidates prior evidence for that item.
        bank=json.loads(review.BANK.read_bytes())
        _,_,_,ids=review.packet_details()
        q=next(q for q in bank['items'] if q['id']==ids[n])
        q['options'][0]['explanation']+=' Mutated test explanation.'
        _,_,modified,_=review.packet_details(json.dumps(bank).encode())
        self.assertEqual({k for k in hashes if hashes[k]!=modified[k]},{n})
if __name__=='__main__':unittest.main()
