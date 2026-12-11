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

________________________________________________________________________________________________________________________________________________________________

# Utilisation de l'IA
