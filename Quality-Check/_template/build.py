import base64, io, sys
from PIL import Image, ImageOps
U="/mnt/user-data/uploads/"
ROT={"264861e9-image.jpg":-90,"46b0f18b-image.jpg":-90,"d8ae81db-image.jpg":-90}
def enc(p, w=900, fmt="JPEG"):
    im=ImageOps.exif_transpose(Image.open(U+p)).convert("RGB")
    if p in ROT: im=im.rotate(ROT[p],expand=True)
    im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,fmt,quality=82)
    return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
logo_im=Image.open(U+"0f98973f-image.png").convert("RGB"); logo_im.thumbnail((700,700))
b=io.BytesIO(); logo_im.save(b,"JPEG",quality=90); logo="data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
dmg=[("c14884a6-image.jpg","Pilling on the back panel"),("264861e9-image.jpg","Sleeve patch slightly detached"),("06eed728-image.jpg","Pilling on the front area")]
gen=[("f3e8fcd6-image.jpg","Front"),("789c430d-image.jpg","Back · aged number set"),("46b0f18b-image.jpg","Embroidered crest"),("d8ae81db-image.jpg","Kappa GAYA neck label")]
def crop(p,w=600):
    im=ImageOps.exif_transpose(Image.open(U+p)).convert("RGB")
    if p in ROT: im=im.rotate(ROT[p],expand=True)
    im=ImageOps.fit(im,(w,int(w*4/3)),Image.LANCZOS); bb=io.BytesIO(); im.save(bb,"JPEG",quality=85)
    return "data:image/jpeg;base64,"+base64.b64encode(bb.getvalue()).decode()
def fig(lst,cls):
    return "".join(f'<figure class="{cls}"><img src="{crop(p)}"><figcaption>{c}</figcaption></figure>' for p,c in lst)
html=open("template.html").read().replace("{{LOGO}}",logo).replace("{{DMG}}",fig(dmg,"ph dmg")).replace("{{GEN}}",fig(gen,"ph")).replace("{{THUMB}}",enc("f3e8fcd6-image.jpg",300))
open("LW_QualityCheck_Italy_1999-00_GK.html","w").write(html)
