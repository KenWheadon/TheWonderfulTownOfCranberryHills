"""beats.py : the clock of SAY IT OUT LOUD. 14 pictures to a beat, about 103 beats a minute. Beat 0 is the first beat of the karaoke track. at(b): seconds from there."""
FPS=24; FB=14; BT=FB/FPS; at=lambda b:b*BT
SAY,IT,OUT,LOUD=('say','sˈeɪ'),('it','ɪt'),('out','ˈaʊt'),('loud','lˈaʊd')
SYL=[(0,1.35,SAY),(1.5,.45,IT),(2,1.35,SAY),(3.5,.45,IT),(4,.5,SAY),(4.5,.45,IT),(5,.95,OUT),(6,1.8,LOUD),(8,1.35,SAY),(9.5,.45,IT),(10,1.35,SAY),(11.5,.45,IT),(12,.5,SAY),(12.5,.45,IT),(13,.95,OUT),(14,1.8,LOUD)]
LEAD=(60,57,60,57,55,57,58,60,62,60,62,57,58,58,57,53); LOW=(57,53,57,53,52,53,55,55,57,57,57,53,53,53,53,48); HIGH=(65,60,65,60,60,60,62,64,65,65,65,62,62,62,60,57)
def chorus(b,line,up=0,first=0,last=16): return [(b+q,d,s,p,m+up) for (q,d,(s,p)),m in list(zip(SYL,line))[first:last]]
FIN=112; HOLDB=126          # the last chorus, and its last word
def final(line,top): L=chorus(FIN,line,2,0,14); return L+[(125,.95,'out','ˈaʊt',line[14]+4),(126,6.4,'loud','lˈaʊd',top)]
VERSE=lambda b:[(b,.9,'i','ˈaɪ',57),(b+1,.9,'have','hˈæv',57),(b+2,.9,'so','sˈoʊ',58),(b+3,.45,'much','mˈʌʧ',60),(b+3.5,.45,'to','tə',58),(b+4,3.,'say','sˈeɪ',57)]
LOUDER=[(20,.9,'so','sˈoʊ',60),(21,.45,'much','mˈʌʧ',62),(21.5,.45,'to','tə',62),(22,1.8,'say','sˈeɪ',64)]
HEART=[(24,.9,'there','ðˈɛɹ',53),(25,.45,'are','ɑɹ',53),(25.5,.9,'words','wˈɜɹdz',55),(26.5,.45,'in','ɪn',55),(27,.45,'my','mˈaɪ',57),(27.5,.9,'heart','hˈɑɹt',57),(28.5,.45,'here','hˈɪɹ',58),(29,.45,'comes','kˈʌmz',58),(29.5,.4,'the','ðə',57),(30,.9,'good','ɡˈʊd',60),(31,.9,'part','pˈɑɹt',60)]
