import struct, sys
b=open('/home/claude/work/extracted/Il2CppData/Metadata/global-metadata.dat','rb').read()
san,ver=struct.unpack_from('<Ii',b,0)
hdr=struct.unpack_from('<64i',b,8)
def sec(i): return hdr[2*i],hdr[2*i+1]
def S(idx):
    o=sec(2)[0]+idx; e=b.index(b'\0',o); return b[o:e].decode('utf8','replace')
td_off,td_sz=sec(19); f_off,f_sz=sec(11)
print("magic %x version %d  typedefs bytes %d fields bytes %d"%(san,ver,td_sz,f_sz),file=sys.stderr)
# detect stride: names of first typedef should be plausible
def try_stride(st):
    n=td_sz//st
    ok=0
    for i in range(min(n,40)):
        ni=struct.unpack_from('<i',b,td_off+i*st)[0]
        if 0<=ni<sec(2)[1]:
            s=S(ni)
            if s and all(32<=ord(c)<127 for c in s[:20]): ok+=1
    return ok,n
for st in (92,88,96,100,104,84): print("stride",st,try_stride(st),file=sys.stderr)
ST=92
types={}
for i in range(td_sz//ST):
    base=td_off+i*ST
    ni=struct.unpack_from('<i',b,base)[0]
    fs=struct.unpack_from('<i',b,base+36)[0]
    fc=struct.unpack_from('<H',b,base+72)[0]
    par=struct.unpack_from('<i',b,base+20)[0]
    types.setdefault(S(ni),[]).append((i,fs,fc,par))
def fields(name):
    out=[]
    for (i,fs,fc,par) in types.get(name,[]):
        fl=[S(struct.unpack_from('<i',b,f_off+(fs+k)*12)[0]) for k in range(fc)]
        out.append((i,fl))
    return out
if __name__=='__main__':
    for n in sys.argv[1:]:
        for i,fl in fields(n): print(f"{n} (typedef {i}): {fl}")
