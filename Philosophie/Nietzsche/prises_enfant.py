"""Générer la voix témoin du chapitre I avec la même diction que le prologue."""
from pathlib import Path
import json, re, subprocess

folder = Path('.local/enfant')
folder.mkdir(parents=True, exist_ok=True)
phrases = re.split(r'(?<=[.?])\s+', Path('chapitre.txt').read_text().strip())
# Respiration avant le titre de l'ouvrage.
phrases[28:29] = phrases[28].replace(', Le Monde', ',|Le Monde').split('|')
assert len(phrases) == 42
prononciation = {'Nietzsche':'Nitche', 'Röcken':'Reuquène', 'Frédéric-Guillaume IV':'Frédéric Guillaume quatre',
    'Friedrich':'Fridriche', 'Wilhelm':'Vilhelm', 'Naumburg':'Naoumbourg', 'Leipzig':'Laïptsigue',
    'Schopenhauer':'Chopène haoueur', 'Wagner':'Vagnère', '1844':'mille huit cent quarante-quatre',
    '1849':'mille huit cent quarante-neuf', '1865':'mille huit cent soixante-cinq', '1868':'mille huit cent soixante-huit'}
for i, phrase in enumerate(phrases):
    spoken = phrase
    for original, lecture in prononciation.items():
        spoken = spoken.replace(original, lecture)
    aiff = folder/f'{i}.aiff'
    subprocess.run(['say','-v','Jacques','-r','100','-o',aiff,spoken],check=True)
    if aiff.stat().st_size <= 4096:
        raise RuntimeError(f"Synthèse muette à la prise {i}")
    subprocess.run(['afconvert','-f','WAVE','-d','LEI16@44100',aiff,aiff.with_suffix('.wav')],check=True)
    print(i, phrase, flush=True)
(folder/'texte.json').write_text(json.dumps(phrases,ensure_ascii=False,indent=2))
