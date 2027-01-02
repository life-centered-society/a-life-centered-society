// Minimal DOM contract harness. This tests application logic, not browser rendering or accessibility.
"use strict";
const fs=require("node:fs"), vm=require("node:vm"), assert=require("node:assert/strict");
const path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"../site/knowledge/index.html"),"utf8");
const seed=html.match(/<script id="seed" type="application\/json">([\s\S]*?)<\/script>/)[1];
const catalogue=html.match(/<script id="catalog" type="application\/json">([\s\S]*?)<\/script>/)[1];
const app=html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
class El{
 constructor(tag="div"){this.tagName=tag;this.children=[];this.value="";this.textContent="";this.dataset={};this.attrs={};this.listeners={};this.hidden=false;this.disabled=false;this.checked=false;}
 append(...n){this.children.push(...n);}
 replaceChildren(...n){this.children=[...n];this.textContent="";}
 setAttribute(k,v){this.attrs[k]=v;}
 removeAttribute(k){delete this.attrs[k];}
 addEventListener(k,v){this.listeners[k]=v;}
 focus(){} scrollIntoView(){} remove(){} click(){if(this.listeners.click)this.listeners.click({preventDefault(){}});}
 reset(){for(const id of ["target","kind","actor","body","source","limits"]){els[id].value="";}els.permission.checked=false;}
 reportValidity(){return true;}
}
const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
const els=Object.fromEntries(ids.map(id=>[id,new El()]));
els.seed.textContent=seed;
els.catalog.textContent=catalogue;
const nav=["explore","archive","inquiry","contribute","about"].map(v=>{let e=new El("button");e.dataset.view=v;return e;});
const open=new El("button");open.dataset.open="P01";
let captured=null;
const doc={getElementById:id=>els[id],createElement:t=>new El(t),querySelectorAll:q=>q==="[data-view]"?nav:q==="[data-open]"?[open]:[],body:new El("body")};
const context=vm.createContext({document:doc,innerWidth:1000,console,Date,JSON,Map,Blob:class {constructor(parts){captured=parts[0];}},URL:{createObjectURL:()=>"blob:test",revokeObjectURL:()=>{}},setTimeout:f=>f(),confirm:()=>true});
vm.runInContext(app,context);
const data=JSON.parse(seed);assert.equal(data.records.length,15);assert.equal(data.sources.length,10);
const ri=new Set(data.records.map(r=>r.id)),si=new Set(data.sources.map(s=>s.id));assert.equal(ri.size,15);assert.equal(si.size,10);
for(const r of data.records){for(const x of r.related)assert(ri.has(x));for(const x of r.sources)assert(si.has(x));for(const k of ["context","method","endpoint","limits","counter","status"])assert(r[k]);}
assert.equal(els.records.children.length,15);assert.equal(els.count.textContent,"15 of 15 records");
els.search.value="freight";els.search.listeners.input();assert(els.records.children.length>0&&els.records.children.length<15);
els.search.value="nonexistent";els.search.listeners.input();assert.equal(els.count.textContent,"0 of 15 records");
els.search.value="";els.type.value="Question";els.type.listeners.change();assert.equal(els.count.textContent,"4 of 15 records");
els.status.value="Proposed";els.status.listeners.change();assert.equal(els.count.textContent,"0 of 15 records");
els.type.value="";els.status.value="";els.type.listeners.change();
vm.runInContext('openRecord("C02")',context);assert.equal(els.detail.children[1].textContent,"Fish passage does not establish population renewal");
nav[2].click();assert.equal(els.inquiry.hidden,false);assert.equal(els.gaps.children.length,4);
open.click();assert.equal(els.explore.hidden,false);
const submit=()=>els.draftForm.listeners.submit({preventDefault(){}});
els.target.value="P01";els.kind.value="Counterevidence";els.actor.value="AI-generated";els.body.value="<img src=x onerror=alert(1)>";els.limits.value="Test only";els.permission.checked=true;
submit();assert(els.feedback.textContent.includes("Provide a source"));assert(els.export.disabled);
els.source.value="LCSP";submit();assert(!els.export.disabled);assert.equal(els.drafts.children.length,1);
const first=els.drafts.children[0];assert(first.children.some(c=>c.textContent==="<img src=x onerror=alert(1)>"));
first.children.at(-1).click();els.body.value="Revised";els.permission.checked=true;submit();assert.equal(els.drafts.children.length,2);
els.export.click();const output=JSON.parse(captured);assert.equal(output.drafts.length,2);assert.equal(output.drafts[1].supersedes,output.drafts[0].eventId);assert.equal(output.drafts[0].body,"<img src=x onerror=alert(1)>");assert.equal(output.drafts[1].revision,2);
els.clear.click();assert(els.export.disabled);assert.equal(els.drafts.children.length,0);
nav[1].click();assert.equal(els.archive.hidden,false);assert.equal(els.archiveCount.textContent,"259 of 259 files");assert.equal(els.archiveRecords.children.length,30);els.archiveMore.click();assert.equal(els.archiveRecords.children.length,60);els.archiveSearch.value="water";els.archiveSearch.listeners.input();assert.notEqual(els.archiveCount.textContent,"259 of 259 files");assert(els.archiveRecords.children.length>0);
assert(!app.includes("innerHTML"));assert(!/\bfetch\s*\(|XMLHttpRequest|localStorage|sessionStorage/.test(app));
console.log("PASS: 259-file archive navigation and search, seed IDs and references, record fields, filters, details, navigation, source-required drafts, literal text, revisions, export payload, clear; static check for network/storage/innerHTML. DOM mock only.");
