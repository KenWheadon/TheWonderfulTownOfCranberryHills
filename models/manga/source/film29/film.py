"""film.py : the scenes of chapter 29, COOKING THE BOOKS. There is no film behind it. It is chapter 28's film.py (here as film28b.py) with the four frogs of Shell Game and the cook."""
import film18b as B
from film28b import *
Old28=B.Set
class Set(Old28):
    def make(s,who):
        """also: boss, deal, big and small, the Yakuza frogs, with chapter 14's visor and blind eye; bookcook the man in the basement"""
        import frogs as FR
        if who in FR.KIND:
            import frogid as FI,bmesh; h=FI.mark(FR.frog(who),who); z=min(v.co.z for v in h.parts['froghead'].data.vertices)+.012; o=h.parts['body']; b=bmesh.new(); b.from_mesh(o.data)      # under the frog's chin is still somebody else's mouth
            bmesh.ops.delete(b,geom=[f for f in b.faces if abs(f.calc_center_median().x)<.16 and f.calc_center_median().z>z],context='FACES'); b.to_mesh(o.data); b.free()
            for o in list(h.parts.values()):      # each suit gets its own name, so that ../film/ink.py can give it its own tone
                for i,q in enumerate(o.data.materials):
                    if q and q.name.startswith('outfit_toigo_male') and 'Suit' not in q.name: c=q.copy(); c.name='outfit_toigo_male_Suit'+dict(boss='Boss',deal='Lime',big='Rock')[who]; o.data.materials[i]=c
            return h
        if who=='bookcook': import grill22 as GR,lot as LO; h=Old28.make(s,'elbows'); return h
        return Old28.make(s,who)
B.Set=Set; build=B.build
SHOTS=[dict(id='X')]
