from pathlib import Path
import math, struct, wave
rate=22050
p=Path(__file__).resolve().parents[1]/'public'/'soundtrack.wav'
p.parent.mkdir(exist_ok=True)
with wave.open(str(p),'wb') as w:
    w.setparams((2,2,rate,0,'NONE','not compressed'))
    b=bytearray()
    for n in range(rate*15):
        t=n/rate
        beat=(t*128/60)%1
        kick=.32*math.exp(-beat*24)*math.sin(math.tau*(46+95*math.exp(-beat*23))*t)
        bass=.14*math.sin(math.tau*55*t)
        hat=.08*math.sin(t*13889.7)*math.sin(t*10541.3)*math.exp(-((t*256/60)%1)*35)
        hit=sum(.2*math.exp(-(t-a)*12)*math.sin(math.tau*75*(t-a)) for a in (0,3,6,9,12) if t>=a)
        v=int(32767*max(-.95,min(.95,(kick+bass+hat+hit)*min(1,t*3,(15-t)*2))))
        b.extend(struct.pack('<hh',v,v))
    w.writeframes(b)
