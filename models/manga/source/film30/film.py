"""film.py : the scenes of chapter 30, OLD NEWS. There is no film behind it. It is chapter 29's film.py (here as film29b.py) with the masked shrimp."""
import film18b as B
from film29b import *
Old30=B.Set
class Set(Old30):
    def make(s,who):
        """also: robin, the masked shrimp of the old newspapers, in grey: nobody knows what colour he was"""
        if who=='robin': import news30 as NW; return NW.robin()
        return Old30.make(s,who)
B.Set=Set; build=B.build
SHOTS=[dict(id='X')]
