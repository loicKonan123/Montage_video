"""Monter les prises, les sous-titres et la partition du chapitre I."""
from array import array
from pathlib import Path
from math import pi, sin, exp, ceil
import json, wave, random, re

work = Path('.local/enfant')
rate = 44100
fps = 30
texts = json.loads((work/'texte.json').read_text())
assert ' '.join(texts) == ' '.join(Path('chapitre.txt').read_text().split())
before = [.44,.32,.35,.48,.31,.49,.56,.47,.46,.46, .78,.59,.56,.51,.64,.47,.40,.45,
          .61,.43,.38,.52,.41,.53,.5,.65,.38,.38,.47,.25,.56,.46,.37,.41,.39,.57,.41,
          .55,.37,.38,.46,.63]
assert len(before) == len(texts)
start, end = [], []
voice = array('h')
cursor = 0
for i, (gap, line) in enumerate(zip(before, texts)):
    with wave.open(str(work/f'{i}.wav')) as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (rate,1,2)
        take = array('h',w.readframes(w.getnframes()))
    edges = [k for k in range(0,len(take),441) if max(map(abs,take[k:k+441])) > 280]
    first,last = edges[0],min(len(take),edges[-1]+441)
    lo,hi = max(first-3308,0),min(last+5292,len(take))
    cursor += round(rate*gap)
    pad = cursor - (first-lo) - len(voice)
    assert pad>=0
    voice.extend(array('h',[0])*pad)
    voice.extend(round(take[k]*min(1,(k-lo)/110,(hi-k-1)/440)) for k in range(lo,hi))
    start.append(cursor/rate)
    cursor += last-first
    end.append(cursor/rate)
    print(f'{i:02} {start[-1]:6.2f}–{end[-1]:6.2f}  {line}',flush=True)
seconds = ceil(end[-1]+.95)
voice.extend(array('h',[0])*(seconds*rate-len(voice)))
Path('src/enfant.json').write_text(json.dumps(dict(start=start,frames=seconds*fps,fps=fps),indent=2)+'\n')
print('Chapitre',seconds,'s',flush=True)
def save(name, data):
    with wave.open('public/'+name+'.wav','wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(data.tobytes())
def stamp(s):
    ms = round(s*1000)
    return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
def split(line):
    # Garder ensemble les groupes de sens à la lecture.
    for fin in ["nommé le père", "que c’est là", "quinze ans plus tard,", "entre les deux,",
                "quand on reviendra", "donne", "gagner sa vie", "cette annonce"]:
        if len(line)>44 and fin+' ' in line:
            return line.replace(fin+' ',fin+'\n',1)
    if len(line) <= 44:
        return line
    gaps = [m.start() for m in re.finditer(r' (?=\w)',line)]
    at = min(gaps, key=lambda i:abs(i-len(line)/2)-(5 if line[i-1]==',' else 0))
    return line[:at]+'\n'+line[at+1:]
def srt(offset=0,number=0):
    return '\n'.join(f'{i+number+1}\n{stamp(a+offset)} --> {stamp(b+.12+offset)}\n{split(t)}\n'
                     for i,(a,b,t) in enumerate(zip(start,end,texts)))
intro = Path('out/Nietzsche.srt').read_text().strip()
offset = json.loads(Path('src/rythme.json').read_text())
Path('out/Enfant.srt').write_text(srt())
Path('out/Nietzsche-01.srt').write_text(intro+'\n\n'+srt(offset['frames']/offset['fps'],intro.count('-->')))
# Intégrer la piste au lecteur local, y compris hors connexion.
from base64 import b64encode
plan = Path('../Plan.html')
html = plan.read_text()
vtt = 'WEBVTT\n\n' + re.sub(r'(\d{2}:\d{2}:\d{2}),(\d{3})',r'\1.\2', Path('out/Nietzsche-01.srt').read_text())
encoded = b64encode(vtt.encode()).decode()
html = re.sub(r'(<track id="sous-titres-y01" [^>]*src="data:text/vtt;base64,)[^"]*', lambda m: m[1]+encoded,html)
if html != plan.read_text():
    plan.write_text(html)
music = array('f',[0])*len(voice)
def tone(time,f,length,level,attack=.07,decay=3):
    pos = round(time*rate)
    # Table de forme d'onde, notes indépendantes des silences de la narration.
    table = array('f',(sin(2*pi*k/4096)+.13*sin(4*pi*k/4096)+.05*sin(6*pi*k/4096) for k in range(4096)))
    step = f*4096/rate
    for k in range(min(round(length*rate),len(music)-pos)):
        x = k/rate
        music[pos+k] += level*min(1,x/attack,(length-x)*4)*exp(-decay*x/length)*table[int(k*step)%4096]
def chord(a,b,hz):
    t = a
    for j in range(ceil((b-a)/5.5)):
        f = hz[j%len(hz)]
        d = min(7.6,b-t)
        for ratio,vol in [(1,.032),(2,.016),(3,.011),(4.006,.006)]:
            tone(t,ratio*f,d,vol,.48,1.8)
        t += 5.5
def bell(t):
    for f,v in [(146.83,.038),(293.66,.026),(437,.012),(725,.008),(851,.006)]:
        tone(t,f,5.4,v,.015,4)
chord(.1,start[10]-.35,[73.42,98,87.31,73.42,65.41])
bell(.28)
tone(start[12],73.42,5,.037,.4)
chord(start[13],start[18],[55,73.42,65.41])
chord(start[23],start[30],[55,73.42,87.31,65.41])
rng = random.Random(1844)
for i in [18,19,20,25,28,38]:
    at = round((start[i]-.22)*rate)
    z = 0
    for j in range(15000):
        z = z*.82 + rng.uniform(-.014,.014)
        music[at+j] += z*sin(pi*j/15000)**2
for i in [21,22]:
    tone(start[i]-.12,293.66 if i==21 else 220,.82,.03,.007,6)
# Motif original en ré mineur
for i,f in enumerate([146.83,220,293.66,329.63,349.23,0,293.66,220,130.81,196,261.63,293.66,220,0,174.61,196,146.83,0,220,293.66]):
    t=start[30]-.25+i*.86
    if f and t<start[35]:
        tone(t,f,2.8,.044,.009,4.4)
        tone(t+.006,f*2.002,1.6,.013,.006,5)
chord(start[35],seconds-.3,[73.42,87.31,65.41,55,73.42])
bell(start[37])
bell(start[41])
peak=max(abs(v/32768+m) for v,m in zip(voice,music))
gain=min(1,.92/peak)
print('Crête avant réglage',peak,'gain',gain)
save('voix-enfant',array('h',(round(v*gain) for v in voice)))
save('musique-enfant',array('h',(round(m*gain*32767) for m in music)))
