import math,random,wave,struct
from pathlib import Path
random.seed(12)
rate=44100
p=Path('public');p.mkdir(exist_ok=True)
with wave.open(str(p/'coke-audio.wav'),'wb') as w:
 w.setparams((1,2,rate,0,'NONE','not compressed'))
 b=bytearray()
 for n in range(rate*15):
  t=n/rate; beat=t%0.5; k=.35*math.exp(-beat*24)*math.sin(2*math.pi*(48*beat+2*(1-math.exp(-beat*40))))
  bass=.12*math.sin(2*math.pi*65.406*t)*math.exp(-beat*5)
  hat=.05*(random.random()*2-1)*math.exp(-(t%0.25)*50)
  fx=0
  for cut in (0,3,5.5,10):
   d=t-cut
   if 0<=d<.45: fx+=.15*math.exp(-d*12)*(random.random()*2-1)+.18*math.exp(-d*10)*math.sin(2*math.pi*(90*d-40*d*d))
  v=(k+bass+hat+fx)*min(1,(15-t)*3)
  b.extend(struct.pack('<h',int(max(-.95,min(.95,v))*32767)))
 w.writeframes(b)
