"""film.py : the scenes of chapter 23, A FORM OF SHRIMP. There is no film behind it. It is chapter 22's film.py (here as film22b.py) with one more person."""
import film18b as B
from film22b import *
Old23=B.Set
class Set(Old23):
    def make(s,who):
        """also: mel Melikoi, in his hat with the price tag"""
        if who=='mel': import mel; return samecoat(mel.melikoi())
        return Old23.make(s,who)
B.Set=Set; build=B.build
