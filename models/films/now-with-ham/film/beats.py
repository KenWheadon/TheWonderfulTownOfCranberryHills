"""beats.py : the clock of NOW WITH HAM. 11 pictures to a beat, about 131 beats a minute. Beat 0 is the first picture of the film. at(b): seconds from there."""
FPS=24; FB=11; BT=FB/FPS; at=lambda b:b*BT
