# Phoenix — version complète des 37 pages

Court métrage narré couvrant l’intégralité du chapitre 2 du Dr N’Golo Konaté, UFHB.

- Durée totale : 933.9 secondes
- Format : 1280 × 720, 24 images par seconde, H.264 et AAC 48 kHz stéréo
- Voix off : français, fr-FR-DeniseNeural
- Sous-titres : fichier SRT français séparé

## Découpage page par page

| Page | Titre | Durée |
| ---: | --- | ---: |
| 1 | Page de titre | 19.7 s |
| 2 | Objectifs du chapitre | 21.0 s |
| 3 | Plan du chapitre | 22.9 s |
| 4 | Rappel du chapitre un | 25.7 s |
| 5 | Le problème historique de trouver son chemin | 32.5 s |
| 6 | Explorer à l’aveugle ou se laisser guider | 27.1 s |
| 7 | L’agent perçoit, décide et agit | 26.2 s |
| 8 | Quatre éléments pour décrire un agent | 29.8 s |
| 9 | Un agent n’est pas forcément un robot | 24.1 s |
| 10 | Agent réflexe ou agent à but | 24.8 s |
| 11 | Cinq éléments pour formuler un problème | 24.4 s |
| 12 | Exemple de Yopougon à Treichville | 21.4 s |
| 13 | Exemple du taquin trois fois trois | 22.3 s |
| 14 | L’espace des états | 25.4 s |
| 15 | La file et la pile | 24.4 s |
| 16 | BFS, l’exploration en largeur | 23.2 s |
| 17 | BFS pas à pas, le départ | 24.1 s |
| 18 | BFS, Adjamé est un carrefour | 25.6 s |
| 19 | BFS, la file avance | 22.9 s |
| 20 | BFS, le but est découvert | 24.1 s |
| 21 | DFS, l’exploration en profondeur | 24.0 s |
| 22 | DFS pas à pas, la première impasse | 25.9 s |
| 23 | DFS pas à pas, jusqu’à Port-Bouët | 23.6 s |
| 24 | DFS pas à pas, le but est atteint | 27.0 s |
| 25 | BFS ou DFS ? | 25.9 s |
| 26 | L’explosion combinatoire | 25.0 s |
| 27 | L’heuristique, un indice pour se guider | 27.7 s |
| 28 | Ce qu’il faut retenir du cours | 27.1 s |
| 29 | Travaux dirigés, mode d’emploi | 24.7 s |
| 30 | Exercice un, sortir d’un labyrinthe | 25.2 s |
| 31 | Exercice un, correction | 27.8 s |
| 32 | Exercice deux, le taquin trois fois trois | 24.3 s |
| 33 | Exercice deux, correction | 27.0 s |
| 34 | Exercice trois, de Port-Bouët à Abobo | 24.7 s |
| 35 | Exercice trois, correction | 29.6 s |
| 36 | Questions de vérification | 26.5 s |
| 37 | Pour la prochaine séance | 26.0 s |

## Narrations

### Page 1 — Page de titre

Bienvenue dans ce court métrage complet consacré à l’initiation à l’intelligence artificielle. Nous traitons le chapitre deux, agents intelligents et résolution de problèmes, présenté par le Dr N’Golo Konaté, maître-assistant CAMES à l’UFHB, pour la licence un d’informatique.

### Page 2 — Objectifs du chapitre

À la fin de ce chapitre, vous serez capable de décrire un agent par ses capteurs, ses actionneurs, son environnement et son but. Vous saurez formuler un problème avec cinq éléments, dérouler BFS et DFS sur un petit graphe, comparer ces deux explorations et expliquer simplement ce qu’est une heuristique.

### Page 3 — Plan du chapitre

La séance dure deux heures, avec une heure de cours et une heure de travaux dirigés. Nous reviendrons sur le chapitre un, puis nous verrons le problème de départ, l’agent intelligent, la formulation d’un problème, BFS et DFS, enfin l’heuristique. Les travaux dirigés comprendront trois exercices et une synthèse.

### Page 4 — Rappel du chapitre un

Rappelons qu’une IA est une branche de l’informatique qui conçoit des systèmes réalisant des tâches demandant de l’intelligence. Nous retenons qu’une IA choisit la meilleure action pour atteindre un but. Elle peut suivre des règles écrites ou apprendre à partir d’exemples. Les IA actuelles sont faibles et spécialisées. Restons dans l’IA symbolique pour chercher la suite d’actions menant au but.

### Page 5 — Le problème historique de trouver son chemin

