import assert from 'node:assert/strict';import fs from 'node:fs';import {createState,validState,grade} from '../scripts/professional-skill-diagnostic.mjs';
const {items}=JSON.parse(fs.readFileSync(new URL('../ccap/data/dec2026_diagnostic.json',import.meta.url)));const s=createState(items,()=>0.5);assert(validState(s,items));assert.equal(grade(items,s.answers).total,39);assert.equal(grade(items,s.answers).answered,0);
for(const q of items)s.answers[q.id]=q.options.findIndex(o=>o.correct);
s.finished=true;assert(validState(s,items));assert.equal(grade(items,s.answers).correct,39);s.answers[items[0].id]=items[0].options.findIndex(o=>!o.correct);assert.equal(grade(items,s.answers).correct,38);assert(!validState({...s,order:Array(39).fill(items[0].id)},items));assert(!validState({...s,answers:{}},items));console.log('PASS December diagnostic state, navigation order and raw scoring');

// Exercise the two browser modes with separate storage, including a reload.
const html = fs.readFileSync(new URL('../scripts/professional-skill-diagnostic.html', import.meta.url), 'utf8');
const guide = fs.readFileSync(new URL('../ccap/guide_en.md', import.meta.url), 'utf8');
for (const q of items) assert(guide.includes('id="dec-skill-' + q.task_id.replace('.', '-') + '"'));
const storage = new Map();
globalThis.localStorage = {
  getItem: key => storage.get(key) ?? null,
  setItem: (key, value) => storage.set(key, value),
};
class Control {
  children = [];
  disabled = false;
  hidden = false;
  handlers = {};
  append(...nodes) { this.children.push(...nodes); }
  replaceChildren(...nodes) { this.children = nodes; }
  addEventListener(event, handler) { this.handlers[event] = handler; }
  querySelector() { return this.children[0]?.children[0]; }
  focus() {}
}
async function boot(search, run) {
  const ui = Object.fromEntries([...html.matchAll(/\bid="([^"]+)"/g)].map(m => [m[1], new Control()]));
  ui.recall.hidden = true;
  ui['diagnostic-data'].textContent = JSON.stringify({blueprint: {}, diagnostic: {items, version: 1}});
  globalThis.document = {getElementById: id => ui[id], createElement: () => new Control()};
  globalThis.location = {search};
  await import('../scripts/professional-skill-diagnostic.mjs?test=' + run);
  return ui;
}
let ui = await boot('?recall=1', 1);
assert(!ui.recall.hidden && ui.choices.hidden && ui.reveal.disabled);
ui.why.value = '   ';
ui.why.handlers.input();
ui.reveal.handlers.click();
assert(ui.choices.hidden);
ui.why.value = 'Сначала проверить ограничения и владельца решения.';
ui.why.handlers.input();
assert(!ui.reveal.disabled);
ui.reveal.handlers.click();
assert(!ui.choices.hidden && ui.why.readOnly);
ui = await boot('?recall=1', 2);
assert(ui.why.readOnly && ui.why.value.startsWith('Сначала') && !ui.choices.hidden);
ui.choices.querySelector('input').handlers.change();
ui.submit.handlers.click();
assert(ui.feedback.children[0].href.includes('#dec-skill-'));
ui.next.handlers.click();
assert(ui.choices.hidden && !ui.why.value && !ui.why.readOnly);
ui.prev.handlers.click();
assert(ui.why.readOnly && !ui.feedback.hidden);
ui = await boot('', 3);
assert(ui.recall.hidden && !ui.choices.hidden && ui.feedback.hidden);
assert.equal(ui.score.textContent, '0 correct · 0 answered');
console.log('PASS recall lock, reload, review, navigation, skill links and storage separation');
