import {selectPapers, filterKeys, readState, stateQuery} from './catalog.mjs';
const $ = id => document.getElementById(id);
const perPage = 15;
let papers = [], page = 1;
const el = (tag, cls, text) => { const node = document.createElement(tag); if(cls) node.className = cls; if(text) node.textContent = text; return node; };
function link(label, url, cls) { const a = el('a', cls, label); if(url?.startsWith('https://')) { a.href=url; a.target='_blank'; a.rel='noopener noreferrer'; } return a; }
function current() { return Object.fromEntries(filterKeys.map(k => [k, k === 'code' ? $(k).checked : $(k).value])); }
function restore() {
  const state = readState(location.search);
  for(const k of filterKeys) { if(k === 'code') $(k).checked = state[k]; else $(k).value = state[k] || (k === 'sort' ? 'newest' : ''); }
  page = Math.max(1, parseInt(new URLSearchParams(location.search).get('page'),10) || 1);
  render(false);
}
function card(p) {
  const article = el('article', 'paper');
  const meta = el('div','paper-meta');
  meta.append(el('span','date',p.publication_date), el('span','venue',p.venue));
  if(p.kind === 'survey') meta.append(el('span','type',p.publication_type || 'Review / perspective'));
  article.append(meta);
  const heading = el('h3'); heading.append(link(p.title,p.links.Paper)); article.append(heading);
  const tags = el('div','tags');
  const tone = {'Fairness Evaluation':'evaluation','Pre-processing':'pre','In-processing':'in','Post-processing':'post'}[p.method] || 'neutral';
  tags.append(el('span',`tag ${tone}`,p.method));
  for(const family of ['Domain','Focus','Attributes']) for(const value of p.metadata[family]) tags.append(el('span',`tag ${family.toLowerCase()}`,value));
  article.append(tags);
  const details = el('details','summary'); details.open = true;
  const summary = el('summary',null,'Three-sentence summary'); details.append(summary, el('p',null,p.tldr_en.join(' '))); article.append(details);
  const links = el('div','paper-links'); links.append(link('Read paper ↗',p.links.Paper,'paper-link'));
  if(p.links.Preprint) links.append(link('Preprint ↗',p.links.Preprint,'paper-link'));
  if(p.links.Code) links.append(link('Code ↗',p.links.Code,'code-link'));
  article.append(links); return article;
}
function render(update=true) {
  const filters=current(), selected=selectPapers(papers,filters), pages=Math.max(1,Math.ceil(selected.length/perPage));
  page=Math.min(page,pages);
  $('count').textContent=`${selected.length} ${selected.length===1?'paper':'papers'}${selected.length === papers.length ? '' : ` of ${papers.length}`}`;
  $('papers').replaceChildren(...selected.slice((page-1)*perPage,page*perPage).map(card));
  $('empty').hidden=selected.length>0;
  $('page-info').textContent=selected.length ? `Page ${page} of ${pages}` : '0 results';
  $('previous').disabled=page<=1; $('next').disabled=page>=pages;
  $('active').replaceChildren();
  for(const key of filterKeys.filter(k => k !== 'sort' && filters[k])) {
    const button=el('button','chip',`${key==='code'?'Verified code':filters[key]} ×`);
    button.type='button'; button.setAttribute('aria-label',`Remove ${key} filter`);
    button.onclick=()=>{ if(key==='code') $(key).checked=false; else $(key).value=''; page=1; render(); };
    $('active').append(button);
  }
  if(update) { const query=stateQuery(filters,page); history.replaceState(null,'',location.pathname+(query?'?'+query:'')); }
}
function reset() { $('filters').reset(); $('sort').value='newest'; page=1; render(); }
async function init() {
  const response=await fetch('./catalog.json'); if(!response.ok) throw new Error('Catalog unavailable'); papers=await response.json();
  for(const [id,values] of [
    ['method',papers.map(p=>p.method)],['year',papers.map(p=>p.year)],
    ['domain',papers.flatMap(p=>p.metadata.Domain)],['focus',papers.flatMap(p=>p.metadata.Focus)],['attribute',papers.flatMap(p=>p.metadata.Attributes)]
  ]) for(const value of [...new Set(values)].sort((a,b)=>id==='year'?b.localeCompare(a):a.localeCompare(b))) { const option=el('option',null,value); option.value=value; $(id).append(option); }
  $('total').textContent=papers.length; $('methods').textContent=new Set(papers.map(p=>p.method)).size; $('code-total').textContent=papers.filter(p=>p.links.Code).length;
  $('filters').onsubmit=e=>e.preventDefault();
  for(const key of filterKeys) $(key).addEventListener(key==='q'?'input':'change',()=>{page=1;render();});
  $('reset').onclick=reset; $('empty-reset').onclick=reset;
  for(const [id,delta] of [['previous',-1],['next',1]]) $(id).onclick=()=>{page+=delta;render();$('results').scrollIntoView({behavior:'smooth'});$('results').focus({preventScroll:true});};
  window.addEventListener('popstate',restore); restore();
}
init().catch(()=> { $('count').textContent='Unable to load the catalog'; const p=el('p',null,'Please reload the page or browse the ');p.append(link('GitHub catalog','https://github.com/XuZikang/Awesome-MedIA-Fairness'));$('papers').replaceChildren(p); });
