from pathlib import Path
from PIL import Image
import json
root=Path(__file__).resolve().parent
base=root.parent
out=root/"assets"/"web"
out.mkdir(parents=True,exist_ok=True)
sources={
"home":base/"42-home-image-and-store-media/assets/ui-inserts/144-15322.png",
"home-light":base/"43-chakra-stats-and-light-header/previews/137-9690.png",
"races":base/"42-home-image-and-store-media/assets/ui-inserts/144-15453.png",
"races-light":base/"41-light-polish-fonts-and-landing/previews/137-9968.png",
"drivers":base/"42-home-image-and-store-media/assets/ui-inserts/144-15510.png",
"drivers-light":base/"41-light-polish-fonts-and-landing/previews/137-9907.png",
"news":base/"42-home-image-and-store-media/assets/ui-inserts/144-15571.png",
"news-light":base/"41-light-polish-fonts-and-landing/previews/137-9820.png",
"hero":root/"assets/hero-graphite-racer.png",
"trails":base/"41-light-polish-fonts-and-landing/assets/crimson-light-trails.png",
"silver":base/"41-light-polish-fonts-and-landing/assets/silver-checkered-waves.png"}
records=[]
for name,src in sources.items():
    im=Image.open(src).convert("RGB")
    im.thumbnail((1600,1600) if name in ["hero","trails","silver"] else (900,2800))
    dest=out/(name+".webp")
    if name in ["hero","trails","silver"]:im.save(dest,"WEBP",quality=89,method=6)
    else:im.save(dest,"WEBP",lossless=True,method=6)
    records.append({"name":name,"source":str(src),"file":str(dest.relative_to(root)),"width":im.width,"height":im.height,"bytes":dest.stat().st_size})
(root/"asset-manifest.json").write_text(json.dumps(records,indent=2)+"\n")
print(json.dumps({"optimizedAssets":len(records),"bytes":sum(x["bytes"] for x in records)}))

