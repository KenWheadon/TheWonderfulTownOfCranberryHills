"""beats.py : the clock of THE SHRIMP DANCE. 11 pictures to a beat, about 131 beats a minute, so every cut can sit on the beat.
Beat 0 is the first beat of the song (shot 4). at(b): seconds from there."""
FPS=24; FB=11; BT=FB/FPS; at=lambda b:b*BT
# who answers: c Cheeto Clown, d Doreen, p Pig Man, m Manhole Man, w Eye Witness. The mime (q) moves his mouth and nothing comes out. The Cyclops (y) says pastrami.
ALL='cdpmw'
SHOUT=[(32,'hands','c'),(34,'hands','c'),(40,'down','d'),(42,'down','cd'),(48,'legs','p'),(50,'legs','cdp'),(56,'back','cdp'),(60,'back','m'),(62,'back','cdpm'),
       (98,'hands',ALL),(102,'down',ALL),(104,'legs',ALL),(106,'legs',ALL),(108,'back',ALL),(126,'move',ALL),(131,'song',ALL),(136,'sorry','dpw'),(140,'loiter','d')]
# the chorus, in beats from its first one: beat, length, syllable, sounds, note
def line(b,q=0): return [(b,.75,'shrimp','ʃɹˈɪmp',72),(b+1,.75,'shrimp','ʃɹˈɪmp',72),(b+2,.5,'do','dˈuː',69+q),(b+2.5,.5,'the','ðə',69+q),(b+3,.75,'shrimp','ʃɹˈɪmp',70+q*2),(b+4,1.7,'dance','dˈæns',69+q)]
CHO=line(0)+[(8,.5,'no','nˈoʊ',67),(8.5,.5,'where','wˌɛɹ',67),(9,.5,'to','tə',69),(9.5,1.4,'go','ɡˈoʊ',70),(12,.5,'no','nˈoʊ',67),(12.5,.5,'where','wˌɛɹ',67),(13,.5,'to','tə',65),(13.5,1.6,'be','bˈiː',64)]+line(16,1)+[(24,1.,'stand','stˈænd',70),(25,.5,'a','ə',69),(25.5,1.,'round','ɹˈaʊnd',67),(26.5,.5,'with','wɪð',64),(27,2.6,'me','mˈiː',65)]
CHORUS=[(64,99),(112,14)]          # first beat, how much of it is sung
