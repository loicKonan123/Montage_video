"""Une prise par phrase, à débit constant. Les pauses sont gérées dans son.py."""
import json
from pathlib import Path
import subprocess as sp
import wave

folder = Path('.local/rythme')
folder.mkdir(exist_ok=True)
sentences = json.loads(Path('src/texte.json').read_text())
for i, sentence in enumerate(sentences):
    source = folder / f'prise-{i}.aiff'
    out = source.with_suffix('.wav')
    spoken = sentence.replace('Nietzsche', 'Nitche').replace('Il crie «', 'Il crie, «')
    sp.run(['say','-v','Jacques','-r','100','-o',source,spoken], check=True)
    if source.stat().st_size <= 4096:
        raise RuntimeError('La synthèse vocale macOS a produit un fichier vide.')
    sp.run(['afconvert','-f','WAVE','-d','LEI16@44100',source,out], check=True)
    with wave.open(str(out)) as w:
        print(f'{i:02}  {w.getnframes()/w.getframerate():.2f}s  {sentence}',flush=True)
