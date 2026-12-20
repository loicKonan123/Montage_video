# Où passe ta paie ?

Prototype du premier chapitre, de 00:00 à 00:36, à valider avant la suite du montage. Le texte correspond au premier paragraphe de `../Prompteur.txt`. Le storyboard d’origine reste dans `../Script-Paie.html`.

## Regarder

Ouvrir `out/Paie-Intro.mp4`. Les sous-titres français facultatifs sont dans `out/Paie-Intro.srt`. La voix témoin Amélie provient de macOS. Prévoir une narration définitive et recaler le montage avant diffusion.

## Modifier sur ce Mac

Depuis le dossier `paie`, lancer `./projet studio` pour ouvrir la composition Intro. Pour rendre une nouvelle version, utiliser `./projet video`. Le rendu remplace le MP4 précédent. Pour contrôler le typage, lancer `./projet test`.

Le lanceur utilise Node.js 22 installé localement dans `.local`, sans installation globale. Sur une autre machine, installer les dépendances avec `npm ci` et adapter le chemin de Chrome dans package.json. Les fichiers de public sont suffisants pour relancer le rendu.

- `src/Intro.tsx` règle le minutage et les enchaînements.
- `src/Art.tsx` contient les illustrations vectorielles et les animations réutilisables.
- `public/malik.png` est la nouvelle illustration créée avec ImageGen à partir du premier plan. Voir [la consigne](IMAGE.md).
- `public/voix.wav` et `public/bande.wav` sont les deux pistes audio. Pour reconstruire ces pistes sur ce Mac, lancer `python3 tools/voix.py` puis `python3 tools/son.py`. Cette opération remplace les pistes et le SRT.
- `tools/controle.swift` produit une planche de douze images depuis le MP4.

## Chiffres du scénario

Les trois dépenses totalisent 1 800 $ par différence entre le dépôt et le solde. Leur répartition individuelle reste inconnue. La comparaison suit la simulation du chapitre 8. Avec 200 $ versés en fin de mois et un taux mensuel de 7 % divisé par 12, l’écart entre 480 et 360 versements s’élève à environ 280 968 $. Le montant à l’écran est arrondi à 280 000 $ pour l’ouverture.