De nombreux problèmes ramènent à une même question : quelle suite d’actions mène du départ au but ? Sortir d’un labyrinthe, gagner aux échecs ou aller d’une ville à une autre. En 1956, Logic Theorist explore les étapes possibles. En 1957, General Problem Solver vise tout problème bien décrit. En 1959, Dijkstra et Moore traitent les plus courts chemins et les labyrinthes. En 1968, A étoile guide le robot Shakey.

### Page 6 — Explorer à l’aveugle ou se laisser guider

Deux approches s’opposent. L’exploration aveugle essaie les possibilités dans un ordre fixé, sans savoir où se trouve le but. Elle finit par trouver, mais explore souvent des choses inutiles. L’exploration guidée utilise une heuristique, un indice qui suggère les possibilités les plus prometteuses. Chercher vos clés illustre la différence : fouiller toutes les pièces ou commencer par l’endroit habituel.

### Page 7 — L’agent perçoit, décide et agit

Un agent est une entité qui perçoit son environnement et agit sur lui pour atteindre un but. Sa boucle comprend trois temps : percevoir avec ses capteurs, décider de l’action qui rapproche du but, puis agir avec ses actionneurs. L’action modifie l’environnement et la boucle recommence. Un chauffeur de taxi regarde la route, choisit de tourner, tourne le volant, puis regarde de nouveau.

### Page 8 — Quatre éléments pour décrire un agent

Pour décrire un agent, posez toujours quatre questions. Avec quoi perçoit-il, ses capteurs ? Avec quoi agit-il, ses actionneurs ? Dans quel environnement évolue-t-il ? Quel but cherche-t-il à obtenir ? Le robot aspirateur détecte les obstacles et la poussière, utilise ses roues et son aspiration, évolue dans les pièces et veut un sol propre. Un logiciel peut aussi être un agent.

### Page 9 — Un agent n’est pas forcément un robot

Trois agents différents utilisent les mêmes quatre éléments. L’application de navigation perçoit le GPS et le trafic, affiche un itinéraire et veut arriver au plus vite. Le programme d’échecs observe les pièces, joue un coup et veut gagner. Le filtre anti-spam analyse les messages, les classe et cherche à ne perdre ni spam visible ni bon message.

### Page 10 — Agent réflexe ou agent à but

Un agent réflexe applique une règle de type si je perçois ceci, alors je fais cela, sans examiner les conséquences. Un agent à but imagine plusieurs suites d’actions et choisit celle qui atteint le but. Il est rationnel s’il choisit l’action qui le rapproche le plus de son but, compte tenu de ce qu’il perçoit. Réfléchissez maintenant à un feu tricolore à minuterie.

### Page 11 — Cinq éléments pour formuler un problème

Une machine ne comprend pas simplement va à l’amphi. Il faut formuler le problème avec cinq éléments : l’état, une photo du problème ; l’état initial, le départ ; les actions possibles ; le test de but ; et le coût de chaque action. Aller de la maison à l’amphi permet de marcher ou de prendre un gbaka. Une solution est une suite d’actions.

### Page 12 — Exemple de Yopougon à Treichville

Dans le graphe des communes d’Abidjan, chaque boîte est un sommet et chaque trait une arête. L’état est la commune où l’on se trouve, l’état initial Yopougon, les actions mènent à une commune voisine, le but est Treichville et chaque trajet coûte un. Ce graphe est volontairement simplifié et servira pendant toute la séance.

### Page 13 — Exemple du taquin trois fois trois

Le taquin contient huit tuiles numérotées et une case vide. L’état est une disposition des tuiles, l’état initial est mélangé, une action glisse une tuile voisine dans la case vide, le but est l’ordre de un à huit et chaque déplacement coûte un. Ici, deux actions suffisent : le cinq monte, puis le huit glisse à gauche.

### Page 14 — L’espace des états

L’espace des états contient toutes les situations atteignables depuis le départ. On le dessine comme un graphe : un sommet par état et une arête par action. Le trajet utilise dix états, mais le taquin trois fois trois en compte cent quatre-vingt et un mille quatre cent quarante. Résoudre, c’est chercher un chemin vers un état but ; la meilleure solution a le coût total le plus faible.

### Page 15 — La file et la pile

Pendant l'exploration, la machine retient les états découverts mais pas traités. La file est premier entré, premier sorti, comme une file d’attente au guichet. La pile est dernier entré, premier sorti, comme une pile d’assiettes. Ce choix change tout : avec une file, on obtient BFS ; avec une pile, on obtient DFS.

### Page 16 — BFS, l’exploration en largeur

