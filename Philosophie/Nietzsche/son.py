"""Monter les prises originales sans étirement et caler l’image sur leurs durées."""
from pathlib import Path
import wave, json, array, random, math
from math import sin, exp, pi

random.seed(125)
rate=44100
fps=30
texts=json.loads(Path("src/texte.json").read_text())
# Silence souhaité AVANT chaque phrase, résidus de fin de prise compris.
pauses=[.54,.66,.53,.83,.32,.34,.40,.56,.36,.58,.64,.60,.44]
assert len(texts)==len(pauses)

def tc(t):
    n=round(t*1000)
    return f'00:00:{n//1000:02},{n%1000:03}'

def read_take(i):
    with wave.open(f'.local/rythme/prise-{i}.wav') as w:
        assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(rate,1,2)
        a=array.array('h',w.readframes(w.getnframes()))
    step=rate//100
    active=[k for k in range(0,len(a),step) if max(map(abs,a[k:k+step]))>320]
    if not active:
        raise ValueError(f'Prise {i} vide')
    return a,active[0],min(len(a),active[-1]+step)

voice=array.array('f')
windows=[]
cursor=0
srt=[]
for i,(pause,text) in enumerate(zip(pauses,texts)):
    samples,first,last=read_take(i)
    # Préserver les consonnes de bord et atténuer les extrémités sur quelques ms.
    start=cursor+round(rate*pause)
    cursor=start+last-first
    lo=max(0,first-round(.065*rate))
    hi=min(len(samples),last+round(.105*rate))
    v=samples[lo:hi]
    gap=start-(first-lo)-len(voice)
    assert gap>=0
    voice.extend(array.array('f',[0])*gap)
    voice.extend(x/32768*min(1,j/88,(len(v)-1-j)/440) for j,x in enumerate(v))
    a,b=start/rate,cursor/rate
    windows.append((a,b))
    print(f'{i:02}: {a:.2f}–{b:.2f}  pause {pause:.2f}s')
    subtitle=text.replace('vacille, sur','vacille,\nsur').replace('question, il','question,\nil')
    srt.append(f'{i+1}\n{tc(a)} --> {tc(b+.10)}\n{subtitle}\n')
Path("out/Nietzsche.srt").write_text('\n'.join(srt))

duration=math.ceil(cursor/rate+.73)
voice.extend(array.array('f',[0])*(duration*rate-len(voice)))
music=array.array('f',[0])*len(voice)
# Les temps de la première maquette servent de repères pour les animations.
starts=[a for a,b in windows]
orig=[.60,2.65,4.80,8.15,10.05,11.85,16.75,19.65,22.30,26.65,30.55,34.25,36.65,41.8]
# Chercher la respiration de la question en une seule prise.
a,b=windows[10]
split=min(range(round(rate*(a+.48*(b-a))),round(rate*(a+.76*(b-a))),441),
          key=lambda j: sum(x*x for x in voice[j-2205:j+2205]))/rate
new=starts[:11]+[split+.09]+starts[11:]
anchors=[[0,0]]+list(map(list,zip(new,orig)))+[[duration,45]]
Path("src/rythme.json").write_text(json.dumps(dict(anchors=anchors,frames=duration*fps,fps=fps),indent=2)+'\n')
print('Durée',duration,'s, seconde partie de la question',new[11])
def cue(t):
    for (x,a),(y,b) in zip(anchors,anchors[1:]):
        if a<=t<=b:
            return x+(t-a)/(b-a)*(y-x)
    raise ValueError(t)

def note(t,f,d,v,attack=.006,fall=4,drop=0):
    start=round(cue(t)*rate)
    for j in range(min(int(d*rate),len(music)-start)):
        x=j/rate
        phase=2*pi*(f*x+drop*.05*(1-exp(-x/.05)))
        music[start+j]+=v*min(1,x/attack)*exp(-fall*x/d)*min(1,(d-x)*16)*(sin(phase)+.14*sin(phase*2)+.06*sin(phase*3))
def sweep(t,d,v):
    t=cue(t)
    z=0
    for j in range(round(d*rate)):
        z=z*.91+random.uniform(-.09,.09)
        music[round(rate*t)+j]+=z*v*sin(pi*j/(d*rate))**3
def hit(t):
    note(t,56,.54,.16,.002,6,147)
    sweep(t,.07,.30)
def bell(t,f):
    note(t,f,.62,.068)
    note(t+.094,1.5*f,.8,.041)

for i,t in enumerate([.45,4.75,8,12,16,19.51,22.3,26.55,30.42,33.95,36.55,41.6]):
    f=[73.42,55,73.42,65.41,49,58.27,55,46.25,73.42,55,65.41,73.42][i]
    note(t,f,5,.071,.24,2)
    for harmonic in [2,3,4,6]:
        note(t,f*harmonic,4.5,.013,.52,1.9)
        note(t,f*harmonic+.54,4.5,.009,.73,1.9)
for t in [.52,8,26.48,41.65]:
    for f,v in [(146.83,.047),(293.66,.03),(437,.012),(725,.008),(851,.009)]:note(t,f,4.8,v,.012,4)
for t in [4.72,19.5,29.98,41.59]: hit(t)
for t in [7.52,19.09,25.96,36,41.12]:sweep(t,.65,.16)
for t in [30.5,31.54,32.42,33.15,33.78,34.30,34.77,35.16]:
    note(t,124,.09,.08,.002,5,230)
    sweep(t,.05,.19)
for i in range(len(music)):
    music[i]*=min(1,(duration-i/rate)*1.4)*.86
def write(name,s):
    with wave.open(name,'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(array.array('h',(round(max(-1,min(1,x))*32767) for x in s)).tobytes())

write('public/voix.wav',voice)
write('public/bande.wav',music)
print(max(abs(a+b) for a,b in zip(music,voice)))
