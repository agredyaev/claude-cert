// Original December 2026 CCAR-P timed practice. Keys are local static data, not a secure exam.
export const DURATION_MS=120*60*1000;
const record=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const permutation=(v,n)=>Array.isArray(v)&&v.length===n&&new Set(v).size===n&&v.every(i=>Number.isInteger(i)&&i>=0&&i<n);
export function shuffle(values,rng=Math.random){const a=[...values];for(let i=a.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
export function newAttempt(data,rng=Math.random,now=Date.now()){
 return {version:data.version,form:'dec2026-mock-a',order:shuffle(data.items.map(q=>q.id),rng),options:Object.fromEntries(data.items.map(q=>[q.id,shuffle(q.options.map((_,i)=>i),rng)])),answers:{},marks:{},index:0,started:now,deadline:now+DURATION_MS,submitted:false};
}
export function restoreAttempt(data,serialized,now=Date.now()){
 let a;try{a=JSON.parse(serialized)}catch{return null}
 const ids=new Map(data.items.map(q=>[q.id,q]));
 if(!record(a)||a.version!==data.version||a.form!=='dec2026-mock-a'||!Array.isArray(a.order)||a.order.length!==ids.size||new Set(a.order).size!==ids.size||a.order.some(id=>!ids.has(id))||!record(a.options)||Object.keys(a.options).length!==ids.size||!record(a.answers)||!record(a.marks)||!Number.isInteger(a.index)||a.index<0||a.index>=ids.size||!Number.isSafeInteger(a.started)||a.started<0||a.started>now||a.deadline!==a.started+DURATION_MS||typeof a.submitted!=='boolean'||(a.submitted&&(!Number.isSafeInteger(a.finished)||a.finished<a.started||a.finished>now||a.finished>a.deadline))||(!a.submitted&&Object.hasOwn(a,'finished')))return null;
 for(const [id,q] of ids){if(!Object.hasOwn(a.options,id)||!permutation(a.options[id],q.options.length))return null}
 for(const [id,chosen] of Object.entries(a.answers)){const q=ids.get(id);if(!q||!Array.isArray(chosen)||chosen.length>q.select||new Set(chosen).size!==chosen.length||chosen.some(i=>!Number.isInteger(i)||i<0||i>=q.options.length))return null}
 for(const [id,flag] of Object.entries(a.marks))if(!ids.has(id)||typeof flag!=='boolean')return null;
 return a;
}
export function expired(a,now=Date.now()){return !a.submitted&&now>=a.deadline}
export function submit(a,now=Date.now()){if(a.submitted)return false;a.submitted=true;a.finished=Math.max(a.started,Math.min(now,a.deadline));return true}
export function recordAnswer(a,q,i,checked=true,now=Date.now()){
 if(a.submitted||expired(a,now)||!a.order.includes(q.id)||!Number.isInteger(i)||i<0||i>=q.options.length)return false;
 const prior=a.answers[q.id]||[];
 if(q.select===1){a.answers[q.id]=checked?[i]:[];return true}
 if(checked){if(prior.includes(i))return true;if(prior.length>=q.select)return false;a.answers[q.id]=[...prior,i]}
 else a.answers[q.id]=prior.filter(x=>x!==i);
 return true;
}
export function grade(data,a){
 let correct=0,total=0,pilotCorrect=0,pilotTotal=0;const domains={}, rows=[];
 const byId=new Map(data.items.map(q=>[q.id,q]));
 for(const id of a.order){const q=byId.get(id),expected=q.options.flatMap((o,i)=>o.correct?[i]:[]),chosen=a.answers[id]||[],ok=chosen.length===expected.length&&expected.every(i=>chosen.includes(i));
 if(q.scored){total++;correct+=Number(ok);const d=domains[q.domain]??={correct:0,total:0};d.total++;d.correct+=Number(ok)}
 else{pilotTotal++;pilotCorrect+=Number(ok)}
 rows.push({id,expected,chosen,correct:ok,scored:q.scored});
 }return {correct,total,pilotCorrect,pilotTotal,domains,rows};
}
function boot(){
 const {blueprint,form:data}=JSON.parse(document.getElementById('mock-data').textContent),byId=new Map(data.items.map(q=>[q.id,q])),el=id=>document.getElementById(id),key='ccarp-dec2026-mock-a-v'+data.version;
 let attempt=null,timer;try{attempt=restoreAttempt(data,localStorage.getItem(key))}catch{el('storage-note').hidden=false}
 const save=()=>{try{localStorage.setItem(key,JSON.stringify(attempt))}catch{el('storage-note').hidden=false}};
 const make=(tag,text,klass)=>{const e=document.createElement(tag);if(text!=null)e.textContent=text;if(klass)e.className=klass;return e};
 el('official').href=blueprint.source_url;
 function show(){el('intro').hidden=!!attempt;el('exam').hidden=!attempt||attempt.submitted;el('results').hidden=!attempt||!attempt.submitted;if(!attempt)return;if(attempt.submitted){review();return}if(expired(attempt)){finish();return}render();tick();clearInterval(timer);if(!attempt.submitted)timer=setInterval(tick,1000)}
 function finish(){if(!submit(attempt))return;save();clearInterval(timer);show()}
 function active(){if(!attempt||attempt.submitted)return false;if(expired(attempt)){finish();return false}return true}
 function tick(){if(!active()){clearInterval(timer);return}const s=Math.ceil((attempt.deadline-Date.now())/1000);el('clock').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}
 function nav(){let answered=0;const n=el('nav');n.replaceChildren();for(const [i,id] of attempt.order.entries()){const q=byId.get(id),done=(attempt.answers[id]||[]).length===q.select;if(done)answered++;const b=make('button',String(i+1),'nav-btn');b.type='button';if(done)b.classList.add('answered');if(attempt.marks[id])b.classList.add('marked');if(i===attempt.index)b.setAttribute('aria-current','step');b.setAttribute('aria-label','Question '+(i+1)+(done?', answered':'')+(attempt.marks[id]?', marked':''));b.onclick=()=>{if(!active())return;attempt.index=i;save();render()};n.append(b)}el('answered').textContent=answered+' / '+data.items.length+' answered'}
 function render(){const q=byId.get(attempt.order[attempt.index]);el('position').textContent=(attempt.index+1)+' / '+data.items.length;el('brief').textContent=q.situation;el('question').textContent=q.question;el('select-note').textContent=q.select===1?'Select one answer.':'Select exactly '+q.select+' answers.';el('choices').replaceChildren();for(const i of attempt.options[q.id]){const label=make('label',null,'choice'),input=make('input');input.type=q.select===1?'radio':'checkbox';input.name=q.id;input.checked=(attempt.answers[q.id]||[]).includes(i);input.addEventListener('change',()=>{if(!active())return;if(!recordAnswer(attempt,q,i,input.checked)){input.checked=(attempt.answers[q.id]||[]).includes(i);return}save();nav()});label.append(input,make('span',q.options[i].text));el('choices').append(label)}
 el('mark').checked=!!attempt.marks[q.id];el('mark').onchange=()=>{if(!active())return;attempt.marks[q.id]=el('mark').checked;save();nav()};el('prev').disabled=attempt.index===0;el('next').disabled=attempt.index===attempt.order.length-1;nav()}
 function review(){const g=grade(data,attempt);el('score').textContent=g.correct+' / '+g.total+' scored ('+Math.round(g.correct/g.total*100)+'%)';el('pilot').textContent='Unscored practice items: '+g.pilotCorrect+' / '+g.pilotTotal+' correct. Raw results only; no official scaled score or pass prediction.';
 el('domain-scores').replaceChildren(...blueprint.domains.map(d=>make('li',d.name+': '+g.domains[d.id].correct+' / '+g.domains[d.id].total)));
 el('review').replaceChildren();for(const [i,r] of g.rows.entries()){const q=byId.get(r.id),detail=make('details');detail.append(make('summary',(r.correct?'✓ ':'✗ ')+(i+1)+'. '+q.question),make('p',q.skill+(q.scored?' · Scored':' · Unscored practice item'),'muted'),make('p',q.situation),make('p','Your answer: '+(r.chosen.map(j=>q.options[j].text).join(' · ')||'Unanswered')));const list=make('ul');for(const j of attempt.options[q.id]){const o=q.options[j],li=make('li');li.append(make('strong',(o.correct?'Correct: ':'Alternative: ')+o.text),make('p',o.explanation));list.append(li)}detail.append(list);for(const source of q.sources){const link=make('a',source.section);link.href=source.url;link.target='_blank';link.rel='noopener';const p=make('p');p.append(link);detail.append(p)}el('review').append(detail)}
 }
 el('start').onclick=()=>{attempt=newAttempt(data);save();show()};el('prev').onclick=()=>{if(!active()||attempt.index===0)return;attempt.index--;save();render()};el('next').onclick=()=>{if(!active()||attempt.index===attempt.order.length-1)return;attempt.index++;save();render()};el('submit').onclick=()=>{if(!active())return;const n=attempt.order.filter(id=>(attempt.answers[id]||[]).length!==byId.get(id).select).length;if(confirm(n?'Submit with '+n+' incomplete questions?':'Submit this attempt?')&&active())finish()};el('restart').onclick=()=>{if(confirm('Replace the previous attempt? The questions are no longer unseen.')){attempt=null;try{localStorage.removeItem(key)}catch{}show()}};show();
}
if(typeof document!=='undefined')boot();
