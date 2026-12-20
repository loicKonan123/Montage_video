"""Recaler les 42 prises de Charles sur le chapitre I et rétablir le lecteur du plan."""
from pathlib import Path
from array import array
from math import sqrt
import base64, json, os, re, subprocess as sp, sys, wave
from prises_enfant import folder, phrases

rate=44100
lib=Path('.local/ffmpeg').resolve()
def ff(*args):
    sp.run([lib/'ffmpeg','-hide_banner','-loglevel','error','-y',*args],
           env=dict(os.environ,DYLD_LIBRARY_PATH=str(lib)),check=True)

def read(p):
    with wave.open(str(p)) as f:
        assert (f.getnchannels(),f.getframerate(),f.getsampwidth())==(1,rate,2)
        return array('h',f.readframes(f.getnframes()))

def save(p,y):
    with wave.open(str(p),'wb') as f:
        f.setparams((1,2,rate,0,'NONE','NONE'))
        f.writeframes(y.tobytes())

def trim(y):
    level=max(75,max(map(abs,y))*.009)
    voiced=[k for k in range(0,len(y),441) if max(map(abs,y[k:k+441]))>level]
    if not voiced:raise ValueError("Prise vide")
    return y[max(0,voiced[0]-1323):voiced[-1]+3087]

def stamp(t):
    n=round(t*1000)
    return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'

def build(source):
    timings=json.loads(Path('src/enfant.json').read_text())
    times=timings['start']+[timings['frames']/timings['fps']]
    score=read('public/musique-enfant.wav')
    voice=array('h',[0])*len(score)
    texts=['\n'.join(block.splitlines()[2:]) for block in Path('out/Enfant.srt').read_text().strip().split('\n\n')]
    assert [s.replace('\n',' ') for s in texts]==phrases
    windows=[]
    for i,(a,b) in enumerate(zip(times,times[1:])):
        y=trim(read(folder/f'{i}.wav'))
        room=b-a-.19
        tempo=max(.91,len(y)/rate/room)
        if tempo>1.24:raise ValueError(f'Reprendre la phrase {i} trop longue ({tempo:.2f})')
        if tempo>1 or (len(y)/rate<room-.75 and len(y)/rate>1):
            save(folder/'in.wav',y)
            ff('-i',folder/'in.wav','-af',f'atempo={tempo:.6f}',folder/'tempo.wav')
            y=read(folder/'tempo.wav')
        pos=round((a-.025)*rate)
        gain=min(3150/sqrt(sum(x*x for x in y)/len(y)),26200/max(map(abs,y)))
        assert pos+len(y)<int(b*rate)
        voice[pos:pos+len(y)]=array('h',(round(gain*x*min(1,j/170,(len(y)-1-j)/350)) for j,x in enumerate(y)))
        windows.append((a,min(b-.05,a+len(y)/rate+.15)))
        print(i,round(len(y)/rate,2),round(tempo,2),flush=True)
    save('public/voix-enfant.wav',voice)
    mix=array('h',(round(.92*v+.78*m) for v,m in zip(voice,score)))
    save(folder/'mix.wav',mix)
    ff('-i',source,'-i',folder/'mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','out/Enfant-charles.mp4')
    Path('out/Enfant-charles.mp4').replace('out/Enfant.mp4')
    cue=folder/'chapitre.ffconcat'
    cue.write_text("file '"+str(Path('out/Nietzsche.mp4').resolve())+"'\nduration 38\nfile '"+str(Path('out/Enfant.mp4').resolve())+"'\n")
    ff('-f','concat','-safe','0','-i',cue,'-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','out/Nietzsche-01.mp4')
    def srt(shift,first):
        return '\n'.join(f'{i+first}\n{stamp(a+shift)} --> {stamp(b+shift)}\n{texts[i]}\n' for i,(a,b) in enumerate(windows))
    Path('out/Enfant.srt').write_text(srt(0,1))
    full=Path('out/Nietzsche.srt').read_text().strip()+'\n\n'+srt(38,14)
    Path('out/Nietzsche-01.srt').write_text(full)
    vtt='WEBVTT\n\n'+re.sub(r'(\d{2}:\d{2}:\d{2}),(\d{3})',r'\1.\2',full)
    plan=Path('../Plan.html')
    new=re.sub('data:text/vtt;base64,[A-Za-z0-9+/=]+','data:text/vtt;base64,'+base64.b64encode(vtt.encode()).decode(),plan.read_text())
    (folder/'piste.txt').write_text(base64.b64encode(vtt.encode()).decode())
    if new!=plan.read_text():plan.write_text(new)
if __name__=='__main__':
    build(Path(sys.argv[1]) if len(sys.argv)>1 else Path('out/Enfant.mp4'))
