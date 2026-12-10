import UnityPy, struct
env = UnityPy.load('/home/claude/work/extracted/data.unity3d')
bf=list(env.files.values())[0]
allobjs={}
for o in env.objects: allobjs[(o.assets_file.name,o.path_id)]=o
def ext_name(fname,fid):
    if fid==0: return fname
    return bf.files[fname].externals[fid-1].path.split('/')[-1]
def mb_info(o):
    raw=o.get_raw_data()
    gofid,gopid,en,_ = struct.unpack_from('<iqBx',raw,0) if False else (None,None,None,None)
    gofid,gopid=struct.unpack_from('<iq',raw,0)
    enabled=raw[12]
    sfid,spid=struct.unpack_from('<iq',raw,16)
    nlen=struct.unpack_from('<i',raw,28)[0]
    off=32+((nlen+3)//4*4 if nlen else 0)
    tgt=allobjs.get((ext_name(o.assets_file.name,sfid),spid))
    cls='?'
    if tgt and tgt.type.name=='MonoScript':
        s=tgt.read(); cls=s.m_ClassName
    return cls,raw,off
if __name__=='__main__':
    for pid in (520,521,522,523,524):
        o=allobjs[('level1',pid)]
        cls,raw,off=mb_info(o)
        print(pid,cls,"len",len(raw),"fields_off",off)
