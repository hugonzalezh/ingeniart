import sys,glob; from PIL import Image
o,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=[]
for a in sys.argv[4:]: fs+=sorted(glob.glob(a))
ims=[Image.open(x).convert('RGB') for x in fs]; ims=[i.resize((w,round(w*i.height/i.width)),Image.LANCZOS) for i in ims]
rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]; H=sum(max(i.height for i in r)+8 for r in rows)
s=Image.new('RGB',(cols*(w+8),H),'#888'); y=0
for r_ in rows:
    for k,i in enumerate(r_): s.paste(i,(k*(w+8),y))
    y+=max(i.height for i in r_)+8
s.save(o)
