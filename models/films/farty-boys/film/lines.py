"""Every spoken line of FARTY BOYS. | is a pause. Drafts for Ken to change. The song is in song.py; its words are Ken's."""
S={'voice': 'am_michael', 'speed': 0.9, 'pitch': -1.0, 'tone': [[60, -9.5], [100, -3.1], [150, -1.8], [200, -0.4], [300, 0.4], [450, -3.0], [700, 0.0], [1000, 3.8], [1500, 6.8], [2200, 8.1], [3200, -1.6], [4500, 6.9], [6000, 0.6], [8000, 9.0], [10000, 0.0], [11900, 0.0]]}      # as in models/voices-kokoro.json, a little faster
CAST=dict(s=S,k=dict(voice='am_eric',speed=1.12,pitch=1.,lift=3.,wide=1.25),n=dict(voice='am_puck+am_fenrir',speed=.95,pitch=1.,lift=1.5,wide=1.2))
LINES=dict(
n0=('n','Wooooo! | Louder!',dict(pause=.25,lift=4.5,speed=.85,wide=1.3)),
k1=('k',"Sir, there's been a noise complaint!"),
n1=('n',"But I wrote a song! | It's called, Farty Boys.",dict(pause=.3)),
k2=('k','One verse.',dict(lift=0,speed=.92,wide=1.)),
s1=('s',"There's been | a noise complaint.",dict(pause=.12)),
k3=('k',"We know. | We're handling it.",dict(pause=.25,lift=0,speed=1.,wide=1.)),
s2=('s',"I'd like to withdraw | the complaint.",dict(pause=.3)),
)
