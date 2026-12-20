"""Générer la voix de Charles du chapitre I avec la même diction que le prologue."""
from pathlib import Path
import json, re, subprocess, os
from concurrent.futures import ThreadPoolExecutor

folder = Path('.local/enfant-charles')
folder.mkdir(parents=True, exist_ok=True)
phrases = re.split(r'(?<=[.?])\s+', Path('chapitre.txt').read_text().strip())
# Respiration avant le titre de l'ouvrage.
phrases[28:29] = phrases[28].replace(', Le Monde', ',|Le Monde').split('|')
assert len(phrases) == 42
prononciation = {'Nietzsche':'Nitche', 'Röcken':'Reuquène', 'Frédéric-Guillaume IV':'Frédéric Guillaume quatre',
    'Friedrich':'Fridriche', 'Wilhelm':'Vilhelm', 'Naumburg':'Naoumbourg', 'Leipzig':'Laïptsigue',
    'Schopenhauer':'Chopène haoueur', 'Wagner':'Vagnère', '1844':'mille huit cent quarante-quatre',
    '1849':'mille huit cent quarante-neuf', '1865':'mille huit cent soixante-cinq', '1868':'mille huit cent soixante-huit'}
env=dict(os.environ,HF_HOME=str(Path('.local/voix-fr/hf').resolve()),HF_HUB_OFFLINE='1')
def create(i):
    spoken=phrases[i]
    for original,lecture in prononciation.items():
        spoken=spoken.replace(original,lecture)
    fille=folder/f'{i}.wav'
    raw=folder/f'{i}-brut.wav'
    key=folder/f'{i}.txt'
    if not (key.exists() and key.read_text()==spoken and fille.exists()):
        subprocess.run(['.local/voix-fr/pocket','generate','--language','french','--voice','charles','--text',spoken,'--output-path',raw,'--quiet'],env=env,check=True)
        subprocess.run(['afconvert','-f','WAVE','-d','LEI16@44100',raw,fille],check=True)
        key.write_text(spoken)
    print(i,phrases[i],flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(create,range(len(phrases))))
    (folder/'texte.json').write_text(json.dumps(phrases,ensure_ascii=False,indent=2))
