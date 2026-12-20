"""Essais locaux sur le prologue. Ne modifie ni les prises Jacques ni le montage."""
import argparse, json, os, re, subprocess as sp, wave
from pathlib import Path
from array import array
from math import sqrt

BASE=Path(__file__).resolve().parent
CACHE=BASE/'.local/voix-fr'
OUT=BASE/'out/Voix'
MODELS={'tom':'tom-medium','gilles':'gilles-low'}
POCKET=['charles','jean','javert','george','marius','giovanni','estelle']
FAVORITES=('javert','charles')
RATE=44100

def render(timbre, line, dest):
    """Conserver le texte affiché et adapter uniquement la prononciation."""
    spoken=line.replace('Friedrich Nietzsche','Fridriche Nitche').replace('Nietzsche','Nitche').replace('Il crie «','Il crie, «')
    if timbre in MODELS:
        cmd=[CACHE/'piper-env/bin/python','-m','piper','-m',
             CACHE/f'piper-modeles/fr_FR-{MODELS[timbre]}.onnx',
             '--length-scale','1.04','--volume','.81','-f',dest]
        sp.run(cmd,input=spoken+'\n',text=True,check=True)
    else:
        cmd=[CACHE/'pocket','generate','--language','french','--voice',timbre,
             '--temperature','0.3','--text',spoken,'--output-path',dest,'--quiet']
        env=dict(os.environ,HF_HOME=str(CACHE/'hf'),HF_HUB_OFFLINE='1')
        sp.run(cmd,check=True,env=env)

def read(path):
    with wave.open(str(path)) as f:
        assert f.getnchannels()==1 and f.getsampwidth()==2 and f.getframerate()==RATE
        return array('h', f.readframes(f.getnframes()))

def take(timbre,i,line):
    folder=CACHE/timbre
    folder.mkdir(exist_ok=True)
    raw=folder/f'{i:02}.wav'
    key=folder/f'{i:02}.txt'
    fmt=folder/f'{i:02}-44.wav'
    if not (raw.exists() and key.exists() and key.read_text()==line and fmt.exists()):
        render(timbre,line,raw)
        sp.run(['afconvert','-f','WAVE','-d','LEI16@44100',raw,fmt],check=True)
        key.write_text(line)
    y=read(fmt)
    threshold=max(70,max(map(abs,y))*.009)
    active=[j for j in range(0,len(y),441) if max(map(abs,y[j:j+441]))>threshold]
    if not active:raise ValueError(f'Prise muette {timbre} {i}')
    # Resserrer uniquement les silences internes longs, sans accélérer la voix.
    for a,b in reversed(list(zip(active,active[1:]))):
        if b-a > int(.55*RATE):
            del y[a+5292:b-5292]
    active=[j for j in range(0,len(y),441) if max(map(abs,y[j:j+441]))>threshold]
    start=max(0,active[0]-1764)
    end=min(len(y),active[-1]+3969)
    y=y[start:end]
    rms=sqrt(sum(x*x for x in y)/len(y))
    gain=min(3150/rms,26400/max(map(abs,y)))
    return array('h',(round(x*gain*min(1,j/170,(len(y)-j-1)/400)) for j,x in enumerate(y)))

def wav(path,samples):
    with wave.open(str(path),'wb') as f:
        f.setparams((1,2,RATE,0,'NONE','NONE'))
        f.writeframes(samples.tobytes())

def produce(name):
    lines=json.loads((BASE/'src/texte.json').read_text())
    cuts=json.loads((BASE/'src/rythme.json').read_text())['anchors']
    times=[a for a,b in cuts if b not in (0,34.25)]
    assert len(times)==len(lines)+1
    tracks=[take(name,i,line) for i,line in enumerate(lines)]
    print(name, 'durées', [round(len(s)/RATE,2) for s in tracks],flush=True)
    music=read(BASE/'public/bande.wav')
    voice=array('h',[0])*len(music)
    # Anticiper si une phrase dépasse son repère. Garder les silences du prologue.
    starts=[]
    next_start=len(voice)-int(.15*RATE)
    for t,s in reversed(list(zip(times,tracks))):
        pos=min(int((t-.04)*RATE),next_start-len(s))
        starts.append(pos)
        next_start=pos-int(.13*RATE)
    starts.reverse()
    print(name, 'départs', [round(j/RATE,2) for j in starts],flush=True)
    if min(starts)<0 or max(t-j/RATE for j,t in zip(starts,times))>.68:
        raise ValueError('Prise trop longue pour les plans. Revoir les durées.')
    for start,s in zip(starts,tracks):
        voice[start:start+len(s)]=s
    wav(OUT/f'{name}.wav',voice)
    remixer(name)

def remixer(name):
    """Reconstituer le MP4 sans réinstaller les moteurs de synthèse."""
    voice=read(OUT/f'{name}.wav')
    music=read(BASE/'public/bande.wav')
    if len(voice)!=len(music):
        raise ValueError(f'La durée de {name} ne correspond plus au prologue.')
    CACHE.mkdir(parents=True,exist_ok=True)
    mix=array('h',(round(.92*v+.78*m) for v,m in zip(voice,music)))
    wav(CACHE/f'{name}-mix.wav',mix)
    lib=(BASE/'node_modules/@remotion/compositor-darwin-arm64').resolve()
    sp.run([lib/'ffmpeg','-v','error','-y','-i',BASE/'out/Nietzsche.mp4',
            '-i',CACHE/f'{name}-mix.wav','-map','0:v:0','-map','1:a:0',
            '-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',
            OUT/f'{name}.mp4'],env=dict(os.environ,DYLD_LIBRARY_PATH=str(lib)),check=True)
    print(name,'OK',flush=True)

def options(argv=None):
    parser=argparse.ArgumentParser(description="Comparer les voix du prologue de Nietzsche.")
    parser.add_argument('--remixer',action='store_true',
                        help='Utiliser les WAV existants sans synthèse vocale.')
    parser.add_argument('voix',choices=POCKET+list(MODELS),nargs='*',
                        help="Sans argument, produire Javert et Charles.")
    args=parser.parse_args(argv)
    args.voix=args.voix or FAVORITES
    return args

def voix_demandees(argv=None):
    return options(argv).voix

if __name__=='__main__':
    selection=options()
    OUT.mkdir(parents=True,exist_ok=True)
    for voice in selection.voix:
        if selection.remixer:
            remixer(voice)
        else:
            produce(voice)
