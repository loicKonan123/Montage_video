# Montage

Ce dépôt regroupe les sources de deux projets vidéo en français.

| Projet | Écriture | Montage |
| --- | --- | --- |
| Philosophie | [Calendrier et scripts](Philosophie/Plan.html) · [Suivi](Philosophie/Suivi.csv) | [Nietzsche](Philosophie/Nietzsche/README.md) · [Aperçu](Philosophie/Nietzsche/out/Apercu-01.jpg) · [Voix](Philosophie/Nietzsche/Voix.html) |
| Où passe ta paie ? | [Scénarimage](Script-Paie.html) · [Prompteur](Prompteur.txt) · [Plans](plans/) | [Projet Remotion](paie/README.md) · [Aperçu](paie/out/Apercu.jpg) |

Ouvrir les pages HTML sur le Mac. Les aperçus, les sous-titres, les illustrations et les pistes WAV sont inclus. Les vidéos MP4, les dépendances, les modèles vocaux et les caches restent sur la machine de montage.

## Préparer une copie sur Mac Apple Silicon

Utiliser Node.js 22 avec npm, Python 3, zsh et Google Chrome dans le dossier Applications. Le premier lancement de cette commande installe les dépendances de `paie/package-lock.json` si elles manquent, relie Nietzsche au même dossier de dépendances et vérifie les deux projets TypeScript.

```sh
./preparer
```

L'installation existante peut aussi utiliser Node depuis `paie/.local/bin`. Pour ouvrir le studio, lancer l'une des commandes suivantes depuis la racine.

```sh
./paie/projet studio
./Philosophie/Nietzsche/projet studio
./Philosophie/Nietzsche/chapitre studio
```

## Recréer les vidéos

Ces commandes remplacent les MP4 de travail. Pour Nietzsche, rendre le prologue avant le chapitre afin de produire le montage assemblé.

```sh
./paie/projet video
./Philosophie/Nietzsche/projet video
./Philosophie/Nietzsche/chapitre video
python3 Philosophie/Nietzsche/narration.py --remixer javert charles jean tom
```

Le comparatif utilise les enregistrements conservés. [Javert](Philosophie/Nietzsche/out/Voix/javert.wav) et [Charles](Philosophie/Nietzsche/out/Voix/charles.wav) sont les deux voix favorites. La commande `--remixer` sans noms sélectionne ces deux voix. Pour modifier la narration, consulter les [notes sur les moteurs vocaux](Philosophie/Nietzsche/Voix.md).

La maquette historique de 45 secondes reste dans les archives locales. Les commandes ci-dessus reconstruisent la version actuelle de 38 secondes et son chapitre.