BFS explore niveau par niveau, comme les ronds dans l’eau autour d’un caillou. On met le départ dans la file, on retire la première commune pour la traiter, puis on ajoute à la fin ses voisins jamais vus. Si le but est découvert, c’est gagné. Les voisins sont examinés par ordre alphabétique et une commune déjà vue n’est jamais ajoutée deux fois.

### Page 17 — BFS pas à pas, le départ

Au départ, la file contient Yopougon. On traite Yopougon et on ajoute son seul voisin, Attécoubé. On traite ensuite Attécoubé : Adjamé est nouveau, Yopougon est déjà vue et n’est pas rajoutée. La file contient donc Adjamé. En vert sont les communes traitées, en orange celles qui attendent, en blanc celles non découvertes.

### Page 18 — BFS, Adjamé est un carrefour

On traite Adjamé. Ses voisins sont Abobo, Attécoubé, Cocody et Plateau. Attécoubé est déjà vue ; Abobo, Cocody et Plateau sont ajoutées dans l’ordre alphabétique. La file contient Abobo, Cocody, Plateau. BFS traitera ces trois communes avant d’aller plus loin, car elles sont toutes à trois trajets de Yopougon.

### Page 19 — BFS, la file avance

On traite Abobo : son seul voisin, Adjamé, est déjà vu. Abobo est une impasse et la file devient Cocody, Plateau. On traite ensuite Cocody : Marcory est nouvelle et rejoint la fin de la file. Elle passera après Plateau, qui attendait avant elle. La file respecte donc l’ordre d’arrivée.

### Page 20 — BFS, le but est découvert

On traite Plateau et on découvre Treichville, qui est le but. Pour retrouver le chemin, on remonte les communes qui ont découvert leurs successeurs : Treichville par Plateau, Plateau par Adjamé, Adjamé par Attécoubé, Attécoubé par Yopougon. Le chemin fait quatre trajets. BFS garantit toujours le plus court chemin en nombre d’actions.

### Page 21 — DFS, l’exploration en profondeur

DFS fait l’inverse de BFS : il s’enfonce le plus loin possible sur un chemin et revient en arrière seulement lorsqu’il est bloqué. On marque la commune vue, on avance vers le premier voisin jamais vu, et si aucun n’existe, on revient d’une commune. Le chemin en cours est rangé dans une pile : avancer empile, revenir en arrière dépile.

### Page 22 — DFS pas à pas, la première impasse

DFS part de Yopougon, puis Attécoubé et Adjamé. À Adjamé, le premier voisin jamais vu est Abobo. Abobo n’a pas d’autre voisin : c’est une impasse. La pile contient Yopougon, Attécoubé, Adjamé, Abobo au sommet. DFS s’éloigne du but sans le savoir, car il n’a aucune idée de la position de Treichville.

### Page 23 — DFS pas à pas, jusqu’à Port-Bouët

On revient à Adjamé en dépilant Abobo, puis on va à Cocody, Marcory, Koumassi et Port-Bouët, une nouvelle impasse. À Marcory, Treichville était juste à côté, mais Koumassi vient avant Treichville dans l’alphabet. DFS suit sa règle sans regarder où se trouve le but. La pile contient alors sept communes.

### Page 24 — DFS pas à pas, le but est atteint

On revient de Port-Bouët à Koumassi, puis à Marcory. Le dernier voisin jamais vu est Treichville : le but est atteint. Le chemin contenu dans la pile est Yopougon, Attécoubé, Adjamé, Cocody, Marcory, Treichville, soit cinq trajets. BFS en trouve quatre. DFS trouve un chemin, pas le plus court, mais utilise peu de mémoire.

### Page 25 — BFS ou DFS ?

Comparons les deux. BFS utilise une file, explore niveau par niveau, trouve ici quatre trajets, garantit le plus court chemin et demande beaucoup de mémoire. DFS utilise une pile, suit un chemin jusqu’au bout, trouve cinq trajets, ne garantit pas le plus court et utilise peu de mémoire. Dans les deux cas, oublier de marquer les états vus fait tourner en rond.

### Page 26 — L’explosion combinatoire

BFS et DFS passent bien sur dix communes, mais le nombre d’états grandit très vite. Le taquin trois fois trois en a cent quatre-vingt et un mille quatre cent quarante, le taquin quatre fois quatre environ dix mille milliards, et les échecs plus de possibilités que d’atomes dans l’univers observable. Même un ordinateur rapide ne peut pas tout essayer : il faut guider l’exploration.

### Page 27 — L’heuristique, un indice pour se guider

