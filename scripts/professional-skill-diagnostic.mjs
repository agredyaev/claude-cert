export function shuffle(source,random=Math.random){const a=[...source];for(let i=a.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
export function createState(items,random=Math.random){return {order:shuffle(items.map(q=>q.id),random),options:Object.fromEntries(items.map(q=>[q.id,shuffle(q.options.map((_,i)=>i),random)])),answers:{},position:0,finished:false}}
export function validState(s,items){if(!s||!Array.isArray(s.order)||!s.options||!s.answers||typeof s.finished!=='boolean'||!Number.isInteger(s.position)||s.position<0||s.position>=items.length||s.order.length!==items.length||new Set(s.order).size!==items.length)return false;const ids=new Set(items.map(q=>q.id));if(s.order.some(id=>!ids.has(id))||Object.keys(s.answers).some(id=>!ids.has(id)))return false;return items.every(q=>{const o=s.options[q.id];const answer=s.answers[q.id];return Array.isArray(o)&&o.length===q.options.length&&new Set(o).size===o.length&&o.every(i=>Number.isInteger(i)&&i>=0&&i<o.length)&&(answer===undefined||(Number.isInteger(answer)&&answer>=0&&answer<o.length))})&&(!s.finished||Object.keys(s.answers).length===items.length)}
export function grade(items,answers){const domains={};let correct=0,answered=0;for(const q of items){const d=domains[q.domain]??={correct:0,total:0,answered:0};d.total++;if(Object.hasOwn(answers,q.id)){d.answered++;answered++;if(q.options[answers[q.id]]?.correct){d.correct++;correct++}}}return{correct,answered,total:items.length,domains}}
if(typeof document!=='undefined'){
 const $=id=>document.getElementById(id);const {blueprint,diagnostic}=JSON.parse($('diagnostic-data').textContent);const items=diagnostic.items,byId=new Map(items.map(q=>[q.id,q]));
 const recall = new URLSearchParams(location.search).get('recall') === '1';
 const key = 'ccarp-dec2026-diagnostic:' + diagnostic.version + (recall ? ':recall' : '');
 if (recall) {
   $('switch-mode').href = 'professional-dec2026.html';
   $('switch-mode').textContent = 'Switch to the standard diagnostic with visible options';
   $('recall').hidden = false;
 }
 let state=createState(items),draft=null;try{const raw=JSON.parse(localStorage.getItem(key));if(validState(raw,items))state=raw}catch{$('storage-note').hidden=false}
 $('official').href=blueprint.source_url;
 function save(){try{localStorage.setItem(key,JSON.stringify(state))}catch{$('storage-note').hidden=false}}
 function element(tag,text){const n=document.createElement(tag);n.textContent=text;return n}
 function renderRecall(q, answered) {
   if (!recall) return;
   const note = state.notes?.[q.id];
   const locked = answered || note?.locked === true;
   $('why').value = note?.text ?? '';
   $('why').readOnly = locked;
   $('reveal').disabled = !$('why').value.trim();
   $('reveal').hidden = locked;
   $('choices').hidden = !locked;
 }
 $('why').addEventListener('input', () => {
   if (!recall || $('why').readOnly) return;
   const id = state.order[state.position];
   state.notes ??= {};
   state.notes[id] = {text: $('why').value, locked: false};
   $('reveal').disabled = !$('why').value.trim();
   save();
 });
 $('reveal').addEventListener('click', () => {
   const note = state.notes?.[state.order[state.position]];
   if (!recall || !note?.text.trim() || note.locked) return;
   note.locked = true;
   save();
   render();
   $('choices').querySelector('input')?.focus();
 });
 function render(){const g=grade(items,state.answers);$('quiz').hidden=state.finished;$('results').hidden=!state.finished;
 if(state.finished){$('result').textContent=g.correct+' / '+g.total+' correct (raw diagnostic score).';$('domains').replaceChildren(...blueprint.domains.map(d=>element('li',d.name+': '+g.domains[d.id].correct+' / '+g.domains[d.id].total)));return}
 const q=byId.get(state.order[state.position]),answered=Object.hasOwn(state.answers,q.id);draft=answered?state.answers[q.id]:null;
 renderRecall(q, answered);
 $('position').textContent=(state.position+1)+' / '+items.length;$('score').textContent=g.correct+' correct · '+g.answered+' answered';$('situation').textContent=q.situation;$('question').textContent=q.question;
 $('choices').replaceChildren(...state.options[q.id].map(i=>{const label=element('label','');label.className='choice';const input=element('input','');input.type='radio';input.name='option';input.value=i;input.checked=draft===i;input.disabled=answered;input.addEventListener('change',()=>{draft=i;$('submit').disabled=false});label.append(input,element('span',q.options[i].text));return label}));
 $('submit').disabled=true;$('submit').hidden=answered;$('prev').disabled=state.position===0;$('next').disabled=!answered&&state.position===items.length-1;$('next').textContent=state.position===items.length-1?'Finish':'Next';$('feedback').hidden=!answered;$('feedback').replaceChildren();
 if(answered){
   const link = element('a', 'Review the worked decision for ' + q.task_id);
   link.href = '../guides/professional-en.html#dec-skill-' + q.task_id.replace('.', '-');
   $('feedback').append(link);
   if (recall) $('feedback').append(element('p', 'Did your original reason address the same constraint? Revisit this skill if you chose correctly for another reason.'));
   $('feedback').append(element('h2',q.options[draft].correct?'Correct':'Incorrect'),element('p',q.skill));const ul=element('ul','');for(const i of state.options[q.id]){const opt=q.options[i];const li=element('li','');li.append(element('strong',(opt.correct?'Correct: ':'Alternative: ')+opt.text),element('p',opt.explanation));ul.append(li)}$('feedback').append(ul)}
 }
 $('submit').addEventListener('click',()=>{const id=state.order[state.position];if(draft===null||Object.hasOwn(state.answers,id)||(recall && !state.notes?.[id]?.locked))return;state.answers[id]=draft;save();render()});
 $('prev').addEventListener('click',()=>{if(state.position>0)state.position--;save();render()});
 $('next').addEventListener('click',()=>{if(state.position<items.length-1)state.position++;else{const missing=state.order.findIndex(id=>!Object.hasOwn(state.answers,id));if(missing>=0)state.position=missing;else state.finished=true}save();render()});
 $('review').addEventListener('click',()=>{state.finished=false;state.position=0;save();render()});$('restart').addEventListener('click',()=>{if(Object.keys(state.answers).length&&!confirm('Discard this diagnostic attempt?'))return;state=createState(items);save();render()});render();
}
