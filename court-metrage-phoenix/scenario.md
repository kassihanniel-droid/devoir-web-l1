# Phoenix — Trouver son chemin avec les agents intelligents

Court métrage pédagogique basé sur le chapitre 2 « Agents intelligents et résolution de problèmes » du Dr N’Golo Konaté, UFHB.

- Durée : 247.4 secondes
- Format : 1280 × 720, 24 images par seconde, H.264
- Voix off : français, fr-FR-DeniseNeural
- Sous-titres : piste française intégrée et fichier SRT
- Raccords : transitions entre scènes avec silence, sans coupure en milieu de phrase

## Découpage

| Scène | Titre | Durée |
| --- | --- | ---: |
| 1 | Phoenix, trouver son chemin | 18.9 s |
| 2 | L’agent : percevoir, décider, agir | 30.4 s |
| 3 | Formuler le problème | 27.9 s |
| 4 | L’espace des états | 26.7 s |
| 5 | BFS : explorer en largeur | 32.6 s |
| 6 | DFS : explorer en profondeur | 31.1 s |
| 7 | BFS ou DFS ? | 24.7 s |
| 8 | L’heuristique : un indice, pas une certitude | 28.4 s |
| 9 | À vous de tracer votre chemin | 26.8 s |

## Scénario et voix off

### 1. Phoenix, trouver son chemin

**À l’écran :** Agents intelligents et résolution de problèmes

Bienvenue dans Phoenix, un court métrage pour comprendre comment une machine trouve son chemin. Nous suivons un agent qui doit aller de Yopougon à Treichville, en Abidjan. Pour y arriver, il devra percevoir, décider, agir, puis recommencer.

### 2. L’agent : percevoir, décider, agir

**À l’écran :** Une boucle qui se répète jusqu’au but

Un agent est une entité qui perçoit son environnement et agit dessus pour atteindre un but. Imaginez un chauffeur de taxi : il regarde la route avec ses capteurs, choisit une direction, puis tourne le volant avec ses actionneurs. Une fois la route modifiée, il perçoit de nouveau. Cette boucle se répète jusqu’à l’arrivée. Un agent n’est donc pas forcément un robot : un filtre anti-spam est aussi un agent, puisque son environnement est numérique.

### 3. Formuler le problème

**À l’écran :** Cinq éléments avant de chercher

Pour résoudre un problème, il faut d’abord le formuler avec cinq éléments. L’état est une photo du problème à un instant donné. L’état initial est le point de départ. Les actions sont les déplacements possibles. Le test de but vérifie si l’on est arrivé. Enfin, le coût mesure le prix ou la durée d’une action. Ici, chaque trajet entre deux communes coûte un.

### 4. L’espace des états

**À l’écran :** Résoudre, c’est chercher un chemin

Ces communes et ces routes forment un graphe. Les communes sont les sommets, les routes sont les arêtes. En reliant toutes les situations possibles, on obtient l’espace des états. Résoudre le problème, c’est alors chercher un chemin de l’état initial à un état but. Pour le taquin trois fois trois, cet espace contient cent quatre-vingt et un mille quatre cent quarante états : impossible de tout dessiner.

### 5. BFS : explorer en largeur

**À l’écran :** Niveau par niveau, comme les ronds dans l’eau

BFS, l’exploration en largeur, avance comme les ronds dans l’eau. Il utilise une file : le premier arrivé est le premier servi. On explore d’abord les voisins de Yopougon, puis les voisins des voisins, niveau par niveau. Dans notre exemple, BFS trouve Yopougon, Attécoubé, Adjamé, Plateau, Treichville : quatre trajets. Parce qu’il explore du plus proche au plus lointain, BFS garantit un chemin le plus court en nombre d’actions.

### 6. DFS : explorer en profondeur

**À l’écran :** Avancer, rencontrer une impasse, revenir en arrière

DFS fait l'inverse : il s'enfonce le plus loin possible, comme dans un labyrinthe. Il utilise une pile : le dernier entré est le premier sorti. S'il rencontre une impasse, il revient en arrière et essaie une autre branche. Ici, Abobo et Port-Bouët sont des impasses. DFS finit par atteindre Treichville par Marcory, mais son chemin fait cinq trajets. Il a trouvé un chemin, pas nécessairement le plus court.

### 7. BFS ou DFS ?

**À l’écran :** Chemin, mémoire et garantie

Le choix dépend de ce que l'on cherche. BFS demande plus de mémoire, car il retient tout un niveau en attente, mais garantit le plus court chemin. DFS ne retient que le chemin en cours, donc utilise moins de mémoire, sans garantir la solution optimale. Dans les deux cas, il ne faut pas oublier de marquer les états déjà vus, sinon l'exploration tourne en rond.

### 8. L’heuristique : un indice, pas une certitude

**À l’écran :** Guider la recherche quand les possibilités explosent

Quand l'espace des états devient immense, explorer à l'aveugle ne passe plus à l'échelle. C'est l'explosion combinatoire. Une heuristique est une estimation rapide de la distance jusqu'au but. Par exemple, la distance à vol d'oiseau entre Adjamé et Treichville indique une direction probable, sans garantir la bonne route. L'algorithme A étoile combine le coût déjà parcouru et cette estimation pour guider le choix.

### 9. À vous de tracer votre chemin

**À l’écran :** Percevoir · Formuler · Explorer · Guider

Retenez l'essentiel : un agent perçoit, décide et agit. Un problème se décrit avec cinq éléments. BFS explore en largeur et garantit le plus court chemin ; DFS explore en profondeur et utilise moins de mémoire. Enfin, une heuristique guide la recherche quand les possibilités deviennent trop nombreuses. Maintenant, à vous de tracer votre propre chemin.

## Notes pédagogiques

- L’agent est expliqué par la boucle percevoir, décider, agir.
- L’état est présenté comme une photo du problème à un instant donné.
- BFS est comparé aux ronds dans l’eau et DFS à un labyrinthe avec retour en arrière.
- L’heuristique est présentée comme une estimation probable, jamais comme une certitude.
