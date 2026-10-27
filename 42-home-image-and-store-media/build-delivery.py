from pathlib import Path
from io import BytesIO
import json, html, zipfile
from PIL import Image, ImageCms, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parent
manifest_path=ROOT/"design-manifest.json"
m=json.loads(manifest_path.read_text())
native={x["nodeId"]:Path(x["path"]) for x in m["nativePNGs"]}
profile=ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB"))
icc=profile.tobytes()
out=[]
for q in m["items"]:
    src=native[q["nodeId"]]
    im=Image.open(src)
    if im.size!=(q["w"],q["h"]):
        raise RuntimeError(f"Dimensions do not match: {q['key']} {im.size}")
    if "A" in im.getbands() and im.getchannel("A").getextrema()!=(255,255):
        if q["group"]!="handoff":
            raise RuntimeError(f"Unexpected transparency: {q['key']}")
        matte=Image.new("RGBA",im.size,"#eef0f4")
        matte.alpha_composite(im.convert("RGBA"))
        im=matte
    group=q["group"]
    if group=="apple-medium":
        dest=ROOT/"exports"/"apple"/"iphone-primary"/f"{q['index']:02}-{q['uiKey']}.png"
    elif group=="apple-large":
        dest=ROOT/"exports"/"apple"/"iphone-large"/f"{q['index']:02}-{q['uiKey']}.png"
    elif group=="google":
        dest=ROOT/"exports"/"google-play"/"screenshots"/f"{q['index']:02}-{q['uiKey']}.png"
    elif q["key"]=="play-feature":
        dest=ROOT/"exports"/"google-play"/"feature-graphic-1024x500.png"
    elif q["key"]=="google-icon":
        dest=ROOT/"exports"/"google-play"/"icon-512.png"
    elif q["key"]=="apple-icon":
        dest=ROOT/"exports"/"apple"/"icon-source-1024.png"
    else:
        dest=ROOT/"previews"/"store-media-handoff.png"
    dest.parent.mkdir(parents=True,exist_ok=True)
    rgb=im.convert("RGB")
    source_icc=im.info.get("icc_profile")
    if source_icc:
        rgb=ImageCms.profileToProfile(rgb,ImageCms.ImageCmsProfile(BytesIO(source_icc)),profile,outputMode="RGB")
    final=rgb.convert("RGBA") if q["key"]=="google-icon" else rgb
    final.save(dest,"PNG",optimize=True,icc_profile=icc)
    check=Image.open(dest)
    if check.size!=(q["w"],q["h"]) or check.mode!=("RGBA" if q["key"]=="google-icon" else "RGB"):
        raise RuntimeError(f"Final export mismatch: {dest}")
    if q["key"]=="google-icon":
        if check.getchannel("A").getextrema()!=(255,255) or dest.stat().st_size>1024*1024:
            raise RuntimeError("Play icon opacity or size limit failed")
    out.append({"key":q["key"],"nodeId":q["nodeId"],"group":group,"label":q["label"],"relativePath":dest.relative_to(ROOT).as_posix(),"width":check.width,"height":check.height,"mode":check.mode,"bytes":dest.stat().st_size})
m["finalExports"]=out
m["exportValidation"]={"files":len(out),"listingMediaFiles":len([q for q in out if q["group"]!="handoff"]),"passed":True,"screenshotAndFeatureMode":"RGB/no-alpha","googleIconMode":"RGBA/opaque/32-bit","googleIconLimitBytes":1024*1024,"aiGenerationCalls":0}
manifest_path.write_text(json.dumps(m,indent=2)+"\n")
public={"status":"DESIGN REVIEW — not verified device captures or published listings","assets":[{**q,"relativePath":q["relativePath"].removeprefix("exports/")} for q in out if q["group"]!="handoff"],"notes":["Check against shipped iOS/Android UI before uploading.","Confirm current feature/data/content rights and App Store Connect slots.","Flat Apple icon is source artwork; developers prepare platform appearances.","0 AI-generated images were used."]}
(ROOT/"exports"/"EXPORTS.json").write_text(json.dumps(public,indent=2)+"\n")
zip_path=ROOT/"exports"/"Slipstream-Store-Media-Review-Pack.zip"
with zipfile.ZipFile(zip_path,"w",zipfile.ZIP_DEFLATED) as z:
    for q in out:
        if q["group"]!="handoff":
            z.write(ROOT/q["relativePath"],q["relativePath"].removeprefix("exports/"))
    z.write(ROOT/"exports"/"EXPORTS.json","EXPORTS.json")
    z.writestr("README.txt","SLIPSTREAM STORE MEDIA — DESIGN REVIEW\n\n21 media files: 12 iPhone screenshots (six primary + six large), six Google Play screenshots, Play feature graphic, Play icon and Apple icon source. See EXPORTS.json for sizes and filenames.\n\nThe screen inserts are current Figma designs, not verified device captures. Check against shipped iOS/Android UI, real feature availability, current data and content rights before uploading. Confirm your App Store Connect slots. Flat Apple icon source still needs the developer’s platform/build handoff.\n\nResearch, official-source links and existing asset-credit notes are in research/. Nothing has been submitted or published. Zero AI-generated images were used.\n")
    for p in (ROOT/"research").rglob("*"):
        if p.is_file(): z.write(p,p.relative_to(ROOT).as_posix())
