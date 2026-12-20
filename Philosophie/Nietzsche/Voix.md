# Charles · Narration de Nietzsche

[Revenir au plan](../Plan.html#pilot) · [Prologue](out/Nietzsche.mp4) · [Voix du prologue](public/voix.wav) · [Voix du chapitre](public/voix-enfant.wav)

La narration utilise la voix Charles de [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) avec le [modèle français de Kyutai](https://huggingface.co/kyutai/pocket-tts-without-voice-cloning). Les 42 prises du chapitre suivent les repères du montage original.

Pour modifier le chapitre sur ce Mac, éditer le texte et ses sous-titres en conservant les 42 répliques. Depuis le dossier Nietzsche, lancer `python3 prises_enfant.py` puis `python3 son_enfant.py`. Le mixage reprend les images du chapitre existant et remplace le son, les sous-titres et le montage assemblé. Ces commandes nécessitent les outils locaux.
