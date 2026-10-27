
const p=await figma.getNodeByIdAsync("2:2");await figma.setCurrentPageAsync(p);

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

if(cc.some(c=>c.name==="Slipstream · Redline"))throw new Error("Redline already exists; inspect before retry");
const red=figma.variables.createVariableCollection("Slipstream · Redline");red.renameMode(red.modes[0].modeId,"Value");
const rgb=h=>({r:parseInt(h.slice(1,3),16)/255,g:parseInt(h.slice(3,5),16)/255,b:parseInt(h.slice(5,7),16)/255,a:1});
const nv=[];function tok(name,value,scopes){const v=figma.variables.createVariable(name,red,typeof value==="number"?"FLOAT":"COLOR");v.setValueForMode(red.modes[0].modeId,typeof value==="number"?value:rgb(value));v.scopes=scopes;v.setVariableCodeSyntax("WEB","var(--ss-redline-"+name.replaceAll("/","-")+")");nv.push(v);return v;}
const action=tok("primitive/red/600","#D91D35",[]);
const actionPressed=tok("primitive/red/700","#B8122A",[]);
const ink=tok("primitive/white","#FFFFFF",[]);
function alias(name,v,scopes){const s=figma.variables.createVariable(name,red,v.resolvedType);s.setValueForMode(red.modes[0].modeId,{type:"VARIABLE_ALIAS",id:v.id});s.scopes=scopes;s.setVariableCodeSyntax("WEB","var(--ss-redline-"+name.replaceAll("/","-")+")");nv.push(s);return s;}
tokens["color/action/primary"]=alias("color/action/primary",action,["FRAME_FILL","SHAPE_FILL"]);
tokens["color/action/pressed"]=alias("color/action/pressed",actionPressed,["FRAME_FILL","SHAPE_FILL"]);
tokens["color/action/on-primary"]=alias("color/action/on-primary",ink,["TEXT_FILL"]);
const logo=note(figma.createNodeFromSvg("<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"1254\" height=\"1254\" viewBox=\"0 0 1254 1254\"><defs><radialGradient id=\"red\"><stop stop-color=\"#F01322\"/><stop offset=\".68\" stop-color=\"#C80818\"/><stop offset=\"1\" stop-color=\"#70040C\"/></radialGradient></defs><rect width=\"1254\" height=\"1254\" fill=\"url(#red)\"/><g fill=\"#fff\"><path d=\"M450 485 L512 437 H1182 L1119 485 Z\"/><path d=\"M234 642 L383 534 Q401 521 424 521 L1040 524 L761 772 H702 L926 574 L816 618 Q520 614 234 642 Z\"/><path d=\"M78 813 L286 674 H728 L595 772 Z\"/></g></svg>"));logo.name="Slipstream / Supplied emblem / Vector recreation";logo.resize(320,320);logo.x=1300;logo.y=80;
for(const n of logo.findAll(()=>true))ids.push(n.id);
const board=box(p,"Slipstream / Redline component review / v0.2",780,"color/bg/canvas");board.x=1300;board.y=460;
await text(board,"Title","Redline / Component kit","Display",748);
await text(board,"Status","DRAFT · User-supplied emblem recreated as SVG. Red actions, graphite surfaces. Previous mint foundations preserved.", "Body",748);
const library={};const sets=[];
async function family(name,variants,build){const comps=[];for(const v of variants){const c=main("State="+v);await build(c,v);comps.push(c);}const s=note(figma.combineAsVariants(comps,p));s.name="Slipstream/"+name;s.description="Draft Redline "+name+". Use variables and text properties; Flutter behavior must be implemented and tested.";s.x=2200;s.y=80+sets.length*380;comps.forEach((c,i)=>{c.x=24+(i%2)*390;c.y=40+Math.floor(i/2)*180;});s.resize(800,70+Math.ceil(comps.length/2)*180);sets.push(s);library[name]=comps;await text(board,name,name,"Title",748);const row=note(figma.createAutoLayout("HORIZONTAL",{name:name+" examples",itemSpacing:16}));row.fills=[];board.appendChild(row);for(const c of comps.slice(0,2))inst(row,c);return comps;}
await family("Button",["Default","Pressed","Disabled","Loading"],async(c,v)=>{c.resize(350,52);c.primaryAxisSizingMode="FIXED";c.primaryAxisAlignItems="CENTER";c.counterAxisAlignItems="CENTER";fill(c,v==="Pressed"?"color/action/pressed":v==="Disabled"?"color/bg/surface":"color/action/primary");const t=await text(c,"Label",v==="Loading"?"Working…":"Set reminder","Label",318,v==="Disabled"?"color/text/secondary":"color/action/on-primary");t.textAlignHorizontal="CENTER";property(c,t,"Label");});
await family("Status badge",["Upcoming","Finished","Delayed","Offline"],async(c,v)=>{c.resize(350,48);c.primaryAxisSizingMode="FIXED";c.primaryAxisAlignItems="CENTER";const t=await text(c,"Status",v,"Label",318,v==="Delayed"?"color/status/warning":"color/text/secondary");property(c,t,"Status");});
await family("Session row",["Upcoming","Reminder set"],async(c,v)=>{property(c,await text(c,"Session","Qualifying","Title"),"Session");property(c,await text(c,"Time","Saturday · 18:00","Body"),"Time");property(c,await text(c,"Meta",v==="Reminder set"?"Reminder on · Your local time":"Your local time","Caption",318,"color/text/secondary"),"Meta");});
await family("Spoiler card",["Hidden","Revealed"],async(c,v)=>{property(c,await text(c,"Title",v==="Hidden"?"Catch up on your terms":"Weekend catch-up","Title"),"Title");property(c,await text(c,"Body",v==="Hidden"?"Results are hidden. Open when you are ready.":"Read a short, sourced recap of the session.","Body"),"Body");property(c,await text(c,"Action",v==="Hidden"?"Reveal catch-up →":"Read recap →","Label"),"Action");});
await family("Navigation",["Home","Weekend","Standings","Settings"],async(c,v)=>{c.layoutMode="HORIZONTAL";c.resize(350,64);c.primaryAxisSizingMode="FIXED";c.counterAxisAlignItems="CENTER";for(const s of ["Home","Weekend","Standings","Settings"]){const t=await text(c,s,s,"Caption",72,s===v?"color/text/primary":"color/text/secondary");t.textAlignHorizontal="CENTER";}space(c,"spacing/1");});
await family("Premium card",["Default"],async(c,v)=>{await text(c,"Title","Make race weekends yours","Title");await text(c,"Body","Personal widgets and flexible reminders. Proposed Plus benefits.","Body");inst(c,library.Button[0],{[Object.keys(library.Button[0].componentPropertyDefinitions)[0]]:"Explore Plus"});});
await text(board,"Policy","Free: schedules, results and basic standings.\nPlus proposal: personalization and advanced reminders.\nDo not promise licensed live data, revenue or pricing before verification.","Body",748);
await board.screenshot({scale:.65});
return {createdNodeIds:ids,variables:nv.map(v=>({id:v.id,name:v.name,scopes:v.scopes,values:v.valuesByMode})),collectionId:red.id,logoId:logo.id,reviewId:board.id,components:Object.fromEntries(Object.entries(library).map(([k,v])=>[k,v.map(c=>({id:c.id,name:c.name,properties:c.componentPropertyDefinitions}))])),sets:sets.map(s=>({id:s.id,name:s.name}))};

