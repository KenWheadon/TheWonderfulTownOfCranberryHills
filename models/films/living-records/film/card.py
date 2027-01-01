"""card.py : names, and the title, which hangs in the back room beside the goat."""
SLUG='living-records'; TITLE='Living Records'; EDGE=(14,10,44)
def title(d,FT,a):
    for y,x in((84,'LIVING'),(172,'RECORDS')): d.text((250,y),x,font=FT('Black',94),anchor='mm',fill=(255,226,150,a),stroke_width=8,stroke_fill=(*EDGE,a))
LINES=[(436,'starring  VICE PRINCIPAL VOID','SemiBold',27,.5),(468,'and  THE LIVING RECORDS','SemiBold',20,.9),(504,'Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','Medium',13,.9),(522,'People: MakeHuman (CC0).  Animals: maxliebscher, animaJS (MIT).','Medium',13,.9)]
SUB="Vice Principal Void runs a record shop where you can hear any song you like, once. Please don't come on down."
