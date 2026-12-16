// Original CCAR-F scenario exam. Pure helpers are exported for regression tests.
export const DURATION_MS = 120 * 60 * 1000;
export function shuffled(values, rng = Math.random) {
  const arr = [...values];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}
export function newAttempt(data, rng = Math.random, now = Date.now()) {
  const cases = shuffled(data.cases, rng).slice(0, 4).map(c => ({
    id: c.id, items: c.items.map(q => ({id:q.id, order:shuffled(q.options.map((_,i)=>i),rng)}))
  }));
  return {version:data.version,cases,started:now,deadline:now+DURATION_MS,answers:{},marks:{},index:0,submitted:false};
}
export function isExpired(attempt, now = Date.now()) {
  return !attempt.submitted && now >= attempt.deadline;
}
export function restoreAttempt(data, serialized) {
  // Browser persistence is untrusted: reject stale or corrupt records rather
  // than render missing questions or reinterpret old option indices.
  let a;
  try { a=JSON.parse(serialized); } catch { return null; }
  const record = x => x !== null && typeof x === 'object' && !Array.isArray(x);
  if(!record(a)||a.version!==data.version||!Array.isArray(a.cases)||a.cases.length!==4||
     !Number.isSafeInteger(a.started)||a.deadline!==a.started+DURATION_MS||
     typeof a.submitted!=='boolean'||!record(a.answers)||!record(a.marks)||
     (a.submitted&&(!Number.isSafeInteger(a.finished)||a.finished<a.started)))return null;
  const seenCases=new Set(), questions=new Map();
  for(const c of a.cases){
    if(!record(c)||seenCases.has(c.id)||!Array.isArray(c.items))return null;
    const source=data.cases.find(x=>x.id===c.id);
    if(!source||c.items.length!==source.items.length)return null;
    seenCases.add(c.id);
    for(const [i,it] of c.items.entries()){
      const q=source.items[i];
      if(!record(it)||it.id!==q.id||questions.has(it.id)||!Array.isArray(it.order)||
         it.order.length!==q.options.length||new Set(it.order).size!==it.order.length||
         !it.order.every(x=>Number.isInteger(x)&&x>=0&&x<q.options.length))return null;
      questions.set(q.id,q);
    }
  }
  if(!Number.isInteger(a.index)||a.index<0||a.index>=questions.size)return null;
  for(const [id,chosen] of Object.entries(a.answers)){
    const q=questions.get(id);
    if(!q||!Array.isArray(chosen)||chosen.length>q.select||new Set(chosen).size!==chosen.length||
       !chosen.every(i=>Number.isInteger(i)&&i>=0&&i<q.options.length))return null;
  }
  for(const [id,marked] of Object.entries(a.marks)){
    if(!questions.has(id)||typeof marked!=='boolean')return null;
  }
  return a;
}
export function flatten(data, attempt) {
  return attempt.cases.flatMap(c => {
    const source = data.cases.find(x => x.id === c.id);
    return c.items.map(it => ({case:source,q:source.items.find(q=>q.id===it.id),order:it.order}));
  });
}
export function grade(data, attempt) {
  const domains = {};
  const rows = flatten(data,attempt).map(({q}) => {
    const expected = q.options.flatMap((o,i)=>o.correct?[i]:[]);
    const chosen = attempt.answers[q.id] || [];
    const correct = chosen.length === expected.length && expected.every(i=>chosen.includes(i));
    const d = domains[q.domain] ||= {correct:0,total:0};
    d.total++; d.correct+=Number(correct);
    return {id:q.id,correct,chosen,expected};
  });
  return {correct:rows.filter(r=>r.correct).length,total:rows.length,domains,rows};
}
function boot() {
  const data = JSON.parse(document.getElementById('scenario-data').textContent);
  const el = id => document.getElementById(id);
  const key = 'ccaf-scenario-exam-v'+data.version;
  let attempt;
  try { attempt=restoreAttempt(data,localStorage.getItem(key)); } catch { attempt=null; }
  const save = () => { try { localStorage.setItem(key,JSON.stringify(attempt)); } catch { /* private browsing */ } };
  const make = (tag,text,klass) => {const e=document.createElement(tag);if(text!=null)e.textContent=text;if(klass)e.className=klass;return e;};
  const intro=el('intro'), exam=el('exam'), results=el('results');
  let timer;
  function show() {
    intro.hidden=!!attempt; exam.hidden=!attempt||attempt.submitted; results.hidden=!attempt||!attempt.submitted;
    if(!attempt)return;
    if(attempt.submitted){showResults();return;}
    if(isExpired(attempt)){submit();return;}
    render(); tick(); clearInterval(timer);
    if(!attempt.submitted)timer=setInterval(tick,1000);
  }
  function active() {
    if(!attempt||attempt.submitted)return false;
    if(isExpired(attempt)){submit();return false;}
    return true;
  }
  function tick() {
    if(!attempt||attempt.submitted){clearInterval(timer);return;}
    const seconds=Math.max(0,Math.ceil((attempt.deadline-Date.now())/1000));
    el('clock').textContent=String(Math.floor(seconds/60)).padStart(2,'0')+':'+String(seconds%60).padStart(2,'0');
    if(!seconds)submit();
  }
  function render() {
    const items=flatten(data,attempt), {case:c,q,order}=items[attempt.index];
    el('position').textContent=(attempt.index+1)+' / '+items.length;
    el('case-title').textContent='Scenario '+(Math.floor(attempt.index/15)+1)+' of 4 · '+c.title;
    el('brief').textContent=c.brief;
    el('question').textContent=q.question;
    el('select-note').textContent=q.select===1?'Select one answer.':'Select exactly '+q.select+' answers.';
    const current=attempt.answers[q.id]||[];
    el('choices').replaceChildren();
    for(const i of order){
      const label=make('label',null,'choice'), input=make('input');
      input.type=q.select===1?'radio':'checkbox';input.name=q.id;input.checked=current.includes(i);
      input.addEventListener('change',()=>{
        if(!active())return;
        const prior=attempt.answers[q.id]||[];
        if(q.select===1)attempt.answers[q.id]=[i];
        else if(input.checked){if(prior.length>=q.select){input.checked=false;return;}attempt.answers[q.id]=[...prior,i];}
        else attempt.answers[q.id]=prior.filter(x=>x!==i);
        save();renderNav();
      });
      label.append(input,make('span',q.options[i].text));el('choices').append(label);
    }
    el('mark').checked=!!attempt.marks[q.id];el('mark').onchange=()=>{if(!active())return;attempt.marks[q.id]=el('mark').checked;save();renderNav();};
    el('prev').disabled=attempt.index===0;el('next').disabled=attempt.index===items.length-1;
    renderNav();
  }
  function renderNav(){
    const items=flatten(data,attempt), nav=el('nav');nav.replaceChildren();
    let answered=0;
    for(const [i,{q}] of items.entries()){
      const done=(attempt.answers[q.id]||[]).length===q.select;if(done)answered++;
      const b=make('button',String(i+1),'nav-btn');b.type='button';
      if(done)b.classList.add('answered');if(attempt.marks[q.id])b.classList.add('marked');
      if(i===attempt.index)b.setAttribute('aria-current','step');
      b.setAttribute('aria-label','Question '+(i+1)+(done?', answered':'')+(attempt.marks[q.id]?', marked':''));
      b.onclick=()=>{if(!active())return;attempt.index=i;save();render();};nav.append(b);
    }
    el('answered').textContent=answered+' / '+items.length+' answered';
  }
  function submit(){attempt.submitted=true;attempt.finished=Date.now();save();clearInterval(timer);show();}
  function showResults(){
    const g=grade(data,attempt);el('score').textContent=g.correct+' / '+g.total+' ('+Math.round(g.correct/g.total*100)+'%)';
    el('domain-scores').replaceChildren(...Object.entries(g.domains).map(([d,v])=>make('li','Domain '+d+': '+v.correct+' / '+v.total)));
    el('review').replaceChildren();
    const items=flatten(data,attempt);
    for(const [i,row] of g.rows.entries()){
      const {q,case:c}=items[i];const detail=make('details');const summary=make('summary',(row.correct?'✓ ':'✗ ')+(i+1)+'. '+q.question);detail.append(summary,make('p',c.title+' · Domain '+q.domain,'muted'));
      detail.append(make('p','Your answer: '+(row.chosen.map(i=>q.options[i].text).join(' · ')||'Unanswered')),make('p','Expected: '+row.expected.map(i=>q.options[i].text).join(' · ')),make('p',q.explanation));el('review').append(detail);
    }
  }
  el('start').onclick=()=>{attempt=newAttempt(data);save();show();};
  el('prev').onclick=()=>{if(!active()||attempt.index===0)return;attempt.index--;save();render();};
  el('next').onclick=()=>{if(!active()||attempt.index===flatten(data,attempt).length-1)return;attempt.index++;save();render();};
  el('submit').onclick=()=>{if(!active())return;const n=flatten(data,attempt).filter(({q})=>(attempt.answers[q.id]||[]).length!==q.select).length;if(confirm(n?'Submit with '+n+' incomplete questions?':'Submit this attempt?')&&active())submit();};
  el('restart').onclick=()=>{if(confirm('Start a new attempt? The previous result will be replaced.')){attempt=null;try{localStorage.removeItem(key);}catch{}show();}};
  show();
}
if(typeof document!=='undefined')boot();
