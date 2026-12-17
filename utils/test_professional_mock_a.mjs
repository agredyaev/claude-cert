import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {newAttempt,restoreAttempt,grade,expired,submit,recordAnswer,DURATION_MS} from '../scripts/professional-mock.mjs';
const read=f=>JSON.parse(readFileSync(new URL('../ccap/data/'+f,import.meta.url)));
const form=read('dec2026_mock_a.json'),blueprint=read('blueprint_dec2026.json'),byId=new Map(form.items.map(q=>[q.id,q]));
assert.equal(form.items.length,70);assert.equal(form.items.filter(q=>q.scored).length,60);assert.equal(form.items.filter(q=>q.select===2).length,9);
assert.equal(new Set(form.items.filter(q=>q.scored).map(q=>q.task_id)).size,39);
let seed=2201;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
for(let n=0;n<150;n++){
 const a=newAttempt(form,rng,100);assert.equal(a.deadline,100+DURATION_MS);assert.equal(new Set(a.order).size,70);assert.equal(grade(form,a).total,60);assert.equal(grade(form,a).pilotTotal,10);assert.equal(grade(form,a).correct,0);
 for(const q of form.items){assert.deepEqual([...a.options[q.id]].sort((x,y)=>x-y),q.options.map((_,i)=>i));for(const [i,o] of q.options.entries())if(o.correct)assert(recordAnswer(a,q,i,true,101))}
 let g=grade(form,a);assert.equal(g.correct,60);assert.equal(g.pilotCorrect,10);assert.deepEqual(Object.values(g.domains).map(x=>x.total),[11,8,13,10,9,4,5]);
 const mr=form.items.find(q=>q.scored&&q.select===2);a.answers[mr.id].pop();assert.equal(grade(form,a).correct,59);const pilot=form.items.find(q=>!q.scored);a.answers[pilot.id]=[];g=grade(form,a);assert.equal(g.correct,59);assert.equal(g.pilotCorrect,9);
 assert.deepEqual(restoreAttempt(form,JSON.stringify(a),102),a);
}
const a=newAttempt(form,rng,100),mr=form.items.find(q=>q.select===2);
assert(recordAnswer(a,mr,0,true,101));assert(recordAnswer(a,mr,1,true,101));assert(!recordAnswer(a,mr,2,true,101));assert.deepEqual(a.answers[mr.id],[0,1]);assert(recordAnswer(a,mr,0,false,101));assert(recordAnswer(a,mr,2,true,101));assert.deepEqual(a.answers[mr.id],[1,2]);
assert(!expired(a,a.deadline-1));assert(expired(a,a.deadline));assert(!recordAnswer(a,mr,3,true,a.deadline));assert(submit(a,a.deadline+111));assert.equal(a.finished,a.deadline);assert(!submit(a));assert(!recordAnswer(a,mr,3,true,a.deadline-1));assert.deepEqual(restoreAttempt(form,JSON.stringify(a),a.deadline+111),a);
const original=newAttempt(form,rng,100),id=original.order[0];
for(const change of [s=>s.version++,s=>s.form='unknown',s=>s.order[2]=s.order[1],s=>s.order[0]='unknown',s=>s.options[id][0]=s.options[id][1],s=>s.options.unknown=[],s=>s.index=70,s=>s.deadline++,s=>s.started=999999,s=>s.answers[id]=[1,1],s=>s.answers[id]=[99],s=>s.answers.unknown=[],s=>s.marks[id]='true',s=>s.submitted=true,s=>s.finished=100]){
 const s=structuredClone(original);change(s);assert.equal(restoreAttempt(form,JSON.stringify(s),101),null);
}
assert.equal(restoreAttempt(form,'{',101),null);
class FakeNode{constructor(){this.children=[];this.listeners={};this.classList={add(){}};this.hidden=false;}append(...xs){this.children.push(...xs)}replaceChildren(...xs){this.children=xs}setAttribute(){}addEventListener(k,f){this.listeners[k]=f}}
const nodes=new Map(),get=id=>{if(!nodes.has(id))nodes.set(id,new FakeNode());return nodes.get(id)};
get('mock-data').textContent=JSON.stringify({blueprint,form});
let saved='{}',now=500;const originals=new Map(),oldNow=Date.now;
function replaceGlobal(name,value){originals.set(name,Object.getOwnPropertyDescriptor(globalThis,name));Object.defineProperty(globalThis,name,{value,configurable:true,writable:true})}
try{
 replaceGlobal('document',{getElementById:get,createElement:()=>new FakeNode()});
 replaceGlobal('localStorage',{getItem:()=>saved,setItem:(k,v)=>saved=v,removeItem:()=>saved=null});
 replaceGlobal('setInterval',()=>1);replaceGlobal('clearInterval',()=>{});replaceGlobal('confirm',()=>true);Date.now=()=>now;
 await import('../scripts/professional-mock.mjs?ui-test');
 assert.equal(get('intro').hidden,false);get('start').onclick();let stored=JSON.parse(saved);assert.equal(get('exam').hidden,false);assert.equal(get('results').hidden,true);assert.equal(get('review').children.length,0);
 const current=byId.get(stored.order[0]);assert.equal(get('brief').textContent,current.situation);assert.equal(get('question').textContent,current.question);assert.equal(get('choices').children.length,current.options.length);
 get('mark').checked=true;get('mark').onchange();assert.equal(JSON.parse(saved).marks[current.id],true);
 get('next').onclick();stored=JSON.parse(saved);assert.equal(stored.index,1);get('prev').onclick();assert.equal(JSON.parse(saved).index,0);
 now=stored.deadline;const input=get('choices').children[0].children[0];input.checked=true;input.listeners.change();
 const end=JSON.parse(saved);assert.equal(end.submitted,true);assert.deepEqual(end.answers,{});assert.equal(get('exam').hidden,true);assert.equal(get('results').hidden,false);assert.match(get('score').textContent,/^0 \/ 60/);assert.match(get('pilot').textContent,/0 \/ 10/);assert.equal(get('review').children.length,70);
}finally{Date.now=oldNow;for(const [name,descriptor] of originals){if(descriptor)Object.defineProperty(globalThis,name,descriptor);else delete globalThis[name]}}
console.log('PASS: 70 original items, 60 scored + 10 pilot, 39 scored skills, 150 shuffled attempts, exact MC/MR grading, persisted-state rejection, UI navigation, hidden review, deadline');
