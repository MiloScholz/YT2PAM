# Journal de développement — YT2PAM

## Intentions initiales

J'ai choisi une architecture modulaire dans laquelle chaque fonctionnalité principale possède son propre fichier Python. Le programme principal sert à orchestrer les différentes fonctions afin de faciliter la lecture, le débogage et la maintenance du code.

Mon objectif est de réaliser l'ensemble du cahier des charges, des améliorations et des bonus, en développant le plus possible de manière autonome.
______________________________________________________________________________________________________________________________________________________________________

# Implémentations

## Préparation de l'environnement — Jalon 0

Création de l'environnement virtuel, initialisation du dépôt Git et publication sur GitHub.

**Origine de l'idée :** jalon 0 et bonus Git.

**Difficultés rencontrées :** activation du venv sous PowerShell, configuration de Git et distinction entre commit et push.

## Fonctionnalité 1 : xml_checker

Détection des fichiers XML dans le dossier `drop_XML_here` et retour du nom du fichier détecté. Surveillance continue depuis le programme principal.

**Origine de l'idée :** besoin fonctionnel et jalon 6.

**Difficultés rencontrées :** gestion de la boucle, du temps d'attente et compréhension de `continue`, `break` et `pass`.

## Fonctionnalité 2 : ffmpeg_checker

Vérification de la disponibilité de FFmpeg avec `shutil.which()`. Retourne un booléen permettant d'interrompre le programme si FFmpeg est absent.

**Origine de l'idée :** initiative personnelle pour vérifier les prérequis.

**Difficultés rencontrées :** compréhension du PATH, de `None` et des valeurs de retour booléennes.

## Fonctionnalité 3 : xml_reader

Lecture du fichier XML avec `xml.etree.ElementTree` et retour d'un dictionnaire `song_details` contenant le titre, la description et l'URI.

**Origine de l'idée :** jalon 1.

**Difficultés rencontrées :** extraction du contenu des balises XML, transmission des arguments et récupération des valeurs de retour.

## Fonctionnalité 4 : is_file_unique

Comparaison de l'URI du morceau avec l'historique JSON. En cas de doublon, le fichier XML est archivé et le programme reprend sa surveillance.

**Origine de l'idée :** jalon 6 et initiative personnelle pour l'archivage.

**Difficultés rencontrées :** syntaxe JSON, parcours des données et mauvais placement du `return`, interrompant prématurément la comparaison.

## Fonctionnalité 5 : length_checker

Récupération de la durée de la vidéo avec `yt-dlp`, sans téléchargement. Les fichiers XML correspondant à des vidéos de plus de 10 minutes sont écartés.

**Origine de l'idée :** jalon 4 et initiative personnelle pour l'archivage.

**Difficultés rencontrées :** utilisation de `extract_info()` et extraction de la durée depuis les métadonnées.

## Fonctionnalité 6 : audio_downloader

Téléchargement de l'audio avec `yt-dlp` et conversion en MP3 avec FFmpeg. J'ai choisi cette bibliothèque pour son intégration à Python et l'automatisation du post-traitement.

**Origine de l'idée :** jalon 4, documentation et aide de l'IA.

**Difficultés rencontrées :** configuration de `yt-dlp`, récupération de l'identifiant YouTube et construction du chemin du MP3 temporaire.

## Fonctionnalité 7 : archivage des fichiers XML

Conservation des fichiers XML dans trois dossiers (`discarded_xml`, `downloaded_xml` et `failed_xml`) selon le résultat du traitement. Utilisation de compteurs pour numéroter les fichiers.

**Origine de l'idée :** initiative personnelle pour améliorer la traçabilité.

**Difficultés rencontrées :** réinitialisation des compteurs à chaque itération. Les collisions de noms après redémarrage restent à gérer.

## Fonctionnalité 8 : portabilité des chemins

Remplacement des chemins absolus par des chemins relatifs et définition du répertoire de travail à partir de l'emplacement de `main.py`.

**Origine de l'idée :** initiative personnelle avec l'aide de l'IA.

**Difficultés rencontrées :** distinction entre le répertoire de travail courant et l'emplacement du script Python.

## Fonctionnalité 9 : logs

Centralisation de la journalisation avec `logging` et `colorlog`. Affichage coloré des messages INFO et supérieurs dans le terminal, et conservation des messages DEBUG dans un fichier horodaté.

**Origine de l'idée :** cahier des charges et initiative personnelle pour la présentation des logs.

**Difficultés rencontrées :** compréhension des handlers, des formatters et des niveaux de journalisation.

## Fonctionnalité 10 : gestion des exceptions

