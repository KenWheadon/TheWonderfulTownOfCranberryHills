"""card.py : names, and the title, which hangs in the shadow dimension."""
SLUG='time-out'; TITLE='Time Out'; EDGE=(16,8,40)
def title(d,FT,a): d.text((480,92),'TIME OUT',font=FT('Black',112),anchor='mm',fill=(255,240,214,a),stroke_width=9,stroke_fill=(*EDGE,a))
LINES=[(424,'starring  VICE PRINCIPAL VOID','SemiBold',28,.35),(458,'and  THE LAST SLICE','SemiBold',20,.8),(500,'Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','Medium',13,.6),(519,'People: MakeHuman (CC0).  Animals: maxliebscher, animaJS (MIT).','Medium',13,.6)]
SUB="Vice Principal Void tells everybody what they are doing wrong. It has nothing to do with the last slice of pie."
