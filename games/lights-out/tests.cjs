"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs");
const vm=require("node:vm");
const path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"index.html"),"utf8");
const source=html.match(/<script id="reaction-engine">([\s\S]*?)<\/script>/)[1];
const context=vm.createContext({});
vm.runInContext(source,context);
const Engine=context.SlipstreamReactionEngine;
function fixture(random=()=>0){
  let now=0,id=0;
  const timers=new Map(),frames=new Map(),emissions=[];
  const deps={
    now:()=>now,
    schedule:(fn,delay)=>{const key=++id;timers.set(key,{fn,at:now+delay});return key;},
    cancelSchedule:key=>timers.delete(key),
    frame:fn=>{const key=++id;frames.set(key,fn);return key;},
    cancelFrame:key=>frames.delete(key),
    random,
    onChange:s=>emissions.push(s)
  };
  const engine=new Engine(deps);
  const advance=ms=>{
    const target=now+ms;let count=0;
    while(true){
      const ready=[...timers].filter(([,t])=>t.at<=target).sort((a,b)=>a[1].at-b[1].at||a[0]-b[0])[0];
      if(!ready)break;
      if(++count>1000)throw new Error("Runaway timer");
      now=ready[1].at;timers.delete(ready[0]);ready[1].fn();
    }
    now=target;
  };
  const frame=()=>{
    now+=16;
    const queued=[...frames.values()];frames.clear();
    queued.forEach(fn=>fn(now));
  };
  const toGo=()=>{
    advance(2000);
    assert.equal(engine.state,"armed");
    advance(1200);
    assert.equal(engine.state,"cuePending");
    frame();
    assert.equal(engine.state,"go");
  };
  return {engine,timers,frames,emissions,advance,frame,toGo,get now(){return now;},setNow:value=>{now=value;}};
}
let passed=0;
function test(name,fn){fn();passed++;console.log("PASS "+name);}
test("five lamps stage, randomized hold, then frame-bound cue",()=>{
  const f=fixture();f.engine.startSession();
  assert.equal(f.engine.lights,1);
  f.advance(499);assert.equal(f.engine.lights,1);
  f.advance(1);assert.equal(f.engine.lights,2);
  f.advance(1500);assert.equal(f.engine.lights,5);assert.equal(f.engine.state,"armed");
  f.advance(1199);assert.equal(f.engine.state,"armed");
  f.advance(1);assert.equal(f.engine.state,"cuePending");assert.equal(f.engine.goAt,null);
  f.frame();assert.equal(f.engine.goAt,f.now);assert.equal(f.engine.lights,0);
});
test("reaction excludes the timeout-to-render gap",()=>{
  const f=fixture();f.engine.startSession();f.advance(3200);
  f.advance(90);assert.equal(f.engine.state,"cuePending");
  f.frame();f.advance(237);f.engine.react();
  assert.equal(f.engine.results[0].ms,237);assert.equal(f.engine.state,"result");
});
test("early press counts once and removes all queued work",()=>{
  const f=fixture();f.engine.startSession();f.engine.react();f.engine.react();
  assert.equal(f.engine.results.length,1);assert.equal(f.engine.results[0].kind,"false_start");
  assert.equal(f.timers.size,0);assert.equal(f.frames.size,0);
  f.advance(10000);f.frame();assert.equal(f.engine.state,"result");
});
test("press in hold is a false start",()=>{
  const f=fixture();f.engine.startSession();f.advance(2000);f.engine.react();
  assert.equal(f.engine.results[0].kind,"false_start");
});
test("press before cue animation frame is a false start",()=>{
  const f=fixture();f.engine.startSession();f.advance(3200);f.engine.react();f.frame();
  assert.equal(f.engine.state,"result");assert.equal(f.engine.results[0].kind,"false_start");
});
test("duplicate input cannot create two outcomes",()=>{
  const f=fixture();f.engine.startSession();f.toGo();f.advance(180);
  assert.equal(f.engine.react(),true);assert.equal(f.engine.react(),false);
  assert.equal(f.engine.results.length,1);
});
test("five valid rounds end with correct median and best",()=>{
  const f=fixture();f.engine.startSession();
  [200,220,190,250,225].forEach((ms,i)=>{if(i)f.engine.nextRound();f.toGo();f.advance(ms);f.engine.react();});
  const s=f.engine.snapshot();assert.equal(s.state,"complete");assert.equal(s.summary.median,220);assert.equal(s.summary.best,190);assert.equal(s.summary.valid,5);assert.equal(f.engine.nextRound(),false);
});
test("false starts count towards five attempts but not the median",()=>{
  const f=fixture();f.engine.startSession();
  [100,null,300,null,200].forEach((ms,i)=>{if(i)f.engine.nextRound();if(ms===null)f.engine.react();else{f.toGo();f.advance(ms);f.engine.react();}});
  const s=f.engine.snapshot();assert.equal(s.state,"complete");assert.equal(s.summary.valid,3);assert.equal(s.summary.falseStarts,2);assert.equal(s.summary.median,200);assert.equal(s.summary.best,100);
});
test("all-false run has no invented timing score",()=>{
  const f=fixture();f.engine.startSession();
  for(let i=0;i<5;i++){if(i)f.engine.nextRound();f.engine.react();}
  const s=f.engine.snapshot();assert.equal(s.state,"complete");assert.equal(s.summary.median,null);assert.equal(s.summary.best,null);
});
test("even valid-count median averages the centre pair",()=>{
  const s=Engine.summarize([{kind:"valid",ms:110},{kind:"valid",ms:210},{kind:"false_start"}]);
  assert.equal(s.median,160);assert.equal(s.valid,2);assert.equal(s.falseStarts,1);
});
test("visibility/blur cancellation preserves attempt count and clears work",()=>{
  const f=fixture();f.engine.startSession();f.advance(2000);
  f.engine.cancel("Tab hidden");assert.equal(f.engine.state,"cancelled");assert.equal(f.engine.results.length,0);assert.equal(f.timers.size,0);
  assert.equal(f.engine.nextRound(),true);assert.equal(f.engine.snapshot().round,1);assert.equal(f.engine.lights,1);
});
test("cancellation during go clears timing and prevents recording",()=>{
  const f=fixture();f.engine.startSession();f.toGo();f.engine.cancel("Blur");
  assert.equal(f.engine.goAt,null);assert.equal(f.engine.react(),false);assert.equal(f.engine.results.length,0);
});
test("ten-second no-response window cancels without a result",()=>{
  const f=fixture();f.engine.startSession();f.toGo();f.advance(10000);
  assert.equal(f.engine.state,"cancelled");assert.equal(f.engine.results.length,0);
});
test("delayed event after timeout limit cannot save an oversized score",()=>{
  const f=fixture();f.engine.startSession();f.toGo();f.setNow(f.now+11000);f.engine.react();
  assert.equal(f.engine.state,"cancelled");assert.equal(f.engine.results.length,0);
});
test("new session during an active round restarts cleanly",()=>{
  const f=fixture();f.engine.startSession();f.advance(500);const id=f.engine.sessionId;
  f.engine.startSession();assert.equal(f.engine.sessionId,id+1);assert.equal(f.engine.state,"countdown");assert.equal(f.engine.lights,1);assert.equal(f.timers.size,1);
});
test("stale callback from an old generation cannot change new round",()=>{
  const f=fixture();f.engine.startSession();const stale=[...f.timers.values()][0].fn;
  f.engine.startSession();stale();assert.equal(f.engine.lights,1);
});
test("clamped random value stays within finite hold bounds",()=>{
  const f=fixture(()=>1);f.engine.startSession();f.advance(2000);f.advance(3799);
  assert.equal(f.engine.state,"armed");f.advance(1);assert.equal(f.engine.state,"cuePending");
});
test("invalid random value falls back to minimum hold",()=>{
  const f=fixture(()=>NaN);f.engine.startSession();f.advance(3200);assert.equal(f.engine.state,"cuePending");
});
test("negative elapsed clock cancels instead of showing negative time",()=>{
  const f=fixture();f.engine.startSession();f.toGo();f.setNow(f.now-1);f.engine.react();
  assert.equal(f.engine.state,"cancelled");assert.equal(f.engine.results.length,0);
});
test("snapshots protect internal round data from consumers",()=>{
  const f=fixture();f.engine.startSession();f.toGo();f.advance(200);f.engine.react();
  const s=f.engine.snapshot();s.results[0].ms=0;assert.equal(f.engine.results[0].ms,200);
});
test("idle input and cancellation do not invent attempts",()=>{
  const f=fixture();assert.equal(f.engine.react(),false);assert.equal(f.engine.cancel("Hidden"),false);assert.equal(f.engine.results.length,0);
});
test("page is self-contained and includes local-only, accessibility hooks",()=>{
  assert(!/<script[^>]*src=/.test(html));assert(!/<link[^>]*href=["']https?:/.test(html));
  assert(!/\bfetch\s*\(/.test(html));assert(html.includes('aria-live="polite"'));
  assert(html.includes('prefers-reduced-motion'));assert(html.includes('e.repeat'));
  assert(html.includes('visibilitychange'));assert(html.includes('get("embed")'));
});
console.log("\n"+passed+" tests passed.");

