#!/usr/bin/env python3
"""Verify the frozen Foundation proofreading receipts and current item coverage."""
import argparse
import hashlib
import json
from pathlib import Path

from review_foundation_bank import (
    ROOT, build_packets, followup_packets, hash_obj, read_bank, read_sources,
    validate_batch,
)

ARCHIVE = ROOT / 'validation/architect'
INITIAL = ARCHIVE / 'foundation-semantic-review-2026-12-17.json'
FOLLOWUP = ARCHIVE / 'foundation-semantic-recheck-2026-12-17.json'
FINAL = ARCHIVE / 'foundation-semantic-final-2026-12-17.json'
CLOSEOUT = ARCHIVE / 'foundation-semantic-closeout-2026-12-17.json'


def verify_archive(path, previous=None):
    report = json.loads(path.read_bytes())
    raw_sources = read_sources(report['source_commit'])
    hashes = {name: hashlib.sha256(raw).hexdigest() for name, raw in raw_sources.items()}
    if report['source_sha256'] != hashes:
        raise ValueError(f'{path.name}: frozen source digest mismatch')
    items = [q for raw in raw_sources.values() for q in json.loads(raw)]
    if previous is None:
        packets = build_packets(items)
    else:
        packets = followup_packets(items, {'reviewed_items': list(previous.values())}, report['rotation'])
    if report['n_expected'] != sum(len(batch['blind']) for batch in packets.values()):
        raise ValueError(f'{path.name}: expected count mismatch')
    if set(report['receipts']) != set(packets):
        raise ValueError(f'{path.name}: incomplete batch coverage')
    rows = []
    for tag, packet in packets.items():
        receipt = report['receipts'][tag]
        errors, validated = validate_batch(tag, packet, receipt['blind'], receipt['editorial'])
        if errors:
            raise ValueError(f'{path.name}: invalid receipt for batch {tag}: {errors}')
        rows.extend(validated)
    if rows != report['reviewed_items'] or len(rows) != report['n_reviewed']:
        raise ValueError(f'{path.name}: stored results differ from validated evidence')
    if sum(row['key_agrees'] for row in rows) != report['n_key_agrees']:
        raise ValueError(f'{path.name}: independent key agreement count mismatch')
    if sum(row['requires_revision'] for row in rows) != report['n_open']:
        raise ValueError(f'{path.name}: revision count mismatch')
    return {row['id']: row for row in rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--initial', type=Path, default=INITIAL)
    parser.add_argument('--rechecks', type=Path, nargs='*', default=[FOLLOWUP, FINAL, CLOSEOUT])
    args = parser.parse_args()
    evidence = verify_archive(args.initial)
    for path in args.rechecks:
        evidence.update(verify_archive(path, evidence))
    items = read_bank()
    missing = [q['id'] for q in items if q['id'] not in evidence]
    stale = [q['id'] for q in items if q['id'] in evidence and evidence[q['id']]['item_sha256'] != hash_obj(q)]
    current = [evidence[q['id']] for q in items if q['id'] not in missing and q['id'] not in stale]
    open_issues = [row['id'] for row in current if row['requires_revision']]
    result = {
        'scope': 'Independent AI blind solve and editorial review against exact current item hashes.',
        'items': len(items),
        'current_review_coverage': len(current),
        'current_key_agreement': sum(row['key_agrees'] for row in current),
        'current_clear': len(current) - len(open_issues),
        'missing': missing,
        'stale': stale,
        'open': open_issues,
    }
    print(json.dumps(result, indent=2))
    return int(bool(missing or stale or open_issues))


if __name__ == '__main__':
    raise SystemExit(main())
