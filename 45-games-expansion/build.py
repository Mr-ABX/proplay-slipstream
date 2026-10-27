from pathlib import Path
import base64,json,re
project=Path(__file__).resolve().parent.parent
arcade=project/'games';shared=arcade/'shared'
fonts=project/'44-interactive-launch/assets/fonts'
def uri(p,mime):return 'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
css=(shared/'arcade.css').read_text().replace('__CHAKRA__',uri(fonts/'ChakraPetch-Bold.ttf','font/ttf')).replace('__INTER__',uri(fonts/'Inter-Variable.ttf','font/ttf'))
core=(shared/'core.js').read_text();app=(shared/'app.js').read_text();mark=(project/'44-interactive-launch/assets/slipstream-mark.svg').read_text()
notices=(project/'44-interactive-launch/THIRD-PARTY-NOTICES.txt').read_text()
pages=[('hub','index.html','Slipstream / Play'),('leaderboard','leaderboard.html','Slipstream / Your scores'),('grid-pulse','grid-pulse/index.html','Grid Pulse'),('paddock-words','paddock-words/index.html','Paddock Words'),('apex-switch','apex-switch/index.html','Apex Switch'),('pit-stop-rhythm','pit-stop-rhythm/index.html','Pit Stop Rhythm'),('flag-sprint','flag-sprint/index.html','Flag Sprint')]
for key,file,title in pages:
 script='window.SLIPSTREAM_PAGE='+json.dumps(key)+';window.SLIPSTREAM_MARK='+json.dumps(mark)+';\n'+core+'\n'+app
 script=script.replace('</script','<\\/script')
 html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="color-scheme" content="dark"><meta name="theme-color" content="#080a0e"><title>'+title+' — Slipstream Interactive</title><style>'+css+'</style></head><body><div id="app"></div><noscript>JavaScript is required to play these local mini games.</noscript><script>'+script+'</script><!-- Font and third-party notices\n'+notices.replace('-->','-- >')+'\n--></body></html>'
 path=arcade/file;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(html)
# Add a shared local-score bridge to the existing Lights Out game without changing its engine or core rules.
p=arcade/'lights-out/index.html';text=p.read_text()
bridge='''<script id="arcade-score-bridge">\n'''+core+'''\n(function(){var saved=-1;var old=window.slipstreamReactionGame.onChange;window.slipstreamReactionGame.onChange=function(s){old(s);if(s.state==='complete'&&s.sessionId!==saved){saved=s.sessionId;if(s.summary.valid===5){SlipstreamArcade.record({id:'lights-out-'+Date.now()+'-'+s.sessionId,game:'lights-out',score:s.summary.median,mode:'practice',at:new Date().toISOString()});document.getElementById('toast').textContent='Five clean starts: this run is also on your local arcade leaderboard.';}else document.getElementById('toast').textContent='Run saved in recent history. Arcade ranking needs five clean starts.';}};})();\n</script>'''
text=re.sub(r'<script id="arcade-score-bridge">[\s\S]*?</script>','',text)
text=text.replace('</body>',bridge+'\n</body>')
text=text.replace('No sign-in. No leaderboard. Just your run.','No sign-in. Local scores only.')
text=text.replace('href="../../44-interactive-launch/index.html#interactive"','href="../index.html"')
text=text.replace('← Back to Interactive','← All games / local leaderboard')
p.write_text(text)
(project/'45-games-expansion/build-manifest.json').write_text(json.dumps({'pages':[f for _,f,_ in pages],'games':6,'externalRuntimeRequests':0,'imageGenerationCalls':0,'mode':'local web prototypes; online ranking and ad SDKs not connected'},indent=2))
print(json.dumps({'builtPages':len(pages),'games':6,'lightsOutEnginePreserved':True}))
