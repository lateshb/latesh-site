from PIL import Image,ImageOps
import glob
R='/tmp/claude-tool-results/0fc55690-bf41-53d7-b50e-31daa210517a/mcp-remote-browser-blob-'
S={'assessment':'1797881354310-asuk5m-b98b45de','anp':'1797881354311-d20t8d-56f13a89','kabinet':'1797880910649-6qouzu-e1b1d075','builder':'1797880910649-p0pfxs-938880dc','kohinoor':'1797880933070-t94c5o-998ab6a0','lodha':'1797880933070-qmh44q-fc155389','antivirus':'1797881362666-py2rj9-ea83ab2d','watershapes':'1797881393875-emkn0g-27f5f883','window':'1797881401350-vm9z48-50ddb70c'}
for k,v in S.items():
    i=Image.open(R+v+'.jpg').convert('RGB'); w=int(i.width*1374/1389)
    h={'assessment':640,'antivirus':690,'kabinet':650,'builder':665,'kohinoor':577,'lodha':636,'watershapes':568,'window':720}.get(k,820)
    i=i.crop((0,0,w,h if k in('assessment','antivirus') else 654))
    if k=='assessment': i=i.crop((int(w*.085),0,int(w*.915),int(w*.83*592/1100)))
    m=1100 if k in('assessment','antivirus') else 760
    i=i.resize((m,round(i.height*m/i.width)),Image.LANCZOS); i.save(f'site/img/{k}.webp',quality=82); print(k,i.size)
q=Image.open('qcom.jpg').crop((100,100,1340,656)); q=q.resize((1100,round(556*1100/1240)),Image.LANCZOS); q.save('site/img/shopping.webp',quality=86); print(q.size)
p=ImageOps.exif_transpose(Image.open('photo.jpg')).convert('RGB'); print(p.size)
c=p.crop((130,60,1600,1725)); c=c.resize((900,round(c.height*900/c.width)),Image.LANCZOS); c.save('site/img/latesh.webp',quality=84); print(c.size)
print([p.getpixel((x,1700)) for x in(200,600,1000,1400)])
