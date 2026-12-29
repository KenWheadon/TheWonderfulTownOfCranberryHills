"""Every line of the FARTY BOYS promo. | is a pause. The promise is Ken's: "Come down to the Farty Boys, you can become a Farty Boy." """
CAST=dict(n=dict(voice='am_puck+am_fenrir',speed=1.12,pitch=1.,lift=3.,wide=1.3),k=dict(voice='am_eric',speed=1.05,pitch=1.,lift=3.,wide=1.25),j=dict(voice='af_sky+bf_lily',speed=1.05,pitch=0.,lift=1.5,wide=1.25))
Y=lambda w,l,s=1.:(w,'Farty Boys!',dict(lift=l,speed=s))
LINES=dict(
n1=('n','Come down to the Farty Boys!'),
n2=('n','You can become a Farty Boy!'),
n3=Y('n',4.5,.95),k3=Y('k',4.,.95),j3=Y('j',2.5,.95),
n4=Y('n',5.5,.85),k4=Y('k',5.,.85),j4=Y('j',3.5,.85),
n5=Y('n',4.,.80),k5=Y('k',3.,.80),j5=Y('j',2.,.80))