groups=[("apple-medium","App Store · Primary"),("apple-large","App Store · Large"),("google","Google Play"),("brand","Icons + feature"),("home-updated","Home image update")]
tabs="".join(f'<button type="button" class="tab" data-group="group{i}" aria-pressed="{str(i==0).lower()}">{html.escape(title)}</button>' for i,(g,title) in enumerate(groups))
sections=[]
for i,(g,title) in enumerate(groups):
    cards=[]
    if g=="home-updated":
        rows=[{"relativePath":Path(q["path"]).relative_to(ROOT).as_posix(),"label":next(v["homeName"] for v in m["homeSwaps"] if v["homeId"]==q["nodeId"]),"width":390,"height":1392} for q in m["updatedHomePNGs"]]
    else:
        rows=[q for q in out if q["group"]==g]
    for q in rows:
        src=q["relativePath"]; label=q["label"]
        cards.append(f'<figure><button class="preview" type="button" data-src="{src}" data-caption="{html.escape(label)}" aria-label="Enlarge {html.escape(label)}"><img loading="lazy" src="{src}" alt="{html.escape(label)}"></button><figcaption>{html.escape(label)}<small>{q["width"]} × {q["height"]}</small></figcaption><p style="font-size:12px;margin:8px 4px"><a download href="{src}">Download PNG</a></p></figure>')
    sections.append(f'<section id="group{i}" {"hidden" if i else ""}><h2>{html.escape(title)}</h2><div class="grid">{"".join(cards)}</div></section>')
old=(ROOT.parent/"40-light-mode-and-onboarding"/"review-gallery.html").read_text()
head=old.split("<body>")[0].replace("<title>Slipstream — light mode and first run</title>","<title>Slipstream — store media review</title>")
tail="<dialog"+old.split("<dialog",1)[1]
body='<body><main><div class="eyebrow">PROPLAY / SLIPSTREAM · STORE MEDIA REVIEW</div><h1>Your interface. Ready to review.</h1><p>The named Golden-Hour circuit artwork is now in all five editable Home variants, with the existing layout and overlays preserved. The store-media concepts below use your current UI and branding.</p><div class="meta"><span>12 iPhone screenshot exports</span><span>6 Play screenshots</span><span>Feature + 2 icon designs</span><span>0 generated AI images</span></div><div class="links"><a href="exports/Slipstream-Store-Media-Review-Pack.zip">Download review ZIP</a><a href="README.md">Handoff notes</a><a href="research/media-requirements-and-references.md">Requirements + references</a><a href="previews/store-media-handoff.png">Figma handoff board</a></div><aside><p>Design review concepts, not real device captures or published listings. Before submission, verify the UI inserts against the shipped iOS/Android build, current content and feature availability. Choose the device slots shown in App Store Connect.</p></aside><nav aria-label="Preview groups">'+tabs+'</nav>'+''.join(sections)+'<footer>Native Figma sections 34–37. Headlines, marks, frames and backgrounds stay editable; screen inserts are raster components. Home-only audit: 2,097 existing nodes, only five expected image visibility changes. PNG dimensions, colour modes and opacity checked.</footer></main>'
(ROOT/"review-gallery.html").write_text(head+body+tail)
font="/System/Library/Fonts/Supplemental/Arial.ttf"
canvas=Image.new("RGB",(1440,1080),"#eef0f4")
draw=ImageDraw.Draw(canvas)
draw.text((30,22),"SLIPSTREAM / STORE MEDIA",font=ImageFont.truetype(font,30),fill="#15191f")
draw.text((30,66),"Review concepts using the original UI · iPhone + Google Play · 0 AI images",font=ImageFont.truetype(font,19),fill="#586271")
for row,g in enumerate(["apple-medium","google"]):
    draw.text((30,112+row*480),"APP STORE / 1206 × 2622" if row==0 else "GOOGLE PLAY / 1080 × 1920",font=ImageFont.truetype(font,17),fill="#c9000a")
    selected=[q for q in out if q["group"]==g]
    for i,q in enumerate(selected):
        im=Image.open(ROOT/q["relativePath"]).convert("RGB")
        im.thumbnail((210,430))
        x=30+i*235
        y=148+row*480
        canvas.paste(im,(x,y))
canvas.save(ROOT/"previews"/"store-media-overview.png")
print(json.dumps({"finalListingImages":len(public["assets"]),"validationPassed":True,"zip":str(zip_path),"zipBytes":zip_path.stat().st_size,"gallery":str(ROOT/"review-gallery.html"),"overview":str(ROOT/"previews"/"store-media-overview.png")},indent=2))

