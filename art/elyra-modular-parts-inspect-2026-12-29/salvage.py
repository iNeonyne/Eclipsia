import struct, pathlib, zlib, json, binascii
zpath='workspace/user/files/Elyra_Modular_Art_Parts-1_22_2fu6.zip'
out=pathlib.Path('workspace/Eclipsia/art/elyra-modular-parts-inspect-2026-12-29/extracted')
data=open(zpath,'rb').read()
print('total bytes',len(data))
entries=[]
pos=0
idx=0
while True:
    sig=data.find(b'PK\x03\x04',pos)
    if sig<0:
        print('no more local headers at',pos,'remaining',len(data)-pos)
        break
    if sig!=pos:
        print('gap',pos,'to',sig, data[pos:pos+16])
    if sig+30>len(data):
        print('truncated header at',sig); break
    ver,flag,method,mtime,mdate,crc,csize,usize,nlen,elen=struct.unpack('<HHHHHIIIHH',data[sig+4:sig+30])
    name=data[sig+30:sig+30+nlen].decode('utf-8','replace')
    extra=data[sig+30+nlen:sig+30+nlen+elen]
    start=sig+30+nlen+elen
    print(idx,'offset',sig,'name',name,'method',method,'flag',flag,'crc',hex(crc),'csize',csize,'usize',usize,'data_start',start)
    # Determine compressed size: if csize known use it, else scan next PK signatures
    if csize>0 or usize==0:
        end=start+csize
        comp=data[start:end]
        truncated=end>len(data)
        nextpos=end
        # data descriptor may follow
        if flag & 0x08:
            if data[end:end+4]==b'PK\x07\x08':
                print('  data descriptor at',end, struct.unpack('<III',data[end+4:end+16]) if end+16<=len(data) else 'trunc')
                nextpos=end+16
            else:
                print('  flag bit3 but no descriptor sig at end',data[end:end+16])
    else:
        # scan for next local header / central / descriptor
        nxt=data.find(b'PK\x03\x04',start)
        if nxt<0: nxt=len(data)
        comp=data[start:nxt]
        truncated=True
        nextpos=nxt
        print('  sizes zero, scanned comp len',len(comp),'next',nxt)
    entry={'idx':idx,'offset':sig,'name':name,'method':method,'flag':flag,'crc':crc,'csize':csize,'usize':usize,'comp_len':len(comp),'truncated':bool(truncated)}
    entries.append(entry)
    # extract if file
    if not name.endswith('/'):
        p=pathlib.PurePosixPath(name)
        if p.is_absolute() or '..' in p.parts:
            print('  SKIP unsafe')
        else:
            try:
                if method==0:
                    raw=comp
                elif method==8:
                    d=zlib.decompressobj(-15)
                    raw=d.decompress(comp)
                    print('  decompressed',len(raw),'unused',len(d.unused_data),'unconsumed',len(d.unconsumed_tail),'eof',d.eof)
                    entry['decomp_len']=len(raw); entry['zlib_eof']=d.eof
                else:
                    print('  unknown method'); raw=b''
                if raw:
                    entry['crc_ok']=(binascii.crc32(raw)&0xffffffff)==crc if crc else None
                    print('  raw',len(raw),'crc_ok',entry['crc_ok'])
                    dest=out.joinpath(*p.parts)
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    dest.write_bytes(raw)
            except Exception as e:
                print('  extract error',repr(e))
                entry['error']=repr(e)
    idx+=1
    pos=nextpos
    if truncated and csize>0:
        print('truncated entry, stop'); break
print(json.dumps(entries,indent=2))
(out.parent/'salvage_manifest.json').write_text(json.dumps(entries,indent=2))
