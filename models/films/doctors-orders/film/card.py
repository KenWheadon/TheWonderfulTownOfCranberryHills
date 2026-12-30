"""card.py : the title and the names, on the last page of the flip chart."""
SLUG='doctors-orders'; TITLE="Doctor's Orders"; EDGE=(250,248,240)
def title(d,FT,a):
    k=(22,26,40,a); r=(200,16,28,a); d.rounded_rectangle((458,36,502,140),6,fill=r); d.rounded_rectangle((428,66,532,110),6,fill=r); d.text((480,200),"DOCTOR'S",font=FT('Black',96),fill=k,anchor='mm'); d.text((480,296),'ORDERS',font=FT('Black',112),fill=k,anchor='mm')
LINES=[(378,'starring  THE CHEETO CLOWN','SemiBold',27,.35),(414,'with the doctor and the goat','SemiBold',21,.9),(470,'Motion data from mocap.cs.cmu.edu. The database was created','Medium',14,.6),(488,'with funding from NSF EIA-0196217. People: MakeHuman (CC0).','Medium',14,.6),(506,'Animals: maxliebscher, animaJS (MIT).','Medium',14,.6)]
SUB="Cheeto Clown gets his Cheetos back when he follows doctor's orders. There are four of them, and he follows every one to the letter."
