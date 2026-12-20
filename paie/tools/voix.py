from pathlib import Path
import subprocess as sp
parts = [
"Vendredi, jour de paie.",
"Malik ouvre son application bancaire.",
"Deux mille dollars viennent de rentrer.",
"Il paie son loyer,",
"son épicerie,",
"ses factures…",
"et là, il lui reste",
"deux cents dollars.",
"Il hésite.",
"Est-ce qu’il les garde dans son compte ?",
"Est-ce qu’il rembourse sa carte ?",
"Ou est-ce qu’il commence à investir ?",
"On va suivre ces deux cents dollars.",
"Et tu vas voir pourquoi attendre dix ans avant de commencer",
"peut faire une différence de plus d’un quart de million."
]
assert ' '.join(parts)==Path('../Prompteur.txt').read_text().splitlines()[0].strip()
for i,p in enumerate(parts):
    name = '.local/v'+str(i)
    sp.run(['say','-v','Amélie','-r','133','-o',name+'.aiff',p],check=True)
    assert Path(name+'.aiff').stat().st_size>4096
    sp.run(['afconvert','-f','WAVE','-d','LEI16@44100',name+'.aiff',name+'.wav'],check=True)
import json
Path('src/texte.json').write_text(json.dumps(parts,ensure_ascii=False,indent=2))
