"""card.py : names and the title."""
SLUG='cant-stop-the-magic'; TITLE="Can't Stop the Magic"; EDGE=(40,12,60)
def title(d,FT,a): d.text((480,120),"CAN'T STOP",font=FT('Black',92),anchor='mm',fill=(255,240,214,a),stroke_width=9,stroke_fill=(*EDGE,a)); d.text((480,214),'THE MAGIC',font=FT('Black',92),anchor='mm',fill=(255,196,40,a),stroke_width=9,stroke_fill=(*EDGE,a))
LINES=[(446,'starring  TACO SHOES GUY','SemiBold',26,.35),(476,'and  A RAT','SemiBold',20,.8),(506,'Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','Medium',12,1.0),(522,'People: MakeHuman (CC0).','Medium',12,1.0)]
SUB="A man does skateboard tricks on two tacos. Everybody warns him about the rats."
