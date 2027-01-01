"""film.py : the scenes of chapter 21, ODD JOBS. There is no film behind it. It is chapter 20's film.py (here as film20b.py) with the people this chapter adds."""
import film18b as B
from film20b import *
Old21=B.Set
class Set(Old21):
    def make(s,who):
        """also: clerk Shrimp Detective in a red apron, todd from Extreme Big Market, mini Nana Suplex"""
        if who=='clerk': import shrimp as S,lot as LO; return LO.apron(S.shrimp())
        if who=='todd': import nana; return nana.todd()
        return Old21.make(s,who)
B.Set=Set; build=B.build
