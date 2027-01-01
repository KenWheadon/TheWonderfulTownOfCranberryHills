"""film.py : the scenes of chapter 20, BANK RUN. There is no film behind it. It is chapter 19's film.py (here as film19b.py) with the people this chapter adds."""
import film18b as B
from film19b import *
Old20=B.Set
class Set(Old20):
    def make(s,who):
        """also: brenda the teller, taco the man in the taco shoes, nana"""
        if who=='brenda': import troupe; return troupe.teller()
        if who=='taco': import troupe; return troupe.guy()
        if who=='nana': import nana; return nana.nana()
        return Old20.make(s,who)
B.Set=Set; build=B.build
