const fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=__dirname;
const inventory=JSON.parse(fs.readFileSync(path.join(root,'research/component-inventory.json'),'utf8'));
const esbuild=require(inventory.resolved.esbuild);
const py='/Users/anonymax/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3';
execFileSync(py,[path.join(root,'prepare-assets.py')],{stdio:'inherit'});
const css=fs.readFileSync(path.join(root,'src/styles.css'),'utf8').replace('__INTER_FONT__',uri('assets/fonts/Inter-Variable.ttf','font/ttf')).replace('__CHAKRA_FONT__',uri('assets/fonts/ChakraPetch-Bold.ttf','font/ttf'));
function uri(file,mime){return 'data:'+mime+';base64,'+fs.readFileSync(path.join(root,file)).toString('base64')}
const files={
home:'assets/web/home.webp',homeLight:'assets/web/home-light.webp',
races:'assets/web/races.webp',racesLight:'assets/web/races-light.webp',
drivers:'assets/web/drivers.webp',driversLight:'assets/web/drivers-light.webp',
news:'assets/web/news.webp',newsLight:'assets/web/news-light.webp',
hero:'assets/web/hero.webp',trails:'assets/web/trails.webp',silver:'assets/web/silver.webp',mark:'assets/slipstream-mark.svg'};
const assets=Object.fromEntries(Object.entries(files).map(([k,v])=>[k,uri(v,v.endsWith('.svg')?'image/svg+xml':'image/webp')]));
const gamePath=path.resolve(root,'../games/lights-out/index.html');
assets.gameStandalone=fs.readFileSync(gamePath,'utf8');
assets.gameEmbed=assets.gameStandalone.replace(/<head>/i,'<head><script>window.SLIPSTREAM_EMBED=true;</script>');
assets.research=fs.readFileSync(path.join(root,'research/interactive-tools-traffic-and-rights.md'),'utf8');
const credits=[
'SLIPSTREAM PROTOTYPE / ASSET NOTES',
'The unbranded hero car is illustrative AI-generated concept artwork, not documentary photography. Supplied abstract artwork is used as a design reference. App screens are Figma designs with sample content; no availability or live-data claim is implied.',
'Native landing-page components and game are original implementations. No competitor code, radio recordings, car models or marketplace demo media have been copied.',
...['25-screen-consistency-polish/asset-credits.md','21-home-refinement/asset-credits.md','28-standings-identities/asset-credits.md'].map(p=>fs.readFileSync(path.resolve(root,'../'+p),'utf8'))
];assets.credits=credits.join('\n\n');
fs.writeFileSync(path.join(root,'src/assets.generated.json'),JSON.stringify(assets));
const notices=[];
for(const [label,file]of [['React','react/LICENSE'],['React DOM','react-dom/LICENSE'],['Framer Motion','framer-motion/LICENSE.md']]){
const text=fs.readFileSync(path.join(inventory.nodeModules,file),'utf8');notices.push(label+'\n'+text);}
for(const f of ['OFL-Chakra-Petch.txt','OFL-Inter.txt'])notices.push(fs.readFileSync(path.join(root,'assets/fonts',f),'utf8'));
fs.writeFileSync(path.join(root,'THIRD-PARTY-NOTICES.txt'),notices.join('\n\n---\n\n'));
esbuild.build({entryPoints:[path.join(root,'src/App.jsx')],bundle:true,minify:true,write:false,format:'iife',target:['es2020'],platform:'browser',nodePaths:[inventory.nodeModules],define:{'process.env.NODE_ENV':'"production"'},legalComments:'inline',jsx:'automatic'}).then(result=>{
 const js=result.outputFiles[0].text.replace(/<\/script/gi,'<\\/script');
 const notice=notices.join('\n\n').replace(/-->/g,'-- >');
 const html='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark light"><meta name="description" content="Explore the Slipstream racing-companion preview, try the original Lights Out reaction game, and discover the wallpaper direction."><meta name="theme-color" content="#080a0e"><title>Slipstream — Race day and the days between</title><style>'+css+'</style></head><body><div id="root"><p style="padding:40px;font:16px Arial;color:white">Slipstream is loading.</p></div><noscript><p style="padding:40px">JavaScript is required for the interactive preview and game.</p></noscript><script>'+js+'</script><!-- Third-party notices\n'+notice+'\n--></body></html>';
 fs.writeFileSync(path.join(root,'index.html'),html);
 const out={htmlBytes:Buffer.byteLength(html),scriptBytes:Buffer.byteLength(js),generatedImages:2,externalRuntimeRequests:0,react:inventory.versions.react,motion:inventory.versions.framerMotion,entry:'index.html'};
 fs.writeFileSync(path.join(root,'build-manifest.json'),JSON.stringify(out,null,2));
 console.log(JSON.stringify(out,null,2));
}).catch(e=>{console.error(e);process.exit(1)});

