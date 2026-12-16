import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {newAttempt,flatten,grade,restoreAttempt,isExpired,DURATION_MS} from '../scripts/scenario-exam.mjs';
const data=JSON.parse(readFileSync(new URL('../ccaf/data/scenario_exam.json',import.meta.url)));
assert.equal(data.cases.length,6);
assert.ok(data.version>=2,'option content revisions invalidate older index-based attempts');
const sourcePositions=new Set(data.cases.flatMap(c=>c.items.filter(q=>q.select===1).map(q=>q.options.findIndex(o=>o.correct))));
assert.equal(sourcePositions.size,4,'source bank must not use a fixed correct-option position');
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
  assert.ok(mr,'every four-case combination must contain multiple-response practice');
  a.answers[mr.q.id]=[a.answers[mr.q.id][0]];assert.equal(grade(data,a).correct,59);
  assert.deepEqual(grade(data,JSON.parse(JSON.stringify(a))),grade(data,a));
}
assert.equal(combos.size,15);
const sample=newAttempt(data,rnd,100);
const first=flatten(data,sample)[0].q;
sample.answers[first.id]=[0];sample.marks[first.id]=true;
assert.deepEqual(restoreAttempt(data,JSON.stringify(sample)),sample);
assert.equal(isExpired(sample,sample.deadline-1),false);
assert.equal(isExpired(sample,sample.deadline),true);
// A malformed persisted attempt must never reach renderer or grader.
const mutations=[
  a=>{a.version--;},
  a=>{a.cases[0].id='unknown';},
  a=>{a.cases[1]=a.cases[0];},
  a=>{a.cases[0].items.pop();},
  a=>{a.cases[0].items[0].id='unknown';},
  a=>{a.cases[0].items[0].order=[0,0,1,2];},
  a=>{a.cases[0].items[0].order=[0,1,2,9];},
  a=>{a.index=60;},
  a=>{a.deadline+=1;},
  a=>{a.answers[first.id]=[9];},
  a=>{a.answers[first.id]=[0,0];},
  a=>{a.answers.unknown=[0];},
  a=>{a.marks[first.id]='true';},
  a=>{a.submitted=true;},
];
for(const mutate of mutations){
  const invalid=JSON.parse(JSON.stringify(sample));mutate(invalid);
  assert.equal(restoreAttempt(data,JSON.stringify(invalid)),null);
}
assert.equal(restoreAttempt(data,'{'),null);
assert.equal(restoreAttempt(data,null),null);
const finished=JSON.parse(JSON.stringify(sample));finished.submitted=true;finished.finished=sample.deadline;
assert.deepEqual(restoreAttempt(data,JSON.stringify(finished)),finished);
assert.equal(isExpired(finished,sample.deadline+1),false);
// Minimal DOM harness exercises the production event handlers without a
// browser or external dependencies. Simulate corrupt storage and a tab whose
// timer callback has not fired even though the deadline has already elapsed.
class FakeNode {
  constructor(){this.children=[];this.listeners={};this.classList={add(){}};this.hidden=false;}
  append(...children){this.children.push(...children);}
  replaceChildren(...children){this.children=children;}
  setAttribute(){}
  addEventListener(event,fn){this.listeners[event]=fn;}
}
const nodes=new Map();
const get=id=>{if(!nodes.has(id))nodes.set(id,new FakeNode());return nodes.get(id);};
get('scenario-data').textContent=JSON.stringify(data);
const storageKey='ccaf-scenario-exam-v'+data.version;
let saved=JSON.stringify({version:data.version,cases:[]});
let now=500;
const originals=new Map();
function replaceGlobal(name,value){
  originals.set(name,Object.getOwnPropertyDescriptor(globalThis,name));
  Object.defineProperty(globalThis,name,{value,configurable:true,writable:true});
}
const oldNow=Date.now;
try{
  replaceGlobal('document',{getElementById:get,createElement:()=>new FakeNode()});
  replaceGlobal('localStorage',{getItem:k=>k===storageKey?saved:null,setItem:(k,v)=>{if(k===storageKey)saved=v;},removeItem:()=>{saved=null;}});
  replaceGlobal('setInterval',()=>1);
  replaceGlobal('clearInterval',()=>{});
  Date.now=()=>now;
  await import('../scripts/scenario-exam.mjs?deadline-ui-test');
  assert.equal(get('intro').hidden,false,'corrupt storage must return to the start screen');
  get('start').onclick();
  const stored=JSON.parse(saved);
  assert.equal(stored.submitted,false);
  assert.equal(get('exam').hidden,false);
  now=stored.deadline;
  const input=get('choices').children[0].children[0];
  input.checked=true;input.listeners.change();
  const expired=JSON.parse(saved);
  assert.equal(expired.submitted,true);
  assert.deepEqual(expired.answers,{},'answer at deadline must not be recorded');
  assert.equal(get('results').hidden,false);
  assert.match(get('score').textContent,/^0 \/ 60/);
}finally{
  Date.now=oldNow;
  for(const [name,descriptor] of originals){
    if(descriptor)Object.defineProperty(globalThis,name,descriptor);else delete globalThis[name];
  }
}
console.log('PASS: 90 original items, 15 combinations, navigation, exact MC/MR grading, persisted attempt, corrupt-state rejection and deadline boundary through UI handler');