Une heuristique estime rapidement la distance qui sépare un état du but. Ce n’est pas la vraie distance, mais un indice facile à calculer. La distance à vol d’oiseau entre Adjamé et Treichville suggère une direction probable. Au taquin, compter les tuiles mal placées donne une autre heuristique. Elle ne garantit pas la bonne direction. A étoile combine le coût parcouru et cette estimation.

### Page 28 — Ce qu’il faut retenir du cours

Retenez six points. Un agent perçoit, décide et agit pour atteindre un but. Un problème se formule avec cinq éléments. Résoudre, c’est chercher un chemin dans le graphe des états. BFS utilise une file et garantit le plus court chemin. DFS utilise une pile et utilise peu de mémoire. Une heuristique guide l’exploration quand les possibilités sont trop nombreuses.

### Page 29 — Travaux dirigés, mode d’emploi

Les travaux dirigés durent une heure et se font en binôme sur papier quadrillé. Prévoyez vingt minutes pour chaque premier exercice, vingt pour le deuxième et quinze pour le troisième, correction comprise. Cherchez d’abord seuls. Ne revisitez jamais un état vu, respectez l’ordre indiqué et notez la file pour BFS ou le chemin en cours pour DFS.

### Page 30 — Exercice un, sortir d’un labyrinthe

Exercice un : un agent se trouve sur la case D et veut atteindre A. Il se déplace d’une case à la fois sans traverser les murs ni sortir de la grille. Formula le problème avec les cinq éléments, déroule BFS et DFS en numérotant les cases, puis compare les chemins et le nombre de cases explorées. Les déplacements essaient haut, droite, bas, gauche.

### Page 31 — Exercice un, correction

Correction de l’exercice un. L’état est la case occupée, le départ D, les actions vont vers une case libre voisine, le but est A et chaque déplacement coûte un. BFS et DFS trouvent ici le même chemin de six déplacements. BFS traite neuf cases avant de découvrir A ; DFS en visite dix, dont deux impasses. Seul BFS garantit que six est le minimum.

### Page 32 — Exercice deux, le taquin trois fois trois

Exercice deux : partez de l’état initial du taquin et atteignez l’état but. Formula le problème avec les cinq éléments, dessinez les deux premiers niveaux de l’arbre d’exploration sans redessiner un état vu, comptez les états à chaque niveau et indiquez si le but apparaît. Quelle exploration est sûre de trouver la solution la plus courte ? Repérez d’abord la case vide.

### Page 33 — Exercice deux, correction

Correction de l’exercice deux. Au niveau un, deux tuiles, le deux et le trois, peuvent bouger : il y a deux états. Au niveau deux, chaque branche donne deux états nouveaux après avoir exclu le retour à l’état initial : il y en a quatre. Le but apparaît au niveau deux avec deux déplacements, le trois monte puis le six monte. BFS garantit cette solution la plus courte.

### Page 34 — Exercice trois, de Port-Bouët à Abobo

Exercice trois : reprenez le graphe des communes, mais partez de Port-Bouët pour atteindre Abobo. Déroulez BFS en donnant la file à chaque étape et le chemin trouvé. Déroulez DFS en donnant le chemin et les impasses. Comparez les deux résultats. Les voisins sont examinés par ordre alphabétique et une commune déjà vue n’est jamais revisitée.

### Page 35 — Exercice trois, correction

Correction de l’exercice trois. BFS traite Port-Bouët, Koumassi, Marcory, Cocody, Treichville, puis Adjamé, qui découvre Abobo. DFS avance directement de Port-Bouët à Koumassi, Marcory, Cocody, Adjamé et Abobo, sans impasse. Les deux trouvent le même chemin de cinq trajets. DFS y trouve le plus court par chance, ce qui ne contredit pas le cours.

### Page 36 — Questions de vérification

Vérifiez maintenant vos acquis. Citez les quatre éléments qui décrivent un agent et les cinq de la formulation d’un problème. Quelle structure BFS et DFS utilisent-ils ? Laquelle garantit le plus court chemin et pourquoi ? Que se passe-t-il si l’on oublie de marquer les états vus ? Proposez enfin une heuristique pour sortir d’un labyrinthe dont on connaît la sortie.

### Page 37 — Pour la prochaine séance

Pour la prochaine séance, le chapitre trois traitera la représentation des connaissances et le raisonnement : faits, règles si alors et systèmes experts. Travaillez personnellement l’exercice trois dans l’autre sens, d’Abobo à Port-Bouët, avec BFS puis DFS, et suivez le chapitre deux d’Elements of AI. Les références sont Russell et Norvig, ainsi que Elements of AI.
