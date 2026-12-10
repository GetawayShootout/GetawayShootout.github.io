import sys, struct
sys.path.insert(0,'/home/claude/work')
from scripts2 import *
FN='sharedassets1.assets'
def nm(ob):
    try:
        t=ob.type.name
        if t=='GameObject': return 'GO:'+ob.read().m_Name
        if t in('Transform','RectTransform'): return 'TR:'+ob.read().m_GameObject.deref().read().m_Name
        if t=='MonoBehaviour': return 'MB:'+mb_info(ob)[0]+'@'+ob.read_typetree.__self__.assets_file.name if False else 'MB:'+mb_info(ob)[0]
        return t
    except Exception as e: return ob.type.name
def scan(fn,pid,maxbytes=400):
    o=allobjs[(fn,pid)]; cls,raw,off=mb_info(o)
    print(f"== {cls} pid={pid} len={len(raw)}")
    i=off; line=[]
    while i+4<=len(raw) and i<off+maxbytes:
        v=struct.unpack_from('<i',raw,i)[0]
        if i+12<=len(raw) and 0<=v<=4:
            pid2=struct.unpack_from('<q',raw,i+4)[0]
            t=allobjs.get((ext_name(fn,v),pid2)) if pid2!=0 else None
            if t is not None:
                print(f"  {i:3}: PPtr({v},{pid2}) {nm(t)}"); i+=12; continue
            if v==0 and pid2==0:
                print(f"  {i:3}: PPtr(null)"); i+=12; continue
        f=struct.unpack_from('<f',raw,i)[0]
        fs=f"{f:.4g}" if 1e-6<abs(f)<1e7 else ''
        print(f"  {i:3}: {v:<11} {fs}"); i+=4
if __name__=='__main__':
    for fn,pid in [(FN,304),(FN,794),(FN,245),(FN,620)]:
        scan(fn,pid)
