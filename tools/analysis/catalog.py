import sys, struct, collections, json
sys.path.insert(0,'/home/claude/work')
from scripts2 import *
FN='sharedassets1.assets'
def deref(p):
    return allobjs.get((ext_name(FN,p.file_id),p.path_id)) if p.path_id else None
rows=[]
for name,gp in (('Street',813),('Train',326),('Town',343),('Tower',434)):
    root=allobjs[(FN,gp)].read()
    def walk(trpid,path):
        t=allobjs[(FN,trpid)].read(); g=t.m_GameObject.deref().read()
        comps={}
        for c in g.m_Components:
            ob=allobjs[(FN,c.path_id)]
            comps.setdefault(ob.type.name,[]).append(ob)
        row=dict(map=name,go=t.m_GameObject.path_id,name=g.m_Name,path=path,layer=g.m_Layer,tag=g.m_Tag,
                 pos=(round(t.m_LocalPosition.x,2),round(t.m_LocalPosition.y,2)),sc=(round(t.m_LocalScale.x,2),round(t.m_LocalScale.y,2)),
                 comps=list(comps))
        if 'SpriteRenderer' in comps:
            sr=comps['SpriteRenderer'][0].read()
            sp=deref(sr.m_Sprite)
            if sp: 
                s=sp.read(); row['sprite']=s.m_Name; row['sprpx']=(round(s.m_Rect.width),round(s.m_Rect.height)); row['ppu']=s.m_PixelsToUnits
            row['sort']=(sr.m_SortingLayerID,sr.m_SortingOrder); row['flip']=(sr.m_FlipX,sr.m_FlipY); row['draw']=sr.m_DrawMode; row['size']=(round(sr.m_Size.x,2),round(sr.m_Size.y,2))
        if 'BoxCollider2D' in comps:
            bc=comps['BoxCollider2D'][0].read()
            row['box']=(round(bc.m_Size.x,2),round(bc.m_Size.y,2),round(bc.m_Offset.x,2),round(bc.m_Offset.y,2),bool(bc.m_IsTrigger),bool(bc.m_UsedByEffector))
        rows.append(row)
        for ch in t.m_Children: walk(ch.path_id,path+'/'+g.m_Name)
    walk(root.m_Components[0].path_id,'')
json.dump(rows,open('/home/claude/work/catalog.json','w'))
print(len(rows),"rows")
tags=collections.Counter((r['tag'],r['layer']) for r in rows); print("tag/layer combos:",tags.most_common(12))
