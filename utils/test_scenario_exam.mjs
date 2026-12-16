import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {newAttempt,flatten,grade,DURATION_MS} from '../scripts/scenario-exam.mjs';
const data=JSON.parse(readFileSync(new URL('../ccaf/data/scenario_exam.json',import.meta.url)));
assert.equal(data.cases.length,6);
const ids=new Set();
for(const c of data.cases){
  assert.equal(c.items.length,15);assert.ok(c.brief.length>180);
  for(const q of c.items){
    assert.ok(!ids.has(q.id));ids.add(q.id);assert.equal(q.options.length,4);
    assert.equal(q.options.filter(o=>o.correct).length,q.select);
    assert.ok(q.select===1||q.select===2||q.select===3);
    assert.equal(new Set(q.options.map(o=>o.text)).size,4);
    assert.ok(q.explanation&&q.question);assert.ok(q.domain>=1&&q.domain<=5);
  }
}
let seed=123456;
const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const combos=new Set();
for(let i=0;i<150;i++){
  const a=newAttempt(data,rnd,100);assert.equal(a.deadline,100+DURATION_MS);
  assert.equal(a.cases.length,4);assert.equal(new Set(a.cases.map(c=>c.id)).size,4);
  combos.add(a.cases.map(c=>c.id).sort().join(','));
  const all=flatten(data,a);assert.equal(all.length,60);assert.equal(new Set(all.map(x=>x.q.id)).size,60);
  assert.deepEqual(Object.values(grade(data,a).domains).map(d=>d.total),[16,12,12,12,8]);
  assert.equal(grade(data,a).correct,0);
  for(const {q,order} of all){assert.deepEqual([...order].sort(),[0,1,2,3]);a.answers[q.id]=q.options.flatMap((o,i)=>o.correct?[i]:[]);}
  assert.equal(grade(data,a).correct,60);
  const mr=all.find(x=>x.q.select>1);
  if(mr){a.answers[mr.q.id]=[a.answers[mr.q.id][0]];assert.equal(grade(data,a).correct,59);}
  assert.deepEqual(grade(data,JSON.parse(JSON.stringify(a))),grade(data,a));
}
assert.equal(combos.size,15);console.log('PASS: 90 original items, 15 combinations, navigation data, exact MC/MR grading, persisted attempt and timer deadline');
