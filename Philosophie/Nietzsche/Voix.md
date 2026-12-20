# Voix françaises pour Nietzsche

[Ouvrir le comparatif](Voix.html) puis lancer la lecture. Cliquer sur le nom du narrateur pour conserver le même passage. Le bouton « Voix seule » coupe la musique et affiche le lecteur du WAV.

| Voix | Moteur | Hauteur médiane estimée sur 38 s | Écoute |
| --- | --- | --- | --- |
| Javert | Pocket TTS | 82 Hz | [Vidéo](out/Voix/javert.mp4) · [Voix](out/Voix/javert.wav) |
| Charles | Pocket TTS | 75 Hz | [Vidéo](out/Voix/charles.mp4) · [Voix](out/Voix/charles.wav) |
| Jean | Pocket TTS | 99 Hz | [Vidéo](out/Voix/jean.mp4) · [Voix](out/Voix/jean.wav) |
| Tom | Piper | 138 Hz | [Vidéo](out/Voix/tom.mp4) · [Voix](out/Voix/tom.wav) |
| Jacques | macOS | 127 Hz | [Vidéo initiale](out/Nietzsche.mp4) · [Voix](public/voix.wav) |

Les deux voix favorites pour les prochains essais sont **Javert et Charles**. Le bouton « Passer à Charles » ou « Passer à Javert » permet de les comparer au même instant. Javert ouvre le lecteur par défaut. Son registre est grave et la transcription de contrôle reconnaît la phrase « Son fils s’appelle Friedrich Nietzsche ». Elle confond parfois « son fils » avec « Sophie » pour Charles et Jean. La transcription est indicative. Écouter également « ceux qui rient » et « la maison d’un pasteur ». Les hauteurs sont des estimations par autocorrélation sur les plages voisées.

## Sources

- [Kyutai, Pocket TTS](https://github.com/kyutai-labs/pocket-tts) · [version téléchargée](https://github.com/kyutai-labs/pocket-tts/releases/tag/v4.0.1). Les préréglages Javert, Charles et Jean sont répertoriés en anglais. Le moteur est réglé sur le français. Un accent peut rester perceptible.
- [Modèle français de Kyutai sans clonage](https://huggingface.co/kyutai/pocket-tts-without-voice-cloning) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [catalogue des voix](https://huggingface.co/kyutai/tts-voices). Mention proposée pour la description si cette option est retenue — « Narration de synthèse réalisée avec Pocket TTS de Kyutai, modèle français sous CC BY 4.0. Montage et mixage pour cet épisode. »
- [Piper](https://github.com/OHF-Voice/piper1-gpl) · [fiche de Tom, français de France](https://huggingface.co/rhasspy/piper-voices/blob/main/fr/fr_FR/tom/medium/MODEL_CARD). La fiche de Tom mentionne AGPLv3. Les conditions applicables à une publication monétisée restent à vérifier pour la voix choisie.
- [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) propose aussi la création d’un timbre à partir d’une description en français. Option repérée, sans installation ni essai ici.

## Après un clonage

Les quatre WAV restent disponibles dans `out/Voix`. Une fois le prologue rendu, `python3 narration.py --remixer javert charles jean tom` recrée les MP4 à partir de ces pistes et de la musique. Cette commande fonctionne sans Pocket TTS ni Piper.

## Refaire les essais sur ce Mac

Depuis le dossier Nietzsche, lancer `python3 narration.py` pour les deux voix favorites, `python3 narration.py charles` pour Charles seul ou `python3 narration.py javert charles jean tom` pour les quatre essais. Les modèles, le moteur Pocket TTS et l’environnement isolé de Piper sont dans `.local/voix-fr`. Le texte vient de `src/texte.json`. Les prises sont gardées par voix et par ligne. Le script réutilise les prises identiques, puis remplace seulement les essais choisis dans `out/Voix`. La vidéo conserve les images originales et la musique. Le mix est ajusté pour les nouvelles prises. Le prologue initial et le chapitre I restent intacts.

Les tests rapides avec George, Marius, Giovanni et Gilles restent dans le cache. La diction de Gilles et le calage de certaines de ses répliques ont posé problème. Seules les quatre variantes du tableau ont été montées en entier.
