"""look18.py : who chapter 18 dresses its own way: Shrimp Husband, without a hat and in chapter 17's apron, Daniel, seven robbers and a third officer.
No two robbers in one picture are the same person, and no two officers (review notes, round 3: no duplicate character models anywhere in the book). 0 to 2 are Root Cause's own; 3 to 6 are new: a woman with a ponytail and wide stripes, a big man with a bobble on his beanie, an old man in a white beanie, a thin man in a flat cap."""
import shrimp as S,lot as LO
def husband(): return LO.apron(S.shrimp(hat=False))
def daniel(): return LO.daniel()
MORE={3:dict(eth='caucasian',old=.2,weight='average',skin='skin_young_caucasian_female.jpg',hair='hair_ponytail01',brow='eyebrows_eyebrow004',extra={'head/head-oval':.5},fem=True,wide=.055,hat='plain'),
      4:dict(eth='african',old=.5,weight='max',skin='skin_middleage_african_male.jpg',hair=None,brow='eyebrows_eyebrow008',extra={'head/head-round':.8,'stomach/stomach-pregnant-incr':1.},wide=.035,hat='bobble'),
      5:dict(eth='caucasian',old=.9,weight='average',skin='skin_old_caucasian_male.jpg',hair='hair_short02',brow='eyebrows_eyebrow003',extra={'head/head-rectangular':.6,'nose/nose-scale-depth-incr':1.},wide=.07,hat='white'),
      6:dict(eth='asian',old=.3,weight='min',skin='skin_middleage_asian_male.jpg',hair='hair_short01',brow='eyebrows_eyebrow006',extra={'head/head-rectangular':.4},wide=.09,hat='cap')}
def burglar(i=0):
    import hunt,noise as NO,park as PK,bpy
    if i<3: return hunt.burglar(i)
    q=MORE[i]; man,beanie,stripes=NO.man,hunt.beanie,NO.stripes
    def who(eth,old,weight,skin,hair,garment,col,eyes,brow,extra,b_,**k): return man(q['eth'],q['old'],q['weight'],q['skin'],q['hair'],garment,col,'eyes_brown.png',q['brow'],q['extra'],b_,fem=q.get('fem',False),**k)
    def wide(t,v,z):
        o=stripes(t,v,z)
        for n in t.nodes:
            if n.type=='MATH' and n.operation=='PINGPONG' and abs(n.inputs[1].default_value-.022)<1e-4: n.inputs[1].default_value=q['wide']
            if n.type=='MATH' and n.operation=='GREATER_THAN' and abs(n.inputs[1].default_value-.011)<1e-4: n.inputs[1].default_value=q['wide']/2
        return o
    def cap():
        o=beanie()
        if q['hat']=='white': o.data.materials.clear(); o.data.materials.append(PK.m('PkPaper'))
        import props as K
        if q['hat']=='bobble': b=PK.ball((0,0,.150),.085,'PkPaper','bobble'); bpy.context.view_layer.update(); o=K.join([o,b],'beanie')
        if q['hat']=='cap': b=PK.cube((0,-.135,.000),(.17,.13,.014),'PkK','peak',bevel=.005); o.data.transform(__import__('mathutils').Matrix.Diagonal((1.14,1.14,.62,1))); bpy.context.view_layer.update(); o=K.join([o,b],'beanie')
        return o
    NO.man,hunt.beanie,NO.stripes=who,cap,wide
    try: return hunt.burglar(i)
    finally: NO.man,hunt.beanie,NO.stripes=man,beanie,stripes
def cop3():
    """the third officer: a thin old man"""
    import noise as NO,uniform as U,folk as FO
    h=NO.man('caucasian',.8,'average','skin_old_caucasian_male.jpg','hair_short04',NO.CS(3),(.018,.030,.085),'eyes_grey.png','eyebrows_eyebrow003',{'head/head-rectangular':.7,'nose/nose-scale-depth-incr':.8},{}); FO.grey_hair(h,(.55,.54,.52),(.8,.79,.77),.6); U.cap(h,(.016,.026,.075)); U.dress(h,NO.CS(3),'POLICE',(.9,.9,.92)); return h
