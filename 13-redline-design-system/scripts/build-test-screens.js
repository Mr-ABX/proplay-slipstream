
const p=await figma.getNodeByIdAsync("2:3");await figma.setCurrentPageAsync(p);
if(p.children.some(n=>n.name==="Slipstream / Redline test screens"))throw new Error("Screens already exist");

const ids=[];const note=n=>{ids.push(n.id);return n;};
const vv=await figma.variables.getLocalVariablesAsync();const cc=await figma.variables.getLocalVariableCollectionsAsync();
const semantic=cc.find(c=>c.name==="Slipstream · Semantic / Draft");const tokens=Object.fromEntries(vv.filter(v=>v.variableCollectionId===semantic.id).map(v=>[v.name,v]));
const styles=Object.fromEntries((await figma.getLocalTextStylesAsync()).filter(s=>s.name.startsWith("Slipstream/")).map(s=>[s.name.split("/")[1],s]));
await Promise.all(["Regular","Bold"].map(style=>figma.loadFontAsync({family:"Inter",style})));
function fill(n,key){n.fills=[figma.variables.setBoundVariableForPaint({type:"SOLID",color:{r:0,g:0,b:0}},"color",tokens[key])];}
function space(n,k="spacing/4"){n.setBoundVariable("itemSpacing",tokens[k]);}
function pad(n,k="spacing/4"){for(const f of ["paddingTop","paddingBottom","paddingLeft","paddingRight"])n.setBoundVariable(f,tokens[k]);}
function radius(n){n.setBoundVariable("cornerRadius",tokens["radius/md"]);}
async function text(parent,name,value,sty="Body",width=320,key="color/text/primary"){const t=note(figma.createText());t.fontName=styles[sty].fontName;t.name=name;t.characters=value;await t.setTextStyleIdAsync(styles[sty].id);t.resize(width,30);t.textAutoResize="HEIGHT";parent.appendChild(t);t.layoutSizingVertical="HUG";fill(t,key);return t;}
function box(parent,name,w=350,bg="color/bg/surface"){const n=note(figma.createAutoLayout("VERTICAL",{name}));n.resize(w,100);n.primaryAxisSizingMode="AUTO";n.counterAxisSizingMode="FIXED";fill(n,bg);pad(n);space(n);radius(n);parent.appendChild(n);return n;}
function main(name,w=350){const c=note(figma.createComponent());c.name=name;c.layoutMode="VERTICAL";c.resize(w,100);c.primaryAxisSizingMode="AUTO";c.counterAxisSizingMode="FIXED";pad(c);space(c,"spacing/2");radius(c);fill(c,"color/bg/surface");return c;}
function property(c,t,name){const k=c.addComponentProperty(name,"TEXT",t.characters);t.componentPropertyReferences={characters:k};return k;}
function inst(parent,c,props={}){const i=note(c.createInstance());parent.appendChild(i);if(Object.keys(props).length)i.setProperties(props);return i;}

