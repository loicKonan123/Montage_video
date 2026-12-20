"""Mixage de la voix témoin, du thème original et des bruitages à 44,1 kHz."""
from pathlib import Path
import os, wave, json, array, subprocess as sp, random, math
from math import sin,exp,pi,cos
random.seed(125)
rate=44100
ff=next(Path("node_modules/@remotion").glob("compositor-*/ffmpeg")).resolve()
os.environ["DYLD_LIBRARY_PATH"]=str(ff.parent)
windows=[(.55,2.4),(2.65,5.15),(5.55,7.45),(7.7,8.8),(9.02,10.05),(10.28,11.32),(11.55,13),(14,15.17),(15.65,16.5),(16.88,19.18),(19.47,21.62),(21.94,24.27),(24.85,27.12),(27.45,31.1),(31.22,34.45)]
def tc(t):
    n=round(t*1000)
    return f'00:00:{n//1000:02},{n%1000:03}'
texts=json.load(open("src/texte.json"))
voice=array.array('f',[0])*(36*rate)
music=array.array('f',[0])*len(voice)
srt=''
for i,(a,b) in enumerate(windows):
    src=f'.local/v{i}.wav'
    with wave.open(src) as w: speed=w.getnframes()/w.getframerate()/(b-a)
    sp.run([ff,'-loglevel','error','-y','-i',src,'-af',f'atempo={speed:.6f}','.local/t.wav'],check=True)
    with wave.open('.local/t.wav') as w: v=array.array('h',w.readframes(w.getnframes()))
    assert .94<(len(v)/rate)/(b-a)<1.07
    gain=.77/max(map(abs,v))
    for j,x in enumerate(v):voice[round(a*rate)+j]=x*gain
    srt+=f'{i+1}\n{tc(a)} --> {tc(b)}\n{texts[i]}\n\n'
Path("out/Paie-Intro.srt").write_text(srt)
def note(t,f,d,v,attack=.006,fall=4,drop=0):
    start=round(t*rate)
    for j in range(min(int(d*rate),len(music)-start)):
        x=j/rate
        phase=2*pi*(f*x+drop*.05*(1-exp(-x/.05)))
        music[start+j]+=v*min(1,x/attack)*exp(-fall*x/d)*min(1,(d-x)*16)*(sin(phase)+.14*sin(phase*2)+.06*sin(phase*3))
def sweep(t,d,v):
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
# Rhodes, basse et ponctuations rythmiques.
for k,t in enumerate([.35,2.75,5.15,7.55,9.95,14,16.4,18.8,21.2,23.6,26,28.4,30.8,33.2]):
    chord=[[73.42,220,277.18,329.63,415.30],[92.5,233.08,293.66,369.99,440],[61.74,185,277.18,293.66,369.99],[55,220,246.94,329.63,415.30]][k%4]
    note(t,chord[0],2.5,.065,.025,2.4)
    for j,f in enumerate(chord[1:]):
        note(t+j*.042,f,2.65,.018,.025,3)
        if k%2==0:note(t+1.2+j*.30,f*2,.6,.011)
    if 1<k<13:
        for m in [0,1.2]:
            note(t+m,61,.3,.048,.003,6,65)
            sweep(t+m+.59,.08,.08)
for t in [.04,.20]:note(t,105,.14,.09,.02,1)
bell(.23,784)
bell(5.34,659.25)
for t,f in [(8.23,420),(9.26,360),(10.5,302)]:
    note(t,125,.16,.10,.001,6,235)
    note(t,f,.145,.036)
    sweep(t,.046,.29)
for t in [14,24.58,32.75]:hit(t)
for t in [2.32,5.02,11.25,15.24,24.23,27.10,32.36]:sweep(t,.42,.13)
for t,f in [(16.94,392),(19.58,493.88),(22.12,587.33),(24.65,784),(32.8,587.33)]:bell(t,f)
for k in range(11):
    note(28.02+.254*k,450,.066,.021,.001,7,400)
def write(name,s):
    with wave.open(name,'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(array.array('h',(round(max(-1,min(1,x))*32767) for x in s)).tobytes())
for j in range(len(music)):
    x=j/rate
    music[j]*=min(1,max(0,(12.95-x)*2,(x-13.998)*600),max(0,36-x))
write('public/voix.wav',voice)
write('public/bande.wav',music)
print('Mix peak',max(abs(v+m) for v,m in zip(voice,music)))
