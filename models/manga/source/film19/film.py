"""film.py : the scenes of chapter 19, SOME ASSEMBLY REQUIRED. There is no film behind it. It is chapter 18's film.py (here as film18b.py) with the people this chapter adds: the robbers as shop staff, and the man in the bed."""
import film18b as B
from film18b import *
Old=B.Set
class Set(Old):
    def make(s,who):
        """also: staff0 to staff6 the seven robbers in the store's apron with a badge, sleeper the man in the bed"""
        if who[:5]=='staff': import crew; return crew.staff(int(who[5:]))
        if who=='sleeper': import noise; return noise.bread()
        if who in('loudlook',): import noise; return noise.loudlook()
        return Old.make(s,who)
B.Set=Set; build=B.build
