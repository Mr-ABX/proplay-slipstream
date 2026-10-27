
const p=figma.currentPage;
if(p.children.some(n=>n.name==="Slipstream / Home / Editable trace v1"))throw new Error("Home trace exists; inspect before retry");
await Promise.all(["Regular","Bold","Extra Bold","Bold Italic"].map(style=>figma.loadFontAsync({family:"Inter",style})));
const ids=[], comps={}, props={}, iconC={};const add=n=>{ids.push(n.id);return n;};
const rgb=h=>({r:parseInt(h.slice(1,3),16)/255,g:parseInt(h.slice(3,5),16)/255,b:parseInt(h.slice(5,7),16)/255});
async function createVariableCollection(name,modeNames){const collection=figma.variables.createVariableCollection(name);const modeIds={};collection.renameMode(collection.modes[0].modeId,modeNames[0]);modeIds[modeNames[0]]=collection.modes[0].modeId;return {collection,modeIds};}
const {collection,modeIds}=await createVariableCollection("Slipstream / Home trace foundations",["Draft"]);
const vars={};
for(const [name,type,value,scopes] of [
["color/canvas","COLOR","#080A0E",["FRAME_FILL","SHAPE_FILL"]],
["color/surface","COLOR","#111419",["FRAME_FILL","SHAPE_FILL"]],
["color/elevated","COLOR","#20242C",["FRAME_FILL","SHAPE_FILL"]],
["color/text","COLOR","#F4F5F7",["TEXT_FILL"]],
["color/muted","COLOR","#A7AFBC",["TEXT_FILL"]],
["color/red","COLOR","#FA0737",["TEXT_FILL","FRAME_FILL","SHAPE_FILL","STROKE_COLOR"]],
["color/border","COLOR","#2B3039",["STROKE_COLOR"]],
["color/gold","COLOR","#E6AB4B",["TEXT_FILL","FRAME_FILL","SHAPE_FILL"]],
["color/blue","COLOR","#6FB3FF",["TEXT_FILL","FRAME_FILL","SHAPE_FILL"]],
["space/4","FLOAT",4,["GAP"]],["space/8","FLOAT",8,["GAP"]],["space/12","FLOAT",12,["GAP"]],["space/16","FLOAT",16,["GAP"]],["space/20","FLOAT",20,["GAP"]],
["radius/8","FLOAT",8,["CORNER_RADIUS"]],["radius/12","FLOAT",12,["CORNER_RADIUS"]],["radius/16","FLOAT",16,["CORNER_RADIUS"]]]){const v=figma.variables.createVariable(name,collection,type);v.scopes=scopes;v.setValueForMode(modeIds.Draft,type==="COLOR"?{...rgb(value),a:1}:value);v.setVariableCodeSyntax("WEB","var(--ss-home-"+name.replaceAll("/","-")+")");vars[name]=v;}
const st={};for(const [name,size,weight,line] of [["Home",34,"Extra Bold",110],["Race",24,"Extra Bold",104],["Heading",18,"Bold",125],["Title",15,"Bold",120],["Body",12,"Regular",140],["Small",10,"Regular",135],["Micro",8,"Regular",125],["Count",22,"Bold",115],["Wordmark",14,"Bold Italic",110]]){const s=figma.createTextStyle();s.name="Slipstream Home/"+name;s.fontName={family:"Inter",style:weight};s.fontSize=size;s.lineHeight={unit:"PERCENT",value:line};st[name]=s;}
function fill(n,key){n.fills=[figma.variables.setBoundVariableForPaint({type:"SOLID",color:{r:0,g:0,b:0}},"color",vars[key])];}
function gap(n,s=8){n.setBoundVariable("itemSpacing",vars["space/"+s]);}
function padding(n,s=16){for(const k of ["paddingTop","paddingBottom","paddingLeft","paddingRight"])n.setBoundVariable(k,vars["space/"+s]);}
function corner(n,r=12){n.setBoundVariable("cornerRadius",vars["radius/"+r]);}
function border(n){n.strokes=[figma.variables.setBoundVariableForPaint({type:"SOLID",color:{r:0,g:0,b:0}},"color",vars["color/border"])];n.strokeWeight=.6;}
function al(parent,name,dir="VERTICAL",w=350){const n=add(figma.createAutoLayout(dir,{name}));n.resize(w,10);n.primaryAxisSizingMode="AUTO";n.counterAxisSizingMode="FIXED";n.fills=[];gap(n);if(parent)parent.appendChild(n);return n;}
function fixed(n,w,h){n.resize(w,h);n.primaryAxisSizingMode="FIXED";n.counterAxisSizingMode="FIXED";}
function rect(parent,name,w,h,bg="color/elevated"){const n=add(figma.createRectangle());n.name=name;n.resize(w,h);fill(n,bg);if(parent)parent.appendChild(n);return n;}
async function tx(parent,name,value,style="Body",w=320,color="color/text"){const t=add(figma.createText());t.name=name;t.fontName=st[style].fontName;t.characters=value;await t.setTextStyleIdAsync(st[style].id);t.resize(w,20);t.textAutoResize="HEIGHT";parent.appendChild(t);t.layoutSizingVertical="HUG";fill(t,color);return t;}
function property(c,t,name){const k=c.addComponentProperty(name,"TEXT",t.characters);t.componentPropertyReferences={characters:k};return k;}
let ly=-574;function component(name,w,h){const c=add(figma.createComponent());c.name="Slipstream Home/"+name;c.layoutMode="VERTICAL";fixed(c,w,h);gap(c);c.fills=[];c.x=10500;c.y=ly;ly+=h+48;comps[name]=c;props[name]={};return c;}
function instance(parent,name,values={}){const i=add(comps[name].createInstance());parent.appendChild(i);const pp={};for(const [k,v] of Object.entries(values))pp[props[name][k]]=v;if(Object.keys(pp).length)i.setProperties(pp);return i;}
const paths={
bell:'<path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9M10 21h4"/>',
calendar:'<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 3v4m8-4v4M4 10h16M8 14h1m3 0h1m3 0h1M8 17h1m3 0h1"/>',
arrow:'<path d="M5 12h14m-6-6 6 6-6 6"/>',
external:'<path d="M14 4h6v6m0-6L10 14m0-10H4v16h16v-6"/>',
pin:'<path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2"/>',
home:'<path d="m3 10 9-7 9 7v11h-6v-7H9v7H3Z"/>',
news:'<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M8 7h8M8 11h8M8 15h6"/>',
trophy:'<path d="M8 3h8v7a4 4 0 0 1-8 0V3Zm0 2H4v4a4 4 0 0 0 4 4m8-8h4v4a4 4 0 0 1-4 4m-4 1v6m-4 1h8"/>',
flag:'<path d="M5 21V3m0 1c5-4 9 4 14 0v10c-5 4-9-4-14 0"/>',
grid:'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
award:'<circle cx="12" cy="8" r="5"/><path d="m8 12-2 9 6-3 6 3-2-9"/>'
};
for(const [name,path] of Object.entries(paths)){const c=component("Icon / "+name,20,20);c.layoutMode="NONE";const n=add(figma.createNodeFromSvg('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#B8C0CE" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+path+'</svg>'));c.appendChild(n);n.x=0;n.y=0;for(const x of n.findAll(()=>true))ids.push(x.id);iconC[name]=c;}
function icon(parent,name,size=20){const n=add(iconC[name].createInstance());parent.appendChild(n);n.resize(size,size);return n;}
const btn=component("Icon button",32,32);btn.primaryAxisAlignItems="CENTER";btn.counterAxisAlignItems="CENTER";fill(btn,"color/surface");corner(btn,16);border(btn);const initial=icon(btn,"arrow",18);const swap=btn.addComponentProperty("Icon","INSTANCE_SWAP",iconC.arrow.id);initial.componentPropertyReferences={mainComponent:swap};props["Icon button"].Icon=swap;
const section=component("Section heading",350,24);section.layoutMode="HORIZONTAL";section.counterAxisAlignItems="CENTER";gap(section,8);const accent=rect(section,"Red section marker",3,18,"color/red");accent.cornerRadius=1.5;props["Section heading"].Title=property(section,await tx(section,"Heading","Latest News","Heading",233),"Title");props["Section heading"].Action=property(section,await tx(section,"Action","View all","Small",58,"color/muted"),"Action");icon(section,"arrow",16);
const driver=component("Driver row",350,40);driver.layoutMode="HORIZONTAL";driver.counterAxisAlignItems="CENTER";gap(driver,8);fill(driver,"color/surface");driver.paddingLeft=12;driver.paddingRight=12;props["Driver row"].Rank=property(driver,await tx(driver,"Rank","1","Title",22,"color/muted"),"Rank");const face=rect(driver,"ASSET SLOT / Driver portrait",30,32);corner(face,8);const info=al(driver,"Driver identity","VERTICAL",213);gap(info,4);props["Driver row"].Name=property(driver,await tx(info,"Driver name","Andrea Kimi ANTONELLI","Body",213),"Name");props["Driver row"].Team=property(driver,await tx(info,"Team","● Mercedes","Micro",213,"color/muted"),"Team");const pts=al(driver,"Points","VERTICAL",44);gap(pts,4);fill(pts,"color/elevated");corner(pts,8);props["Driver row"].Points=property(driver,await tx(pts,"Points","340","Body",44),"Points");const pl=await tx(pts,"Unit","PTS","Micro",44,"color/muted");pl.textAlignHorizontal="CENTER";pts.findAllWithCriteria({types:["TEXT"]})[0].textAlignHorizontal="CENTER";
const team=component("Team row",350,40);team.layoutMode="HORIZONTAL";team.counterAxisAlignItems="CENTER";gap(team,8);fill(team,"color/surface");team.paddingLeft=12;team.paddingRight=12;props["Team row"].Rank=property(team,await tx(team,"Rank","1","Title",22,"color/muted"),"Rank");const teamArt=rect(team,"ASSET SLOT / Team emblem",30,30);teamArt.fills=[];const ti=al(team,"Team identity","VERTICAL",213);gap(ti,4);props["Team row"].Name=property(team,await tx(ti,"Team name","MERCEDES","Body",213),"Name");props["Team row"].Pair=property(team,await tx(ti,"Driver pair","ANT/RUS","Micro",213,"color/muted"),"Pair");const tp=al(team,"Points","VERTICAL",44);fill(tp,"color/elevated");gap(tp,4);corner(tp,8);props["Team row"].Points=property(team,await tx(tp,"Points","578","Body",44),"Points");const tl=await tx(tp,"Unit","PTS","Micro",44,"color/muted");tl.textAlignHorizontal="CENTER";tp.findAllWithCriteria({types:["TEXT"]})[0].textAlignHorizontal="CENTER";
const rec=component("Record card",110,76);padding(rec,8);gap(rec,4);fill(rec,"color/surface");corner(rec,8);props["Record card"].Category=property(rec,await tx(rec,"Category","DRIVER LEADER","Micro",94,"color/muted"),"Category");props["Record card"].Value=property(rec,await tx(rec,"Value","Andrea Kimi\nAntonelli","Small",94),"Value");props["Record card"].Metric=property(rec,await tx(rec,"Metric","340 PTS","Small",94,"color/red"),"Metric");
const nav=component("Navigation item",70,58);nav.primaryAxisAlignItems="CENTER";nav.counterAxisAlignItems="CENTER";gap(nav,4);const ni=icon(nav,"home",20);const nk=nav.addComponentProperty("Icon","INSTANCE_SWAP",iconC.home.id);ni.componentPropertyReferences={mainComponent:nk};props["Navigation item"].Icon=nk;props["Navigation item"].Label=property(nav,await tx(nav,"Label","Home","Micro",70,"color/muted"),"Label");nav.findAllWithCriteria({types:["TEXT"]})[0].textAlignHorizontal="CENTER";
const screen=al(p,"Slipstream / Home / Editable trace v1","VERTICAL",390);screen.x=9700;screen.y=-574;fill(screen,"color/canvas");gap(screen,12);padding(screen,20);screen.paddingTop=16;screen.paddingBottom=0;screen.clipsContent=false;
const header=al(screen,"01 / Brand & page heading","VERTICAL",350);gap(header,4);
const top=al(header,"Brand and quick actions","HORIZONTAL",350);top.counterAxisAlignItems="CENTER";gap(top,8);
const lockup=al(top,"Logo lockup","HORIZONTAL",266);lockup.counterAxisAlignItems="CENTER";gap(lockup,4);
const original=await figma.getNodeByIdAsync("1:3");const clone=add(original.clone());lockup.appendChild(clone);clone.name="Slipstream / Existing vector logo";clone.rescale(46/original.width);for(const n of clone.findAll(()=>true))ids.push(n.id);
await tx(lockup,"Wordmark","SLIPSTREAM","Wordmark",200);
instance(top,"Icon button",{Icon:iconC.bell.id});instance(top,"Icon button",{Icon:iconC.calendar.id});
await tx(header,"Page heading","Home","Home",350);const sub=await tx(header,"Tagline","YOUR FORMULA 1 COMPANION","Micro",350,"color/muted");sub.letterSpacing={unit:"PIXELS",value:1.8};
const race=al(screen,"02 / Next race card","VERTICAL",350);fixed(race,350,252);padding(race,12);gap(race,8);fill(race,"color/surface");border(race);corner(race,12);
const art=rect(race,"ASSET SLOT / COTA race artwork",350,162,"color/surface");art.layoutPositioning="ABSOLUTE";art.x=0;art.y=0;corner(art,12);
const r18=await tx(race,"Decorative round number","R18","Home",140,"color/muted");r18.layoutPositioning="ABSOLUTE";r18.x=202;r18.y=6;r18.opacity=.08;r18.fontSize=60;
await tx(race,"Race badge","● NEXT RACE  ·  ROUND 18","Micro",326,"color/red");
const flagSvg='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="14" viewBox="0 0 24 14"><rect width="24" height="14" fill="#fff"/><path d="M0 1h24M0 3h24M0 5h24M0 7h24M0 9h24M0 11h24M0 13h24" stroke="#D92E48"/><rect width="10" height="8" fill="#244685"/><path d="M2 2h1m2 0h1m2 0h1M2 4h1m2 0h1m2 0h1M2 6h1m2 0h1m2 0h1" stroke="#fff" stroke-width="1"/></svg>';
const flag=add(figma.createNodeFromSvg(flagSvg));race.appendChild(flag);for(const n of flag.findAll(()=>true))ids.push(n.id);
await tx(race,"Race title","United States\nGrand Prix","Race",310);
const venue=al(race,"Circuit","HORIZONTAL",326);gap(venue,4);icon(venue,"pin",12);await tx(venue,"Circuit name","Circuit of the Americas","Small",300,"color/muted");
const date=al(race,"Dates","HORIZONTAL",326);gap(date,4);icon(date,"calendar",12);await tx(date,"Event dates","23 – 25 October 2026","Small",300,"color/muted");
const summary=al(race,"Next session and countdown","HORIZONTAL",326);gap(summary,12);
const sess=al(summary,"Next session","VERTICAL",177);gap(sess,4);await tx(sess,"Label","NEXT SESSION","Micro",177,"color/muted");await tx(sess,"Session","Race Weekend","Title",177);await tx(sess,"Session time","Fri, 23 Oct · 20:00","Small",177,"color/muted");
const count=al(summary,"Countdown","VERTICAL",137);gap(count,4);await tx(count,"Label","RACE WEEKEND STARTS IN","Micro",137,"color/muted");await tx(count,"Value","10    03    40","Count",137);await tx(count,"Units","DAYS        HRS         MIN","Micro",137,"color/muted");
const actions=al(race,"Race actions","HORIZONTAL",326);gap(actions,8);const details=al(actions,"View race details","HORIZONTAL",234);details.counterAxisAlignItems="CENTER";gap(details,8);await tx(details,"Label","View race details","Small",100);instance(details,"Icon button",{Icon:iconC.arrow.id});instance(actions,"Icon button",{Icon:iconC.calendar.id});instance(actions,"Icon button",{Icon:iconC.external.id});
const news=al(screen,"03 / Latest News","VERTICAL",350);gap(news,8);instance(news,"Section heading",{Title:"Latest News",Action:"View all"});
const story=al(news,"Top story card","VERTICAL",350);fixed(story,350,138);padding(story,12);corner(story,12);fill(story,"color/surface");border(story);
const newsArt=rect(story,"ASSET SLOT / News photograph",350,138,"color/surface");newsArt.layoutPositioning="ABSOLUTE";newsArt.x=0;newsArt.y=0;corner(newsArt,12);
await tx(story,"Badge","TOP STORY","Micro",326,"color/red");const storyBottom=al(story,"Story text","VERTICAL",288);gap(storyBottom,4);storyBottom.layoutPositioning="ABSOLUTE";storyBottom.x=12;storyBottom.y=64;
await tx(storyBottom,"Source","F1 OFFICIAL · 2 hr ago","Micro",288,"color/muted");await tx(storyBottom,"Headline","Kimi’s title chance + should\ndrivers decide strategy? –\nUnited States GP Preview","Title",288);
const storyAction=instance(story,"Icon button",{Icon:iconC.external.id});storyAction.layoutPositioning="ABSOLUTE";storyAction.x=306;storyAction.y=94;
const dots=al(news,"Carousel pagination","HORIZONTAL",350);fixed(dots,350,5);dots.primaryAxisAlignItems="CENTER";gap(dots,4);for(let i=0;i<3;i++){const d=rect(dots,i===0?"Active":"Inactive",i===0?12:5,4,i===0?"color/red":"color/elevated");d.cornerRadius=2;}
const drivers=al(screen,"04 / Top Drivers","VERTICAL",350);gap(drivers,8);instance(drivers,"Section heading",{Title:"Top Drivers",Action:"View all"});const dr=al(drivers,"Driver rankings","VERTICAL",350);gap(dr,0);corner(dr,8);border(dr);
for(const v of [{Rank:"1",Name:"Andrea Kimi ANTONELLI",Team:"● Mercedes",Points:"340"},{Rank:"2",Name:"George RUSSELL",Team:"● Mercedes",Points:"238"},{Rank:"3",Name:"Lewis HAMILTON",Team:"● Ferrari",Points:"229"}])instance(dr,"Driver row",v);
const teams=al(screen,"05 / Top Teams","VERTICAL",350);gap(teams,8);instance(teams,"Section heading",{Title:"Top Teams",Action:"View all"});const tr=al(teams,"Team rankings","VERTICAL",350);gap(tr,0);corner(tr,8);border(tr);for(const v of [{Rank:"1",Name:"MERCEDES",Pair:"ANT/RUS",Points:"578"},{Rank:"2",Name:"FERRARI",Pair:"HAM/LEC",Points:"444"},{Rank:"3",Name:"MCLAREN",Pair:"NOR/PIA",Points:"339"}])instance(tr,"Team row",v);
const wall=al(screen,"06 / Wallpapers","VERTICAL",350);gap(wall,8);instance(wall,"Section heading",{Title:"Wallpapers",Action:"Explore"});const wallpaper=al(wall,"Wallpaper feature","VERTICAL",350);fixed(wallpaper,350,86);padding(wallpaper,12);corner(wallpaper,12);border(wallpaper);fill(wallpaper,"color/surface");const wp=rect(wallpaper,"ASSET SLOT / Wallpaper preview",350,86,"color/surface");wp.layoutPositioning="ABSOLUTE";wp.x=0;wp.y=0;corner(wp,12);
await tx(wallpaper,"Badge","WALLPAPER DROP","Micro",326,"color/red");await tx(wallpaper,"Headline","Built for race day.","Title",288);await tx(wallpaper,"Subtitle","Premium F1 artwork for your lock screen.","Small",288,"color/muted");
const records=al(screen,"07 / Records","VERTICAL",350);gap(records,8);instance(records,"Section heading",{Title:"Records",Action:"View all"});const rr=al(records,"Records cards","HORIZONTAL",350);gap(rr,8);instance(rr,"Record card",{Category:"DRIVER LEADER",Value:"Andrea Kimi\nAntonelli",Metric:"340 PTS"});instance(rr,"Record card",{Category:"TEAM LEADER",Value:"Mercedes",Metric:"578 PTS"});instance(rr,"Record card",{Category:"SEASON ROUNDS",Value:"2026 Season",Metric:"23 RACES"});
const bottom=al(screen,"08 / Bottom navigation","HORIZONTAL",350);fixed(bottom,350,58);gap(bottom,0);fill(bottom,"color/surface");border(bottom);
for(const [name,key] of [["Home","home"],["News","news"],["Standings","trophy"],["Races","flag"],["More","grid"]]){const i=instance(bottom,"Navigation item",{Label:name,Icon:iconC[key].id});if(name==="Home"){for(const t of i.findAllWithCriteria({types:["TEXT"]}))fill(t,"color/red");}}
const ns=screen.findAll(()=>true);const types={};for(const n of ns)types[n.type]=(types[n.type]||0)+1;
figma.viewport.scrollAndZoomIntoView([screen]);
return {createdNodeIds:[...new Set([...ids,...ns.map(n=>n.id)])],screen:{id:screen.id,name:screen.name,width:screen.width,height:screen.height,x:screen.x,y:screen.y},components:Object.fromEntries(Object.entries(comps).map(([k,c])=>[k,{id:c.id,properties:props[k]}])),collectionId:collection.id,variables:Object.values(vars).map(v=>({id:v.id,name:v.name})),styles:Object.values(st).map(s=>({id:s.id,name:s.name})),nodeTypes:types,fontFamily:"Inter (provisional visual match; exact source font unknown)",assetSlots:ns.filter(n=>n.name.startsWith("ASSET SLOT")).map(n=>({id:n.id,name:n.name,width:n.width,height:n.height})),imageFillNodes:ns.filter(n=>"fills" in n&&Array.isArray(n.fills)&&n.fills.some(f=>f.type==="IMAGE")).map(n=>({id:n.id,name:n.name}))};

