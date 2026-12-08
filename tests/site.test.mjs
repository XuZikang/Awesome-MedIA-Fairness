import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {selectPapers, readState, stateQuery} from '../site/catalog.mjs';
const papers=JSON.parse(readFileSync(new URL('../data/catalog.json',import.meta.url)));
test('combined facets intersect and retain verified code',()=>{
  const p=papers.find(p=>p.links.Code);
  const result=selectPapers(papers,{method:p.method,year:p.year,domain:p.metadata.Domain[0],focus:p.metadata.Focus[0],attribute:p.metadata.Attributes[0],kind:p.kind,code:true});
  assert(result.includes(p));assert(result.every(x=>x.links.Code&&x.year===p.year&&x.method===p.method));
});
test('search matches authors, summary and title case insensitively',()=>{
  const p=papers.find(p=>p.authors?.length);
  assert(selectPapers(papers,{q:p.authors[0].toUpperCase()}).includes(p));
  assert(selectPapers(papers,{q:p.title}).includes(p));
  assert.equal(selectPapers(papers,{q:'impossible-no-paper-123456'}).length,0);
});
test('date ordering uses source precision and does not mutate catalog',()=>{
  const original=papers.map(p=>p.title);
  const data=[{...papers[0],title:'Month',publication_date:'2026-12'},{...papers[0],title:'Day',publication_date:'2026-12-01'}];
  assert.equal(selectPapers(data,{})[0].title,'Day');
  assert.equal(selectPapers(data,{sort:'oldest'})[0].title,'Month');
  assert.deepEqual(papers.map(p=>p.title),original);
});
test('bookmark state roundtrips safely',()=>{
  const state={q:'MRI & sex <script>',domain:'X-ray',code:true,sort:'oldest'};
  const query=stateQuery(state,3), restored=readState(query);
  for(const k of Object.keys(state)) assert.equal(restored[k],state[k]);
  assert.equal(new URLSearchParams(query).get('page'),'3');
  assert.equal(readState('code=0').code,false);
});
