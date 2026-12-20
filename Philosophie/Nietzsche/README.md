# Y01 · Nietzsche — Le philosophe qui a fait trembler le monde

Ouvrir [le calendrier de la chaîne](../Plan.html) pour lire le texte et voir la maquette. Le nom de chaîne reste provisoire. Rien n’a été publié.

Voix favorites pour les prochains essais de narration — **Javert et Charles**.

[Comparer quatre voix au prologue original](Voix.html) · [Réglages et sources](Voix.md)

## Fichiers

- [Prologue et chapitre I](out/Nietzsche-01.mp4) · 3 min 15 avec [sous-titres français](out/Nietzsche-01.srt) et [aperçu en images](out/Apercu-01.jpg).
- [L’enfant de pasteur](out/Enfant.mp4) · chapitre seul de 2 min 37, [sous-titres](out/Enfant.srt), [voix](public/voix-enfant.wav) et [musique](public/musique-enfant.wav).
- [Script intégral fourni](Script-fourni.txt) et [premier extrait](Original.md), conservés tels quels. La maquette reprend l’adaptation déjà écrite dans [chapitre.txt](chapitre.txt). Le passage sur les études et la musique suit la chronologie des sources ci-dessous.
- [Prologue en français](out/Nietzsche.mp4) — maquette de 38 secondes en 1920 × 1080 à 30 images par seconde. La voix Jacques de macOS est une piste de travail. Le son instrumental a été composé pour la séquence.
- [Sous-titres du prologue](out/Nietzsche.srt) — plage horaire de chaque réplique.
- [Prompteur des 3 min 15](Prompteur.txt) — adaptation de la matière fournie.
- [Ancienne proposition d’épisode](Episode-complet.txt) — suite écrite avant réception du script intégral. Le minutage indicatif de 8 min 45 dépend de la diction et des silences. La scène de la boîte est inventée pour ouvrir la discussion.
- [Les cinq illustrations et leurs consignes](IMAGE.md) — les personnes de la foule sont fictives.

## Prologue · Débit et pauses

La [voix seule](public/voix.wav) est enregistrée en treize prises au même débit. La [version précédente de 45 secondes](out/Nietzsche-45s.mp4) reste disponible pour comparaison. Dans le nouveau montage, les fins silencieuses sont mesurées avant de poser les pauses. La question sur les valeurs se dit d’un seul souffle. Le texte reste inchangé.

Les phrases sont dans `src/texte.json`. Pour ajuster uniquement les pauses, modifier les valeurs en secondes dans `son.py` puis lancer `python3 son.py` et `./projet video`. Le montage recalcule ses repères dans `src/rythme.json`. Si les prises locales manquent, exécuter d’abord `python3 voix.py` sur ce Mac. Le découpage actuel suppose treize prises.

## Chapitre I · L’enfant de pasteur

| Montage | Contenu |
| --- | --- |
| 00:38–01:12 | Röcken, les prénoms du roi et les quelques pas entre le presbytère et l’église. |
| 01:12–01:32 | Les deux deuils et le départ pour Naumburg. |
| 01:32–02:07 | Bonn, théologie et philologie. Deux phrases fictives montrent ce qui change quand « parfois » disparaît. |
| 02:07–02:43 | La librairie de Leipzig, Schopenhauer, la musique et Wagner. |
| 02:43–02:54 | La nomination à Bâle à vingt-quatre ans. |
| 02:54–03:15 | Retour à la lanterne du § 125. Pourquoi l’homme pense-t-il être arrivé trop tôt ? |

Lancer `./chapitre studio` pour prévisualiser ou `./chapitre video` pour rendre le chapitre et l’assembler avec le prologue. `./chapitre assembler` refait uniquement l’assemblage. Les rendus de 38 et 45 secondes restent séparés.

La voix Jacques et la musique sont provisoires. Pour les régénérer, lancer `python3 prises_enfant.py`, puis `python3 son_enfant.py`. La seconde commande produit aussi les repères d’image, les deux fichiers SRT et la piste du lecteur de Plan.html. Le montage utilise les 42 prises dans leur ordre actuel. Si le nombre de phrases change, revoir les pauses et les repères dans `src/enfant.tsx`. Les gravures sont imaginées et le motif musical a été créé pour la maquette.

## Suite de l’ancienne proposition · À réexaminer avec le script intégral

| Temps indicatif | Visuel proposé | Son et transition |
| --- | --- | --- |
| 03:15–04:45 | Lanterne au sol, mise en évidence du « nous », éclair au-dessus des montagnes. | Décaler volontairement le tonnerre pour faire sentir le temps qui passe. |
| 04:45–06:15 | Au § 343, tracer les raisons possibles de tenir parole. | La voix avance seule vers la question du témoin. |
| 06:15–07:45 | Dans une cuisine fictive, une boîte, une enveloppe. Un rayon de lumière révèle le prénom. | Glissement de papier, puis deux secondes de silence. |
| 07:45–08:45 | Horizon maritime et retour au pli de l’enveloppe, toujours fermé. | Ressac léger, dernière question, silence. |

## Repères de lecture

La citation française vient du [Gai Savoir, livre III, § 125, traduction Henri Albert](https://fr.wikisource.org/wiki/Le_Gai_Savoir/Livre_troisi%C3%A8me). Le [livre V, § 343](https://fr.wikisource.org/wiki/Le_Gai_Savoir/Livre_cinqui%C3%A8me) permet de préciser le contexte européen et la double tonalité du diagnostic. La comparaison entre deux manuscrits illustre une méthode de lecture. Elle ne prétend pas qu’une variante réelle du texte de Nietzsche a supprimé un mot.

Pour la chronologie, consulter la [Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/nietzsche-life-works/) et le [Deutsches Historisches Museum](https://www.dhm.de/lemo/biografie/friedrich-nietzsche). Les anecdotes musicales d’enfance du brouillon n’ont pas été confirmées par ces références. Les deuils sont datés sans en déduire le moment où Nietzsche a cessé de croire.

## Montage sur ce Mac

Les fichiers sources sont séparés du projet de paie. Après un clonage, lancer `./preparer` depuis la [racine du dépôt](../../README.md). Les deux projets partagent les dépendances de Remotion. Les liens vidéo fonctionnent après le rendu local. Dans le dossier Nietzsche, ./projet studio prévisualise la composition, ./projet test vérifie TypeScript et ./projet video remplace le MP4 de travail. Pour le son du prologue, le rendu utilise voix.wav et bande.wav dans public. Pour les recréer avec la voix témoin, enchaîner python3 voix.py puis python3 son.py. Ces commandes remplacent les pistes et les sous-titres.
