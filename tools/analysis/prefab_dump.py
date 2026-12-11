import sys, struct, collections
sys.path.insert(0,'/home/claude/work')
from scripts2 import *
FN='sharedassets1.assets'
def get(pid): return allobjs[(FN,pid)]
def comps_of(go):
    out=[]
    for c in go.m_Components:
        ob=allobjs.get((ext_name(FN,c.file_id),c.path_id)) if c.file_id==0 else None
        if ob is None: out.append(('?',None)); continue
        t=ob.type.name
        if t=='MonoBehaviour': out.append((mb_info(ob)[0],ob))
        else: out.append((t,ob))
    return out
def dump(root_go_pid, fh, stats):
    go=get(root_go_pid).read()
    tr=[c.deref() if hasattr(c,'deref') else None for c in go.m_Components][0]
    def walk(trob,depth):
        t=trob.read(); g=t.m_GameObject.deref().read()
        cs=comps_of(g)
        names=[n for n,_ in cs if n not in('Transform',)]
        for n in names: stats[n]+=1
        fh.write("  "*depth+f"{g.m_Name} pid={t.m_GameObject.path_id} [{','.join(names)}] pos=({t.m_LocalPosition.x:.2f},{t.m_LocalPosition.y:.2f}) sc=({t.m_LocalScale.x:.2f},{t.m_LocalScale.y:.2f})\n")
        for ch in t.m_Children: walk(ch.deref(),depth+1)
    walk(tr,0)
if __name__=='__main__':
    for name,pid in (('Street',813),('Train',326),('Town',343),('Tower',434)):
        stats=collections.Counter()
        with open(f'/home/claude/work/prefab_{name}.txt','w') as fh: dump(pid,fh,stats)
        print(name,dict(stats.most_common(14)))