const red=cc.find(c=>c.name==="Slipstream · Redline");for(const v of vv.filter(v=>v.variableCollectionId===red.id&&v.name.startsWith("color/")))tokens[v.name]=v;
const comp={button:await figma.getNodeByIdAsync("9:18"),row:await figma.getNodeByIdAsync("9:48"),reminder:await figma.getNodeByIdAsync("9:52"),spoiler:await figma.getNodeByIdAsync("9:67"),premium:await figma.getNodeByIdAsync("9:119"),home:await figma.getNodeByIdAsync("9:86"),weekend:await figma.getNodeByIdAsync("9:91"),settings:await figma.getNodeByIdAsync("9:101")};
const wrap=box(p,"Slipstream / Redline test screens",1260,"color/bg/canvas");wrap.x=80;wrap.y=80;pad(wrap,"spacing/8");
await text(wrap,"Review heading","Slipstream / Redline v0.2","Display",1196);
await text(wrap,"Evidence label","DESIGN PROPOSAL · All race times and content below are illustrative. Plus benefits require validation.", "Body",1196,"color/text/secondary");
const screens=note(figma.createAutoLayout("HORIZONTAL",{name:"Home · Weekend · Plus"}));screens.fills=[];space(screens,"spacing/6");wrap.appendChild(screens);
async function screen(name,title,subtitle){const f=box(screens,name,382);fill(f,"color/bg/canvas");f.strokes=[figma.variables.setBoundVariableForPaint({type:"SOLID",color:{r:0,g:0,b:0}},"color",tokens["color/border/default"])];f.strokeWeight=1;
const bar=note(figma.createAutoLayout("HORIZONTAL",{name:"Brand header"}));space(bar);bar.fills=[];f.appendChild(bar);
const icon=note(figma.createNodeFromSvg("<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"1254\" height=\"1254\" viewBox=\"0 0 1254 1254\"><defs><radialGradient id=\"red\"><stop stop-color=\"#F01322\"/><stop offset=\".68\" stop-color=\"#C80818\"/><stop offset=\"1\" stop-color=\"#70040C\"/></radialGradient></defs><rect width=\"1254\" height=\"1254\" fill=\"url(#red)\"/><g fill=\"#fff\"><path d=\"M450 485 L512 437 H1182 L1119 485 Z\"/><path d=\"M234 642 L383 534 Q401 521 424 521 L1040 524 L761 772 H702 L926 574 L816 618 Q520 614 234 642 Z\"/><path d=\"M78 813 L286 674 H728 L595 772 Z\"/></g></svg>"));icon.resize(56,56);bar.appendChild(icon);for(const n of icon.findAll(()=>true))ids.push(n.id);
const labels=note(figma.createAutoLayout("VERTICAL",{name:"Brand lockup"}));labels.fills=[];bar.appendChild(labels);await text(labels,"Name","SLIPSTREAM","Title",270);await text(labels,"Status","INDEPENDENT FAN COMPANION","Caption",270,"color/text/secondary");
await text(f,"Title",title,"Display",350);await text(f,"Subtitle",subtitle,"Body",350,"color/text/secondary");return f;}
const home=await screen("01 / Home","Your weekend.\nIn the slipstream.","The next session, without the noise.");
const hero=main("Slipstream/Race card");hero.x=1600;hero.y=80;hero.description="Illustrative next-event card. Replace data from approved provider; never imply live accuracy.";
await text(hero,"Eyebrow","NEXT UP · DEMO EVENT","Label",318,"color/text/secondary");
await text(hero,"Race","British Grand Prix","Heading",318);
await text(hero,"Venue","Silverstone · Race weekend","Body",318);
await text(hero,"Countdown","01d 04h 20m","Display",318);
await text(hero,"Time","Qualifying · Saturday, 18:00\nYour local time · Asia/Karachi","Body",318);
const hb=inst(hero,comp.button,{"Label#9:4":"Set qualifying reminder"});hb.resize(318,52);const hbt=hb.findAllWithCriteria({types:["TEXT"]})[0];hbt.resize(286,hbt.height);hbt.textAutoResize="HEIGHT";
inst(home,hero);await text(home,"Section","Your weekend essentials","Title",350);inst(home,comp.spoiler);inst(home,comp.premium);inst(home,comp.home);
const weekend=await screen("02 / Weekend","The weekend,\nclearly mapped.","British Grand Prix · Demo schedule");
await text(weekend,"Timezone","All times: Asia/Karachi · Change in Settings","Caption",350,"color/text/secondary");
inst(weekend,comp.row,{"Session#9:16":"Practice 1","Time#9:17":"Friday · 16:30","Meta#9:18":"Illustrative · Session upcoming"});
inst(weekend,comp.row,{"Session#9:16":"Practice 2","Time#9:17":"Friday · 20:00","Meta#9:18":"Illustrative · Session upcoming"});
inst(weekend,comp.reminder,{"Session#9:16":"Qualifying","Time#9:17":"Saturday · 18:00"});
inst(weekend,comp.row,{"Session#9:16":"Race","Time#9:17":"Sunday · 18:00","Meta#9:18":"Illustrative · Session upcoming"});
await text(weekend,"Freshness","Demo data · In production, show last updated time and warn when data is stale.","Caption",350,"color/text/secondary");inst(weekend,comp.weekend);
const plus=await screen("03 / Plus offer","More yours.\nWith Plus.","A proposed offer to test with fans.");
await text(plus,"Eyebrow","PERSONALISE YOUR RACE WEEKEND","Label",350);
for(const [a,b] of [["Your colours, your home screen","Personal widget themes and layouts."],["Reminders that fit your day","Choose additional lead times and presets."],["A calmer companion","An ad-free experience, if ads are introduced."]]){const card=box(plus,a,350);await text(card,"Benefit",a,"Title",318);await text(card,"Description",b,"Body",318,"color/text/secondary");}
inst(plus,comp.button,{"Label#9:4":"See available plans"});
await text(plus,"Offer disclosure","Concept only. Benefits and price are not final.\nThe production offer must show store price, billing period, renewal terms and purchase restoration.","Caption",350,"color/text/secondary");
await text(plus,"Free assurance","Schedules, basic results and standings stay free.","Body",350);inst(plus,comp.settings);
const desc=wrap.findAll(()=>true);const counts={};for(const n of desc)counts[n.type]=(counts[n.type]||0)+1;
const imageNodes=desc.filter(n=>"fills" in n&&Array.isArray(n.fills)&&n.fills.some(f=>f.type==="IMAGE")).map(n=>({id:n.id,name:n.name}));
const fontFamilies=[...new Set(desc.filter(n=>n.type==="TEXT").map(n=>n.fontName.family))];
await wrap.screenshot({scale:.75});
return {createdNodeIds:[...new Set([...ids,...desc.map(n=>n.id),...hero.findAll(()=>true).map(n=>n.id)])],wrapperId:wrap.id,heroId:hero.id,screens:[home,weekend,plus].map(f=>({id:f.id,name:f.name,width:f.width,height:f.height})),nodeTypes:counts,imageNodes,fontFamilies,instances:desc.filter(n=>n.type==="INSTANCE").length};

