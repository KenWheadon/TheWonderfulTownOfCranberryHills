"""beats.py : the clock of PLEASE HOLD. 12 pictures to a beat, 120 beats a minute, with a shuffle: the second half of a beat comes at two thirds. Beat 0 is the first beat of the hold music. at(b): seconds from there."""
FPS=24; FB=12; BT=FB/FPS; at=lambda b:b*BT; T3=2/3
PL,HO=('please','plˈiz'),('hold','hˈoʊld')
def n(b,d,w,m): return (b,d,w[0],w[1],m)
ALLOF=[(0,.62,'all','ˈɔl',58),(T3,.32,'of','ʌv',58),(1,.9,'our','ˈaʊɚ',60),(2,.62,'off','ˈɔf',62),(2+T3,.32,'i','ə',62),(3,.62,'cers','sɚz',60),(3+T3,.32,'are','ɑɹ',58),(4,.62,'bus','bˈɪz',62),(4+T3,.32,'y','i',60),(5,.9,'right','ɹˈaɪt',58),(6,1.6,'now','nˈaʊ',55)]
STAY=[(7+T3,.32,'please','plˈiz',55),(8,.9,'stay','stˈeɪ',58),(9,.62,'on','ˈɑn',60),(9+T3,.32,'the','ðə',60),(10,1.5,'line','lˈaɪn',63),(11+T3,.32,'we','wil',60),(12,.62,'get','ɡˈɛt',60),(12+T3,.32,'to','tə',60),(13,.62,'you','jˈu',60),(13+T3,.32,'some','sˈʌm',58),(14,1.7,'how','hˈaʊ',57)]
def hold(b,a=(62,58)): return [n(b,.9,PL,a[0]),n(b+1,.95,HO,a[1])]
SOME=[(24,.62,'some','sˈʌm',63),(24+T3,.32,'bod','bˌɑ',63),(25,.9,'ys','dˌiz',62),(26,.9,'com','kˈʌm',60),(27,.62,'ing','ɪŋ',58),(27+T3,.32,'so','sˌoʊ',58)]
SOPL=[n(28,.9,PL,60),n(29,.9,PL,60),n(30,1.7,HO,60)]
sh=lambda L,o,t=0:[(q[0]+o,*q[1:4],q[4]+t) for q in L]
CH=[46,43,51,53]            # the roots, four beats each: B flat, G minor, E flat, F
OO=lambda b,L,m:(b,L,'oo','ˈu',m)
STOP,TOP=64,68              # where the high note is missing, and where it comes