Intégration de blocs `try/except` dans la boucle principale pour journaliser les erreurs XML et vidéo sans interrompre le programme. Centralisation de l'archivage des fichiers en échec dans une fonction `failed()`.

**Origine de l'idée :** cahier des charges et modularisation personnelle avec l'aide de l'IA.

**Difficultés rencontrées :** placement des blocs `try/except`, transmission des arguments, portée des variables locales et incrémentation des compteurs.

## Fonctionnalité 11 : arrêt propre du programme

Interception de `KeyboardInterrupt` pour permettre l'arrêt du programme avec Ctrl+C sans afficher de traceback, tout en journalisant l'événement.

**Origine de l'idée :** initiative personnelle pour améliorer l'expérience utilisateur.

**Difficultés rencontrées :** identification de l'exception et placement du bloc `try/except`.

## Amélioration 3 : sécurisation du token PAM

Anticipation de l'amélioration 3 en récupérant directement le token depuis la variable d'environnement `PAM_TOKEN`. Le programme s'arrête si celle-ci est absente.

**Origine de l'idée :** amélioration 3 du cahier des charges, anticipée pour éviter le stockage d'un secret dans le projet.

**Difficultés rencontrées :** définition et suppression des variables d'environnement sous PowerShell, récupération avec `os.environ` et gestion de `KeyError`.

## Fonctionnalité 12 : pam_healthcheck

Vérification de la disponibilité du PAM par une requête HTTP GET avant le téléchargement du MP3. En cas d'indisponibilité, le programme attend 60 secondes avant une nouvelle tentative.

**Origine de l'idée :** initiative personnelle pour améliorer la robustesse du programme.

**Difficultés rencontrées :** découverte de `requests`, gestion des erreurs réseau et des timeouts.

## Fonctionnalité 13 : asset_maker

Création d'un asset sur le PAM par une requête HTTP POST authentifiée, transmission des métadonnées au format JSON et récupération de l'identifiant unique de l'asset.

**Origine de l'idée :** jalon 2 et documentation de l'API du PAM.

**Difficultés rencontrées :** construction des headers, authentification Bearer et compréhension de `raise_for_status()`.

## Fonctionnalité 14 : json_config

Création d'une fonction dédiée à la lecture du fichier de configuration JSON, permettant actuellement de récupérer l'URL du PAM et le nom de l'auteur.

**Origine de l'idée :** amélioration 2 et volonté de conserver une architecture modulaire.

**Difficultés rencontrées :** accès aux dictionnaires imbriqués, retour de plusieurs variables et gestion des exceptions liées à la configuration.

## Fonctionnalité 15 : upload_mp3

Envoi du fichier MP3 vers l'asset précédemment créé par une requête HTTP PUT authentifiée.

**Origine de l'idée :** jalon 3 et documentation de l'API du PAM.

**Difficultés rencontrées :** lecture d'un fichier en mode binaire, transmission des données brutes et compréhension du header `Content-Type`.

## Fonctionnalité 16 : gestion des exceptions HTTP

Extension de la gestion des exceptions aux erreurs HTTP, aux problèmes de connexion et aux timeouts. Traitement spécifique de l'erreur 507 pour inviter l'utilisateur à 
prévenir l'enseignant.

**Origine de l'idée :** cahier des charges relatif aux quatre familles d'erreurs.

**Difficultés rencontrées :** distinction entre les exceptions réseau et HTTP, récupération du code de réponse depuis une exception.

## Fonctionnalité 17 : media_status_checker

Vérification de la disponibilité du MP3 sur le PAM via une requête GET sur l'endpoint `/assets/{asset_id}/media_status`. Exploitation du booléen `available` retourné par l'API.

**Origine de l'idée :** jalon 3 et documentation de l'API du PAM.

**Difficultés rencontrées :** identification du bon endpoint, analyse des réponses JSON et résolution d'une exception `KeyError` avec l'aide de l'IA.

## Fonctionnalité 18 : vérification répétée du statut du média

Implémentation d'une boucle permettant jusqu'à trois vérifications de la disponibilité du média, espacées de cinq secondes, avant de considérer le traitement comme un échec.

**Origine de l'idée :** initiative personnelle pour anticiper un éventuel délai de disponibilité du média.

**Difficultés rencontrées :** compréhension de `range()`, de l'instruction `break` et de la structure `for/else` avec l'aide de l'IA.

## Complément à la fonctionnalité 9 : logs

Correction de la configuration de la journalisation afin de conserver les messages DEBUG dans le fichier de logs sans les afficher dans le terminal.

**Origine de l'idée :** besoin de débogage lors de l'intégration de l'API du PAM.

**Difficultés rencontrées :** compréhension de la hiérarchie entre le niveau global de journalisation et les niveaux des handlers.

# Utilisation de l'IA
