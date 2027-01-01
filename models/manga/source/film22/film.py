"""film.py : the scenes of chapter 22, FLIPPED. There is no film behind it. It is chapter 21's film.py (here as film21b.py) with the people this chapter adds."""
import film18b as B
from film21b import *
Old22=B.Set
def paperhat(h,up,tag=0):
    """a cook's paper hat, tied to his head"""
    import bpy,grill22 as GR,props as K
    from mathutils import Vector as V,Matrix
    L=GR.papercap(Matrix.Translation(h.crown+V((0,.012,up)))@Matrix.Rotation(-.14,4,'X'))
    if tag: import mel as ME; t=ME.tag(); t.matrix_world=Matrix.Translation(h.crown+V((-.128,-.075,.055)))@Matrix.Rotation(-.5,4,'Z')@Matrix.Scale(1.5,4); L.append(t)
    bpy.context.view_layer.update(); h.weld('fedora' if tag else 'paperhat',K.join(L,'cookhat'),'Head'); return h
def samecoat(h):
    """two shrimps in one picture wear the same cloth: the second copy of it came out with black sleeves"""
    import bpy; n='outfit_toigo_male_double-breasted_suit'; h.parts[n].data.materials[0]=bpy.data.materials[n]; return h
class Set(Old22):
    def make(s,who):
        """also: cook Shrimp Detective in an apron, with a paper hat on top of his hat; blue the other cook, who still has his price tag"""
        if who=='cook': import shrimp as S,lot as LO; return samecoat(paperhat(LO.apron(S.shrimp()),.112))
        if who=='blue':
            import shrimp as S; S.BLUE[0]=True
            try: h=S.shrimp(hat=False)
            finally: S.BLUE[0]=False
            return samecoat(paperhat(h,.0,1))
        if who=='shrimp': return samecoat(Old22.make(s,who))
        return Old22.make(s,who)
B.Set=Set; build=B.build
