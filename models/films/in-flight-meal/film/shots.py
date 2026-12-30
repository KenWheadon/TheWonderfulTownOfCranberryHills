"""IN-FLIGHT MEAL: the shot list. s seconds, board: the moments of the storyboard stills, vo: (line, second it starts).
Who speaks is the first letter of a line: n Granny, s Sushi Man, a the flight attendant, b the businessman, c the captain, t the trucker.
What happens in a shot is in scenes.py. a: pictures left out at the start of the scene, so times in vo and board are the times of the scene, not of the shot."""
SHOTS=[
 dict(id='S01A',s=2.7,board=[.5,1.8],name='Flying to work',size='Tracking, from the side',what='Morning, high over Cranberry Hills. Sushi Man flies through the air by flapping his regular human arms. Clouds go past.'),
 dict(id='S02',s=2.85,board=[1.5],name='Never late',size='Tracking',vo=[('s2',.15)],what='High over Cranberry Hills. "Nine o\'clock. Never late." The title.'),
 dict(id='S04',s=3.45,board=[.5,1.5,2.4],name='Excuse me',size='Over his shoulder',what='An airliner comes up, straight ahead. He goes left. It goes left. He goes right. It goes right.'),
 dict(id='S06',s=1.65,a=3,board=[1.0],name='After you',size='Medium close-up',vo=[('s3',.35)],what='He is a polite man. "After you."'),
 dict(id='S07',s=2.1,a=9,board=[.6,1.55,2.2],name='Both',size='Wide, side on',what='A pause. Then both of them go. BOOM.'),
 dict(id='S08',s=3.05,a=2,board=[.5,2.2],name='Traffic',size='Close-up',vo=[('s4',1.75)],what='The smoke clears. He is covered in soot, with his hair smoking, and still flapping. "Traffic."'),
 dict(id='S09',s=4.45,a=8,board=[1.0,3.6],name='We have begun our descent',size='Wide, from above',vo=[('c2',.65)],what='The sky is full of passengers. The captain still has his microphone. "Ladies and gentlemen. We have begun our descent."'),
 dict(id='S10',s=3.15,a=4,board=[1.2,2.7],name='Chicken, or fish?',size='Medium wide',vo=[('a2',.40),('b1',2.10)],what='In the middle of all this, service goes on. "Chicken, or fish?" "Chicken." It is the first time we hear the question.'),
 dict(id='S11',s=3.6,a=2,board=[1.0,2.4],name='Unfortunately',size='Medium close-up',vo=[('s5',.95)],what='Sushi Man drops into the picture with a fan of sushi in each hand. "Unfortunately, we just have fish."'),
 dict(id='S12',s=0.95,a=4,board=[.7],name='Service',size='Low, slow motion',what='He throws the lot.'),
 dict(id='S13',s=2.5,a=2,board=[.5,1.0,2.2],name='The captain has the fish',size='Medium',what='One goes in. Gulp. Poof. The captain is a duck in a captain\'s cap.'),
 dict(id='S14',s=2.45,a=3,board=[.4,1.3,2.4],name='Poof, poof, poof',size='Medium wide',what='The gym guy, the foodie and Nana: a yellow duck, a gull and a black duck.'),
 dict(id='S15',s=3.35,a=7,board=[1.6],name='Cruising altitude',size='Tracking',vo=[('c3',.45)],what='The passengers form up. "We have now reached our cruising altitude."'),
 dict(id='S16',s=2.5,a=6,board=[.3,1.0,2.4],name='Three more',size='Medium wide',what='The last three get theirs too. Poof. A hen, an ostrich, a penguin. They keep falling.'),
 dict(id='S17',s=3.15,a=5,board=[1.0,2.8],name='One chicken',size='Medium close-up',vo=[('a3',.35),('b3',2.15)],what='The ostrich looks at the hen. "One chicken." The hen looks at itself. "Thank you."'),
 dict(id='S18',s=2.55,board=[1.6],name='You are birds',size='Medium',vo=[('s6',.10)],what='Sushi Man comes alongside. "You are birds. Fly."'),
 dict(id='S19',s=2.65,board=[.6,2.0],name='I just run',size='Medium wide',vo=[('b4',.15),('a4',1.40)],what='"I\'m a chicken." "I just run." She does. It does not help. The penguin snores.'),
 dict(id='S20',s=1.55,a=12,board=[1.2],name='How do you do it?',size='Close-up',vo=[('b5',.70)],what='The hen flaps as hard as it can, and watches how he does it. "How do you do it?"'),
 dict(id='S21',s=1.5,a=14,board=[1.2],name='Do what?',size='Medium close-up',vo=[('s7',.75)],what='Flapping. "Do what?"'),
 dict(id='S22',s=1.35,board=[.6,1.2],name='They grab on',size='Medium wide',what='The three of them grab on to him, one after the other. There go both his arms.'),
 dict(id='S22B',s=2.3,board=[.5,1.0,1.7],name='No hands',size='Close-up',what='His face. He looks at one arm, which is full of ostrich. He looks at the other arm, which is full of penguin. He looks at us. He drops out of the picture.'),
 dict(id='S23',s=1.5,a=7,board=[1.0],name='Down',size='From above',what='The city gets bigger.'),
 dict(id='S24',s=2.35,a=5,board=[1.5],name='Family size',size='Medium',vo=[('s9',.90)],what='They hold on to him. He takes out a roll the size of a car tyre. "Family size."'),
 dict(id='S25',s=2.65,board=[.35,.8,1.5,2.2],name='All of it',size='Close-up',what='He does not hand it out. He eats it himself, in one go, and chews. A thought. POOF.'),
 dict(id='S26',s=2.9,a=7,board=[.9,2.2],name='Sushi Man, a whale',size='Wide',what='Out of the smoke comes a giant whale with a headband, a topknot, a beard and an apron, flapping its fins the way he flapped his arms. The three land on its back.'),
 dict(id='S28',s=2.5,a=7,board=[1.6],name='The ride',size='Wide',what='He flies down between the towers with the three on his back. The flock keeps up.'),
 dict(id='S28B',s=2.1,board=[1.0],name='Hold on',size='Medium close-up',what='On his back. The hen flaps along. The penguin snores.'),
 dict(id='S30',s=2.1,a=5,board=[.6,1.8],name='Out to sea',size='Wide',what='Over the beach, and down.'),
 dict(id='S31',s=2.2,a=2,board=[.4,1.3],name='Splash',size='Very wide',what='Splash.'),
 dict(id='S32',s=3.45,a=7,board=[2.0],name='We have landed',size='Wide',vo=[('c4',.45)],what='Calm water. Everybody sits on Sushi Man. "We have landed. Please remain seated."'),
 dict(id='S33',s=3.75,board=[.8,1.75,2.7],name='You can fly?',size='Medium',vo=[('b9',.30),('a9',1.45),('b10',2.35),('a10',2.35),('t10',2.35)],what='It dawns on them. "Oh my goodness." "Sushi Man!" All three: "You can fly?" Even the one who is asleep.'),
 dict(id='S34',s=3.6,board=[.4,2.0,2.8],name='Blub',size='Close-up',vo=[('s14',1.60)],what='His face. A long look. He blinks. "Blub."'),
]
START={}; _t=0
for _s in SHOTS: START[_s['id']]=_t; _t+=round(_s['s']*24)/24
TOTAL=_t
