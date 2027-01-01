"""film.py : the scenes of chapter 27, MOTHER SAUCE. There is no film behind it. It is chapter 26's film.py (here as film26b.py) with his mom, and himself as a boy."""
import film18b as B
from film26b import *
Old27=B.Set
class Set(Old27):
    def make(s,who):
        """also: ma, his mom, and boy, Shrimp Detective aged seven, from mother27.py"""
        import mother27 as M7
        return M7.MAKE[who]() if who in M7.MAKE else Old27.make(s,who)
B.Set=Set; build=B.build
SHOTS=[dict(id='X')]
