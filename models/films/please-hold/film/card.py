"""card.py : names, and the title on the wall of the police station."""
SLUG='please-hold'; TITLE='Please Hold'; EDGE=(12,22,56)
def title(d,FT,a): d.text((478,196),'PLEASE HOLD',font=FT('Black',58),anchor='mm',fill=(255,214,64,a),stroke_width=7,stroke_fill=(*EDGE,a))
LINES=[(312,'starring  MADAME HEM,  the CRANBERRY HILLS POLICE  and  THE SNAIL','SemiBold',19,.4),(500,'Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','Medium',13,.6),(519,'People: MakeHuman (CC0).  Animals: maxliebscher, animaJS (MIT).','Medium',13,.6)]
SUB='Madame Hem calls the police about a snail. They put her on hold. They are the hold music.'
