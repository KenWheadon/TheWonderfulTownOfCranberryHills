"""refs.py : corrects references inside the book, found when every page reference was checked (Dec 29).
Works on the pages as fitsafe.py left them (pulled into the safe area). Safe to run again.
  - contents (page 3) calls the sound guide by the title printed on it: HOW TO READ THE NOISES (pages 260-261)
  - residents (page 253): Melikoi is also the star of Fresh Pasta (pages 223-251)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from design import *
def line(page, wipe, xy, text, fnt, anchor):
    im = Image.open(OUT + page + '.png').convert('RGB'); d = ImageDraw.Draw(im)
    d.rectangle(wipe, fill=WH); d.text(xy, text, font=fnt, fill=K, anchor=anchor); im.save(OUT + page + '.png', dpi=(300, 300))
line('contents', (230, 2664, 1906, 2708), (1068, 2667), 'FRESH PASTA: PAGE 223. RESIDENTS AND MORE: PAGE 252. HOW TO READ THE NOISES: PAGE 260', CB(36), 'ma')
line('res2', (580, 1786, 1300, 1830), (590, 1788), 'SEEN IN: Served Cold, Fresh Pasta', CI(34), 'la')
