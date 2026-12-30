"""card.py : names, and the title on the wall of the police station."""
from PIL import ImageFont
SLUG='i-dont-know'; TITLE="I Don't Know"; EDGE=(12,22,56); FT_=lambda w,z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%w,z)
def title(d,FT,a): d.text((480,92),"I DON'T KNOW",font=FT('Black',68),anchor='mm',fill=(255,214,64,a),stroke_width=7,stroke_fill=(*EDGE,a))
LINES=[(444,'starring  JUGGERNAUT,  SHRIMP DETECTIVE  and  the CRANBERRY HILLS POLICE','SemiBold',19,.4),(500,'Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','Medium',13,.6),(519,'People: MakeHuman (CC0).  Animals: maxliebscher, animaJS (MIT).','Medium',13,.6)]
SUB="Juggernaut is a chinchilla. Nothing gets through her fur, and nothing keeps her in jail. Nobody knows how she does it. Ask her."
def all_(d,t):
    title(d,FT_,255)
    for y,x,w,z,t0 in LINES: d.text((480,y),x,font=FT_(w,z),anchor='mm',fill=(255,240,214),stroke_width=4 if z>14 else 3,stroke_fill=EDGE)
