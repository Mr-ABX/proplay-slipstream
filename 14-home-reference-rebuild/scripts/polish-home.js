
await Promise.all(["Regular","Bold","Extra Bold","Bold Italic"].map(style=>figma.loadFontAsync({family:"Inter",style})));
const b=await figma.getNodeByIdAsync("12:107");const p=figma.currentPage;const ids=[],created=[];
const variables=await figma.variables.getLocalVariablesAsync();const red=variables.find(v=>v.name==="color/red");const blue=variables.find(v=>v.name==="color/blue");const gold=variables.find(v=>v.name==="color/gold");
function col(v){return figma.variables.setBoundVariableForPaint({type:"SOLID",color:{r:0,g:0,b:0}},"color",v);}
const identity=figma.createTextStyle();identity.name="Slipstream Home/Driver identity";identity.fontName={family:"Inter",style:"Regular"};identity.fontSize=10;identity.lineHeight={unit:"PERCENT",value:110};
const driver=await figma.getNodeByIdAsync("12:80");const name=driver.findAllWithCriteria({types:["TEXT"]}).find(t=>t.name==="Driver name");await name.setTextStyleIdAsync(identity.id);ids.push(name.id);
const driverInstances=b.findAllWithCriteria({types:["INSTANCE"]}).filter(n=>["12:223","12:232","12:241"].includes(n.id));
for(const [i,value] of driverInstances.map((n,j)=>[n,["Andrea Kimi\nANTONELLI","George\nRUSSELL","Lewis\nHAMILTON"][j]])){i.setProperties({"Name#12:4":value});const t=i.findAllWithCriteria({types:["TEXT"]}).find(t=>t.name==="Driver name");const start=value.indexOf("\n")+1;t.setRangeFontName(start,value.length,{family:"Inter",style:"Bold"});ids.push(i.id,t.id);}
const rec=await figma.getNodeByIdAsync("12:98");const ts=rec.findAllWithCriteria({types:["TEXT"]});
rec.layoutMode="HORIZONTAL";rec.itemSpacing=8;rec.counterAxisAlignItems="CENTER";
const award=await figma.getNodeByIdAsync("12:65");const ri=award.createInstance();created.push(ri.id);rec.insertChild(0,ri);const rk=rec.addComponentProperty("Icon","INSTANCE_SWAP",award.id);ri.componentPropertyReferences={mainComponent:rk};
const info=figma.createAutoLayout("VERTICAL",{name:"Record details",itemSpacing:4});created.push(info.id);info.resize(66,10);info.primaryAxisSizingMode="AUTO";info.counterAxisSizingMode="FIXED";info.fills=[];rec.appendChild(info);
for(const t of ts){info.appendChild(t);t.resize(66,t.height);t.textAutoResize="HEIGHT";ids.push(t.id);}
for(const [id,iconId,variable] of [["12:308","12:65",red],["12:312","12:56",blue],["12:316","12:53",gold]]){const r=await figma.getNodeByIdAsync(id);r.setProperties({[rk]:iconId});const m=r.findAllWithCriteria({types:["TEXT"]}).find(t=>t.name==="Metric");m.fills=[col(variable)];ids.push(r.id,m.id);}
const home=await figma.getNodeByIdAsync("12:321");home.fills=[{type:"SOLID",color:{r:.20,g:.015,b:.04},opacity:.6}];home.cornerRadius=12;for(const n of home.findAllWithCriteria({types:["VECTOR"]})){if(n.strokes.length)n.strokes=n.strokes.map(s=>s.type==="SOLID"?figma.variables.setBoundVariableForPaint(s,"color",red):s);ids.push(n.id);}ids.push(home.id);
for(const id of ["12:147","12:153"]){const n=await figma.getNodeByIdAsync(id);n.setBoundVariable("itemSpacing",null);n.itemSpacing=12;ids.push(n.id);}
const header=await figma.getNodeByIdAsync("12:108");header.setBoundVariable("itemSpacing",null);header.itemSpacing=0;ids.push(header.id);
const mainArt=await figma.getNodeByIdAsync("12:138");mainArt.fills=[{type:"GRADIENT_LINEAR",gradientTransform:[[1,0,0],[0,1,0]],gradientStops:[{position:0,color:{r:.08,g:.085,b:.10,a:1}},{position:1,color:{r:.07,g:.035,b:.045,a:1}}]}];ids.push(mainArt.id);
return {createdNodeIds:created,mutatedNodeIds:[...new Set(ids)],textStyle:{id:identity.id,name:identity.name},screen:{id:b.id,width:b.width,height:b.height},recordIconProperty:rk};

