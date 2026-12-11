import struct, os, sys
src, out = sys.argv[1], sys.argv[2]
b = open(src,'rb').read()
assert b[:16]==b'UnityWebData1.0\x00'
hdr = struct.unpack_from('<I', b, 16)[0]
p = 20; entries=[]
while p < hdr:
    off,size,nl = struct.unpack_from('<III', b, p); p+=12
    name = b[p:p+nl].decode(); p+=nl
    entries.append((off,size,name))
os.makedirs(out, exist_ok=True)
for off,size,name in entries:
    print(f"{size:>10}  off={off:<10} {name}")
    d=os.path.join(out,name); os.makedirs(os.path.dirname(d),exist_ok=True)
    open(d,'wb').write(b[off:off+size])
print(len(entries),"entries")
