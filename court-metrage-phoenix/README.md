# Phoenix — court métrage HD

## Livrables

- `Phoenix_Agents_HD.mp4` : vidéo finale de 4 min 07 s, 1280 × 720 à 24 im/s, H.264 et AAC 48 kHz stéréo, au format MP4 courant et sans piste de sous-titres intégrée.
- `Phoenix_Agents_HD.srt` : sous-titres français séparés.
- `scenario.md` : découpage, durées et texte intégral de la voix off.
- `scenes.json` : source des neuf scènes.
- `generate_video.py` : génération des animations, de la voix off et du montage.
- `assets/Inter.ttf` : police Inter, distribuée sous licence SIL Open Font License ; voir `assets/OFL.txt`.
- `Phoenix_PDF_Complet_HD.mp4` : version complète des 37 pages, 15 min 34 s, 1280 × 720, H.264 et AAC 48 kHz stéréo.
- `Phoenix_PDF_Complet_HD.srt` : sous-titres français de la version complète.
- `scenario_complet.md` : découpage et narrations page par page.
- `full_narration.json` : source des 37 narrations.
- `generate_full_pdf.py` : génération de la version complète à partir du PDF source.

## Contenu pédagogique

Le film suit un agent de Yopougon à Treichville et explique les agents, la formulation d’un problème, l’espace des états, BFS, DFS et les heuristiques. Les notions abstraites sont illustrées par la boucle percevoir-décider-agir, les ronds dans l’eau pour BFS, le labyrinthe avec retours en arrière pour DFS et la distance à vol d’oiseau pour l’heuristique.

Chaque scène possède son propre enregistrement vocal. La durée vidéo est calculée à partir de cet enregistrement, avec une entrée silencieuse de 0,6 s et une sortie silencieuse de 1,4 s. Les fondues et les changements de scène ont donc lieu sans couper une phrase.

## Reproduction

Installer les outils Python :

```bash
python3 -m pip install pillow numpy edge-tts imageio-ffmpeg
```

Lancer le générateur depuis ce dossier :

```bash
PHOENIX_BUILD=/tmp/phoenix-film/build python3 generate_video.py
```

La synthèse vocale `fr-FR-DeniseNeural` utilise le service Edge TTS et nécessite une connexion réseau. Les fichiers temporaires sont écrits dans `PHOENIX_BUILD`. La vidéo finale et les sous-titres sont réécrits dans ce dossier.

Pour générer la version complète des 37 pages, fournissez le chemin du PDF source :

```bash
PHOENIX_FULL_BUILD=/tmp/phoenix-film/full python3 generate_full_pdf.py /chemin/vers/le/cours.pdf
```

Cette version affiche chaque page en HD avec un léger zoom, une narration propre à la page et des transitions silencieuses.

## Vérifications effectuées

- Décodage complet du MP4 sans erreur.
- Flux vidéo 1280 × 720 et audio AAC 48 kHz stéréo ; sous-titres fournis séparément en SRT.
- Huit raccords vérifiés avec un niveau RMS nul sur une fenêtre de 0,4 s centrée sur chaque transition.
- Niveau audio moyen de -21,0 dB et crête de -2,7 dB.
- Version complète : décodage intégral sans erreur, 37 pages, 36 raccords contrôlés avec un RMS maximal de 0,000029 sur les durées réelles des scènes.
- Version complète : audio moyen de -21,2 dB et crête de -1,6 dB ; aperçus des pages denses contrôlés.
