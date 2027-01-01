"""film.py : the scenes of chapter 24, FAMILY STYLE. There is no film behind it. It is chapter 23's film.py (here as film23b.py) with Melikoi's relatives."""
import film18b as B
from film23b import *
Old24=B.Set
class Set(Old24):
    def make(s,who):
        """also: mom Melikoi's mother from Fresh Pasta, kid Melikoi aged seven, and uncle, aunt1, aunt2, cousin1 to 3, gran from family24.py"""
        import family24 as FY
        if who in FY.MAKE: return FY.MAKE[who]()
        return Old24.make(s,who)
B.Set=Set; build=B.build
