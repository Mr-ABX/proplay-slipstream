const assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm'),path=require('path');
const source=fs.readFileSync(path.join(__dirname,'../games/shared/core.js'),'utf8');let passed=0;
function suite(storage){const box={module:{exports:{}},localStorage:storage,Date,Math,Number,JSON,Array,Object,String};box.globalThis=box;vm.runInNewContext(source,box);return box.module.exports;}
function store(){let v={};return{getItem:k=>v[k]||null,setItem:(k,x)=>v[k]=x,removeItem:k=>delete v[k]};}
function test(name,fn){fn();passed++;console.log('PASS '+name);}
let C=suite(store());const normal=x=>JSON.parse(JSON.stringify(x));
test('six distinct game definitions',()=>assert.equal(new Set(C.games.map(g=>g.id)).size,6));
test('UTC day does not use browser timezone',()=>assert.equal(C.day(new Date('2026-10-27T00:30:00+05:00')),'2026-10-26'));
test('seed is stable and random sequence repeatable',()=>{let a=C.rng(C.hash('same')),b=C.rng(C.hash('same'));for(let i=0;i<20;i++)assert.equal(a(),b());});
test('random values stay in 0–1 interval',()=>{let r=C.rng(3);for(let i=0;i<10000;i++){let n=r();assert(n>=0&&n<1);}});
test('exact word guess all correct',()=>assert.deepEqual(normal(C.feedback('BRAKE','BRAKE')),Array(5).fill('correct')));
test('duplicate letters cannot create extra present matches',()=>assert.deepEqual(normal(C.feedback('BRAKE','AAAAA')),['absent','absent','correct','absent','absent']));
test('correct letters consume duplicate inventory first',()=>assert.deepEqual(normal(C.feedback('LEVEL','HELLO')),['absent','correct','present','present','absent']));
test('length mismatch rejected',()=>assert.throws(()=>C.feedback('APEX','APEXX')));
test('original answer list has unique uppercase entries and clues',()=>{assert.equal(new Set(C.words.map(w=>w[0])).size,C.words.length);C.words.forEach(w=>{assert(/^[A-Z]{4,7}$/.test(w[0]));assert(w[1].length>15);});});
test('perfect rhythm hit gives100',()=>assert.equal(C.rhythmScore(.6,.6),100));
test('rhythm score clamped at zero',()=>assert.equal(C.rhythmScore(0,.8),0));
test('symmetrical rhythm deviation gives same result',()=>assert.equal(C.rhythmScore(.4,.5),C.rhythmScore(.6,.5)));
test('incorrect flag never earns speed points',()=>assert.equal(C.flagScore(false,0),0));
test('accuracy dominates speed',()=>assert(C.flagScore(true,10000)>C.flagScore(false,0)));
test('flag speed bonus capped100',()=>assert.equal(C.flagScore(true,-100),1100));
test('all ten flag questions have valid answers and explanations',()=>{assert.equal(C.flags.length,10);C.flags.forEach(q=>{assert(q.correct>=0&&q.correct<q.answers.length);assert(q.why.length>30);});});
const result=(id,game,score,mode='practice')=>({id,game,score,mode,at:'2026-10-27T00:00:00.000Z'});
test('valid score recorded once by ID',()=>{assert(C.record(result('one','apex-switch',3)));assert.equal(C.record(result('one','apex-switch',3)),false);assert.equal(C.records().length,1);});
test('unknown game rejected',()=>assert.equal(C.record(result('unknown','fake',0)),false));
test('non-finite and negative scores rejected',()=>{assert.equal(C.record(result('bad1','grid-pulse',NaN)),false);assert.equal(C.record(result('bad2','grid-pulse',-1)),false);});
test('invalid score mode rejected',()=>assert.equal(C.record(result('bad3','grid-pulse',10,'ranked-global')),false));
test('lower-is-better ranks separately',()=>{const a=[result('a','grid-pulse',1000),result('b','grid-pulse',900),result('c','apex-switch',30)];assert.equal(C.ordered(a,'grid-pulse')[0].id,'b');assert.equal(C.ordered(a,'grid-pulse').length,2);});
test('higher-is-better ranks correctly',()=>assert.equal(C.ordered([result('a','apex-switch',1),result('b','apex-switch',3)],'apex-switch')[0].id,'b'));
test('history capped300',()=>{for(let i=0;i<320;i++)C.record(result('n'+i,'apex-switch',i));assert.equal(C.records().length,300);});
test('local history clears',()=>{C.clear();assert.equal(C.records().length,0);});
test('read-blocked localStorage falls back to memory',()=>{let c=suite({getItem(){throw Error('blocked')},setItem(){throw Error('blocked')},removeItem(){throw Error('blocked')}});assert(c.record(result('mem','apex-switch',2)));assert.equal(c.records().length,1);c.clear();assert.equal(c.records().length,0);});
test('write-blocked localStorage preserves session results',()=>{let c=suite({getItem(){return null},setItem(){throw Error('quota')},removeItem(){}});c.record(result('mem','apex-switch',2));assert.equal(c.records().length,1);assert.equal(c.storageAvailable(),false);});
fs.writeFileSync(path.join(__dirname,'unit-results.json'),JSON.stringify({passed,failed:0},null,2));console.log(passed+' core checks passed');
