import struct, pathlib
p=pathlib.Path('workspace/Eclipsia/art/elyra-modular-parts-inspect-2026-12-29/extracted/Elyra_Modular_Art/Reference/elyra_modular_parts_atlas.png')
data=p.read_bytes()
print('partial png bytes',len(data),data[:8])
pos=8
while pos+8<=len(data):
    ln=struct.unpack('>I',data[pos:pos+4])[0]
    typ=data[pos+4:pos+8].decode('latin1')
    print(pos,typ,ln,'available',min(ln,len(data)-pos-12))
    if typ=='IHDR' and ln>=13:
        w,h,bd,ct,comp,filt,inter=struct.unpack('>IIBBBBB',data[pos+8:pos+21])
        print(' IHDR',w,h,'bitdepth',bd,'colortype',ct,'interlace',inter)
    if typ in ('tEXt','iTXt','zTXt'):
        print(' text chunk preview',data[pos+8:pos+8+min(ln,500)])
    if pos+12+ln>len(data):
        print(' truncated chunk, stop'); break
    pos+=12+ln
    if typ=='IEND': break

# Try PIL truncated load
from PIL import Image, ImageFile, ImageDraw
ImageFile.LOAD_TRUNCATED_IMAGES=True
try:
    im=Image.open(p)
    print('PIL',im.format,im.size,im.mode,im.info)
    im.load()
    print('loaded',im.size,im.mode)
    # alpha stats if present
    if 'A' in im.getbands():
        a=im.getchannel('A')
        print('alpha extrema',a.getextrema(),'bbox',a.getbbox())
        hist=a.histogram()
        print('alpha0',hist[0],'alpha255',hist[255],'mid',sum(hist[1:255]),'total',im.size[0]*im.size[1])
    print('bbox',im.getbbox())
    out=pathlib.Path('workspace/Eclipsia/art/elyra-modular-parts-inspect-2026-12-29/contact')
    out.mkdir(parents=True,exist_ok=True)
    # Save recovered partial as-is (checker bg)
    bg=Image.new('RGB',im.size,(40,40,48))
    # checker
    d=ImageDraw.Draw(bg)
    s=32
    for y in range(0,im.size[1],s):
        for x in range(0,im.size[0],s):
            if ((x//s)+(y//s))%2==0:
                d.rectangle([x,y,x+s-1,y+s-1],fill=(70,70,82))
    if im.mode in ('RGBA','LA','P'):
        bg.paste(im,mask=im.convert('RGBA').getchannel('A'))
    else:
        bg.paste(im)
    bg.save(out/'partial_atlas_checker.png')
    # downscaled preview max 1400 wide
    prev=bg.copy(); prev.thumbnail((1400,1400),Image.NEAREST)
    prev.save(out/'partial_atlas_preview.png')
    print('saved previews',prev.size)
    # Row alpha coverage: find last row with non-zero alpha / non-black?
    if 'A' in im.getbands():
        a=im.getchannel('A')
        # sample rows
        import collections
        rows=[]
        px=a.load()
        last=-1
        for y in range(im.size[1]):
            cnt=sum(1 for x in range(0,im.size[0],4) if px[x,y]>0)
            if cnt>0: last=y
            if y%128==0: rows.append((y,cnt))
        print('alpha rows sample',rows,'last alpha row',last)
except Exception as e:
    print('PIL error',repr(e))
