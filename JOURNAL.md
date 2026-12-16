# Journal de développement — YT2PAM

## Intentions initiales

J'ai choisi une architecture modulaire dans laquelle chaque fonctionnalité principale possède son propre fichier Python. Le programme principal sert à orchestrer les différentes fonctions afin de faciliter la lecture, le débogage et la maintenance du code.

Mon objectif initial était de réaliser l'ensemble du cahier des charges, des améliorations et des bonus, en développant le plus possible de manière autonome.

### Fonctions prévues

Reconstitution rétrospective des intentions initiales à partir du développement réalisé.
- Surveiller un dossier XML, extraire les métadonnées et contrôler la durée et les doublons.
- Télécharger et convertir l'audio, créer un asset sur le PAM, envoyer le MP3 et vérifier sa disponibilité.
- Conserver un historique JSON, archiver les XML et journaliser les erreurs.

### Que peut-il mal se passer ?

- Un XML peut être mal formé ou ne pas contenir les balises attendues ; une vidéo peut être inaccessible ou trop longue.
- Le PAM peut être indisponible ou refuser une requête ; le token ou la configuration peuvent être absents.
- Un historique invalide peut empêcher la détection fiable des doublons.

## Implémentations

### Préparation de l'environnement — Jalon 0

Création de l'environnement virtuel, initialisation du dépôt Git et publication sur GitHub.

Origine de l'idée : jalon 0 et bonus Git.

Difficultés rencontrées : activation du venv sous PowerShell, configuration de Git et distinction entre commit et push.

### Fonctionnalité 1 : xml_checker

Détection des fichiers XML dans le dossier drop_XML_here et retour du nom du fichier détecté. Surveillance continue depuis le programme principal.

Origine de l'idée : besoin fonctionnel et jalon 6.

Difficultés rencontrées : gestion de la boucle, du temps d'attente et compréhension de continue, break et pass.

### Fonctionnalité 2 : ffmpeg_checker

Vérification de la disponibilité de FFmpeg avec shutil.which(). Retourne un booléen permettant d'interrompre le programme si FFmpeg est absent.

Origine de l'idée : initiative personnelle pour vérifier les prérequis.

Difficultés rencontrées : compréhension du PATH, de None et des valeurs de retour booléennes.

### Fonctionnalité 3 : xml_reader

Lecture du fichier XML avec xml.etree.ElementTree et retour d'un dictionnaire song_details contenant le titre, la description et l'URI.

Origine de l'idée : jalon 1.

Difficultés rencontrées : extraction du contenu des balises XML, transmission des arguments et récupération des valeurs de retour.

### Fonctionnalité 4 : is_file_unique

Comparaison de l'URI du morceau avec l'historique JSON. En cas de doublon, le fichier XML est archivé et le programme reprend sa surveillance.

Origine de l'idée : jalon 6 et initiative personnelle pour l'archivage.

Difficultés rencontrées : syntaxe JSON, parcours des données et mauvais placement du return, interrompant prématurément la comparaison.

### Fonctionnalité 5 : length_checker

Récupération de la durée de la vidéo avec yt-dlp, sans téléchargement. Les fichiers XML correspondant à des vidéos de plus de 10 minutes sont écartés.

Origine de l'idée : jalon 4 et initiative personnelle pour l'archivage.

Difficultés rencontrées : utilisation de extract_info() et extraction de la durée depuis les métadonnées.

### Fonctionnalité 6 : audio_downloader

Téléchargement de l'audio avec yt-dlp et conversion en MP3 avec FFmpeg. J'ai choisi cette bibliothèque pour son intégration à Python et l'automatisation du post-traitement.

Origine de l'idée : jalon 4 et documentation.

Difficultés rencontrées : configuration de yt-dlp, récupération de l'identifiant YouTube et construction du chemin du MP3 temporaire.

### Fonctionnalité 7 : archivage des fichiers XML

Conservation des fichiers XML dans trois dossiers selon le résultat du traitement. Utilisation initiale de compteurs pour numéroter les fichiers.

Origine de l'idée : initiative personnelle pour améliorer la traçabilité.

Difficultés rencontrées : réinitialisation des compteurs à chaque itération et risque de collisions après redémarrage, traité ultérieurement dans la fonctionnalité 25.

### Fonctionnalité 8 : portabilité des chemins

Remplacement des chemins absolus par des chemins relatifs et définition du répertoire de travail à partir de l'emplacement de main.py.

Origine de l'idée : initiative personnelle avec l'aide de l'IA.

Difficultés rencontrées : distinction entre le répertoire de travail courant et l'emplacement du script Python.

### Fonctionnalité 9 : logs

Centralisation de la journalisation avec logging et colorlog. Affichage coloré des messages INFO et supérieurs dans le terminal, et conservation des messages DEBUG dans un fichier de logs avec horodatage des messages.

Origine de l'idée : cahier des charges et initiative personnelle pour la présentation des logs.

Difficultés rencontrées : compréhension des handlers, des formatters et des niveaux de journalisation.

### Fonctionnalité 10 : gestion des exceptions

Intégration de blocs try/except dans la boucle principale pour journaliser les erreurs XML et vidéo sans interrompre le programme. Centralisation initiale de l'archivage des fichiers en échec dans une fonction failed().

Origine de l'idée : cahier des charges.

Difficultés rencontrées : placement des blocs try/except, transmission des arguments, portée des variables locales et incrémentation des compteurs.

### Fonctionnalité 11 : arrêt propre du programme

Interception de KeyboardInterrupt pour permettre l'arrêt du programme avec Ctrl+C sans afficher de traceback, tout en journalisant l'événement.

Origine de l'idée : initiative personnelle pour améliorer l'expérience utilisateur.

Difficultés rencontrées : identification de l'exception et placement du bloc try/except.

### Amélioration 3 : sécurisation du token PAM

Anticipation de l'amélioration 3 en récupérant directement le token depuis la variable d'environnement PAM_TOKEN. Le programme s'arrête si celle-ci est absente.

Origine de l'idée : amélioration 3 du cahier des charges, anticipée pour éviter le stockage d'un secret dans le projet.

Difficultés rencontrées : définition et suppression des variables d'environnement sous PowerShell, récupération avec os.environ et gestion de KeyError.

### Fonctionnalité 12 : pam_healthcheck

Vérification de la disponibilité du PAM par une requête HTTP GET avant le téléchargement du MP3. En cas d'indisponibilité, le programme attend avant une nouvelle tentative, selon l'intervalle de surveillance configuré.

Origine de l'idée : initiative personnelle pour améliorer la robustesse du programme.

Difficultés rencontrées : découverte de requests, gestion des erreurs réseau et des timeouts.

### Fonctionnalité 13 : asset_maker

Création d'un asset sur le PAM par une requête HTTP POST authentifiée, transmission des métadonnées au format JSON et récupération de l'identifiant unique de l'asset.

Origine de l'idée : jalon 2 et documentation de l'API du PAM.

Difficultés rencontrées : construction des headers, authentification Bearer et compréhension de raise_for_status().

### Fonctionnalité 14 : json_config

Création d'une fonction dédiée à la lecture du fichier de configuration JSON, permettant initialement de récupérer l'URL du PAM et le nom de l'auteur.

Origine de l'idée : amélioration 2 et volonté de conserver une architecture modulaire.

Difficultés rencontrées : accès aux dictionnaires imbriqués, retour de plusieurs variables et gestion des exceptions liées à la configuration.

### Fonctionnalité 15 : mp3_uploader

Envoi du fichier MP3 vers l'asset précédemment créé par une requête HTTP PUT authentifiée.

Origine de l'idée : jalon 3 et documentation de l'API du PAM.

Difficultés rencontrées : lecture d'un fichier en mode binaire, transmission des données brutes et compréhension du header Content-Type.

### Fonctionnalité 16 : gestion des exceptions HTTP

Extension de la gestion des exceptions aux erreurs HTTP, aux problèmes de connexion et aux timeouts. Traitement spécifique de l'erreur 507 pour inviter l'utilisateur à prévenir l'enseignant.

Origine de l'idée : cahier des charges relatif aux quatre familles d'erreurs.

Difficultés rencontrées : distinction entre les exceptions réseau et HTTP, récupération du code de réponse depuis une exception.

### Fonctionnalité 17 : media_status_checker

Vérification de la disponibilité du MP3 sur le PAM via une requête GET sur l'endpoint /assets/{asset_id}/media_status. Exploitation du booléen available retourné par l'API.

Origine de l'idée : jalon 3 et documentation de l'API du PAM.

Difficultés rencontrées : identification du bon endpoint, analyse des réponses JSON et résolution d'une exception KeyError avec l'aide de l'IA.

### Fonctionnalité 18 : vérification répétée du statut du média

Implémentation d'une boucle permettant jusqu'à trois vérifications de la disponibilité du média, espacées de cinq secondes, avant de considérer le traitement comme un échec.

Origine de l'idée : initiative personnelle pour anticiper un éventuel délai de disponibilité du média.

Difficultés rencontrées : compréhension de range(), de l'instruction break et de la structure for/else.

### Complément à la fonctionnalité 9 : logs

Correction de la configuration de la journalisation afin de conserver les messages DEBUG dans le fichier de logs sans les afficher dans le terminal.

Origine de l'idée : besoin de débogage lors de l'intégration de l'API du PAM.

Difficultés rencontrées : compréhension de la hiérarchie entre le niveau global de journalisation et les niveaux des handlers.

### Fonctionnalité 19 : history_updater

Ajout des informations du morceau dans l'historique JSON après confirmation de sa disponibilité sur le PAM.

Origine de l'idée : jalon 6 du cahier des charges.

Difficultés rencontrées : compréhension des modes d'ouverture des fichiers, modification d'un dictionnaire et utilisation de json.dump().

### Fonctionnalité 20 : nettoyage des fichiers MP3

Suppression initiale du fichier MP3 local après confirmation de son upload sur le PAM afin d'éviter l'accumulation de fichiers temporaires.

Origine de l'idée : cahier des charges.

Difficultés rencontrées : récupération et utilisation du chemin retourné par audio_downloader().

### Fonctionnalité 21 : directories_setup

Création automatique des dossiers nécessaires au fonctionnement du programme lors de son démarrage.

Origine de l'idée : initiative personnelle pour faciliter le déploiement depuis GitHub.

Difficultés rencontrées : compréhension de la gestion des dossiers vides par Git et utilisation de os.makedirs().

### Fonctionnalité 22 : sécurisation des données XML

Ajout de vérifications permettant de détecter les titres et URI vides avant de poursuivre le traitement. Une description vide reste autorisée.

Origine de l'idée : amélioration de la robustesse à la suite d'une relecture du code.

Difficultés rencontrées : distinction entre une balise absente, une valeur None et une chaîne de caractères vide.

### Fonctionnalité 23 : gestion des durées inconnues

Ajout d'une exception ValueError lorsque yt-dlp ne permet pas de déterminer la durée d'une vidéo.

Origine de l'idée : anticipation d'un cas d'erreur lors de la relecture du code avec l'IA.

Difficultés rencontrées : gestion des valeurs None et déclenchement manuel d'une exception avec raise.

### Fonctionnalité 24 : sécurisation de l'historique JSON

Ajout d'exceptions permettant d'interrompre proprement le programme si l'historique JSON est absent, invalide ou contient certaines clés manquantes.

Origine de l'idée : prévention des doublons en cas de problème avec l'historique, avec aide de l'IA.

Difficultés rencontrées : distinction entre JSONDecodeError, FileNotFoundError et KeyError.

### Fonctionnalité 25 : xml_archiver

Centralisation de l'archivage dans une fonction dédiée, vers discarded_xml, failed_xml ou uploaded_xml. Remplacement des compteurs par un horodatage incluant les microsecondes afin de limiter les collisions après redémarrage.

Origine de l'idée : initiative personnelle.

Difficultés rencontrées : utilisation de datetime, simplification des appels à shutil.move() et résolution d'une erreur d'importation liée à un module vide.

### Fonctionnalité 26 : nettoyage systématique des MP3

Déplacement de la suppression des fichiers MP3 dans un bloc finally afin de permettre leur nettoyage même lorsqu'une exception survient après le téléchargement.

Origine de l'idée : amélioration de la robustesse proposée lors de la relecture du code avec l'IA.

Difficultés rencontrées : compréhension de finally, initialisation des variables et indentation des blocs d'exceptions.

### Fonctionnalité 27 : nettoyage et refactorisation du code

Suppression des anciens blocs de test intégrés aux modules et simplification du programme principal grâce à la mutualisation de certaines opérations.

Origine de l'idée : initiative personnelle pour améliorer la maintenabilité, avec génération ponctuelle de code par l'IA.

Difficultés rencontrées : identification des portions devenues inutiles et adaptation des appels aux fonctions.

### Fonctionnalité 28 : configuration JSON complète — Amélioration 2

Extension de json_config() pour retourner la configuration complète : URL et auteur du PAM, intervalle de surveillance, dossier XML, durée maximale, chaînes RSS et nombre de vidéos par chaîne. Les paramètres sont lus dans main.py et transmis aux fonctions concernées.

Origine de l'idée : amélioration 2 du cahier des charges.

Difficultés rencontrées : adaptation des signatures de fonctions, notamment xml_checker, directories_setup et xml_archiver. Une virgule manquante dans le JSON a provoqué une erreur de décodage, correctement journalisée avant l'arrêt du programme.

### Fonctionnalité 29 : rss_reader — Amélioration 1

Lecture des flux RSS YouTube à partir des identifiants de chaînes configurés. Utilisation de feedparser pour extraire le titre, la description et l'URI des dernières vidéos dans le même format que xml_reader().

Origine de l'idée : amélioration 1 du cahier des charges, avec une assistance IA.

Difficultés rencontrées : identification de l'URL des flux, extraction des métadonnées et gestion des erreurs HTTP. J'ai intégré une requête requests.get() avec timeout avant le parsing afin de mieux contrôler les erreurs réseau. Une chaîne invalide retourne une liste vide et ne bloque pas la surveillance XML.

### Fonctionnalité 30 : rss_checker

Parcours des chaînes configurées, contrôle des doublons à partir de l'historique existant et vérification de la durée des vidéos. Les vidéos admissibles sont retournées sous forme de liste.

Origine de l'idée : intégration de l'amélioration RSS dans l'architecture modulaire existante.

Difficultés rencontrées : réutilisation des fonctions existantes et gestion des erreurs vidéo.

### Fonctionnalité 31 : intégration XML et RSS

Adaptation du programme principal avec une assistance IA pour mutualiser le traitement des deux sources. Chaque élément associe les métadonnées à un nom de fichier XML ou à None pour une vidéo RSS. L'archivage ne concerne que les XML. Une seconde vérification des doublons avant le traitement évite notamment de traiter deux fois une URI présente dans les deux sources.

Origine de l'idée : volonté de conserver un seul pipeline de traitement.

Difficultés rencontrées : adaptation des appels aux fonctions, des blocs d'exceptions et du nettoyage. J'ai préféré conserver le pipeline dans main.py plutôt que créer une fonction supplémentaire process_song(). Une modification non sauvegardée de xml_archiver() a provoqué un TypeError pendant un test ; après sauvegarde, le programme a repris normalement.

### Fonctionnalité 32 : qualité du code et dépendances

Configuration de Ruff dans ruff.toml avec une longueur maximale de 79 caractères et les règles E4, E7, E9, F et E501. Correction des erreurs signalées, puis vérification du formatage. Séparation des dépendances d'exécution dans requirements.txt et de Ruff dans requirements-dev.txt.

Origine de l'idée : grille d'évaluation et volonté de faciliter l'installation.

Difficultés rencontrées : sélection des règles Ruff, lignes trop longues et anciens blocs de test. Les vérifications Ruff finales ont réussi sous Windows et Ubuntu : les 21 fichiers Python sont correctement formatés. Les essais sur le poste professionnel ont signalé l’absence de runtime JavaScript compatible.

### Fonctionnalité 33 : documentation et publication

Rédaction du README et du guide INSTALL avec une assistance IA. Documentation des paramètres, du token, des dépendances, de l'arborescence et des procédures Windows, Linux et macOS. Préparation des exclusions Git pour les fichiers temporaires et caches. Le bilan critique de l’IA a été intégré au README. Ruff reste réservé au développement.

Origine de l'idée : critères de documentation et bonus Git/GitHub.

Difficultés rencontrées : distinguer les procédures proposées des installations réellement testées.

## Tests de validation

Réalisation de tests manuels à partir de fichiers XML valides et volontairement invalides, générés avec l'aide de l'IA.

| Test | Résultat observé |
|---|---|
| XML mal formé | Erreur détectée et archivage dans failed_xml |
| Balise obligatoire absente | Erreur détectée et archivage dans failed_xml |
| URI vide | Erreur détectée et archivage dans failed_xml |
| Titre vide | Erreur détectée et archivage dans failed_xml |
| URI YouTube mal formée | Erreur vidéo détectée, poursuite du programme |
| Vidéo de plus de 10 minutes | Rejet et archivage signalés dans les logs |
| Vidéo courte valide | Téléchargement, création de l'asset, upload et disponibilité du média confirmés |
| Historique, archivage et nettoyage après succès | Opérations confirmées par les logs |
| Continuité après une exception | Programme toujours actif |
| Arrêt avec Ctrl+C | Arrêt propre sans traceback |


Difficultés rencontrées : erreur d'importation de xml_archiver, résolue avant les tests, et avertissement de yt-dlp concernant l'absence d'un environnement d'exécution JavaScript compatible.

## Tests complémentaires après intégration du RSS

| Test | Résultat observé |
|---|---|
| Configuration JSON invalide | Erreur critique de décodage et arrêt sans traceback |
| Identifiant de chaîne RSS invalide | Erreur HTTP 404 journalisée, programme toujours actif |
| XML malformé pendant une erreur RSS | Erreur XML détectée ; premier essai interrompu par une signature non sauvegardée, second essai sans traceback |
| Doublon après redémarrage | Vidéo « Me at the zoo » reconnue dans l'historique, aucun nouvel upload lancé |
| Flux RSS valide, une vidéo configurée | Une vidéo récupérée, contrôlée et déclarée admissible |
| Connexion PAM depuis le réseau professionnel | Échec journalisé et nouvelle tentative annoncée après 60 secondes |
| Ruff | Vérifications finales réussies sous Windows et Ubuntu |


Le test RSS a également produit des avertissements liés à l'absence de runtime JavaScript et à la vérification d'un certificat SSL. Le PAM était annoncé disponible ; une inspection TLS sur le réseau professionnel est une hypothèse, non une cause confirmée.


## Validation finale sous Windows — 16 décembre 2026

J'ai testé le pipeline RSS complet avec une première vidéo, puis trois chaînes YouTube configurées avec une vidéo par chaîne. Après validation de ces premiers traitements, j'ai porté le nombre de vidéos surveillées à trois par chaîne.

| Test | Résultat observé |
|---|---|
| Flux RSS valide | Téléchargement, création de l'asset, upload et disponibilité du média confirmés |
| Trois chaînes, une vidéo par chaîne | Trois vidéos traitées avec succès après plusieurs cycles |
| Trois chaînes, trois vidéos par chaîne | Six nouvelles vidéos détectées après redémarrage ; les trois précédentes ne sont pas retraitées |
| Erreurs temporaires HTTP 403 | Deux téléchargements initialement en échec ont finalement réussi lors des cycles suivants |
| Historique et nettoyage | Ajout des vidéos traitées à l'historique et suppression des MP3 temporaires confirmés par les logs des traitements réussis |
| Ruff | Aucune erreur de linting ; 21 fichiers correctement formatés |

Origine de l'idée : validation de l'amélioration RSS et de la persistance de l'historique (jalon 6).

Difficultés rencontrées : refus temporaires de YouTube et demandes de vérification anti-robot. J'ai conservé le fonctionnement existant : les vidéos RSS non traitées avec succès restent susceptibles d'être récupérées lors des cycles suivants. J'ai également déplacé le message indiquant le nombre de vidéos trouvées par chaîne du niveau INFO vers DEBUG afin de limiter les répétitions dans le terminal.

## Préparation du dépôt GitHub

J'ai retiré du suivi Git les caches Python et le fichier de logs, puis vérifié les exclusions définies dans `.gitignore`. J'ai préparé la configuration de distribution et remis l'historique à son état initial, sans inclure les données de mes essais.

Origine de l'idée : bonus Git/GitHub et préparation du déploiement sur un autre système.

Difficultés rencontrées : ajouter un fichier à `.gitignore` ne suffit pas lorsqu'il est déjà suivi par Git. J'ai utilisé `git rm --cached` pour retirer les fichiers concernés de l'index sans les supprimer localement.

## Recette de déploiement sous Ubuntu — 16 décembre 2026

J'ai cloné le dépôt GitHub dans une machine virtuelle Ubuntu 24.04.2 LTS existante et créé un nouvel environnement virtuel Python. L'objectif était de vérifier que le projet pouvait être installé et exécuté indépendamment de mon environnement de développement Windows.

### Difficultés et corrections

- **Dépendances :** le fichier `requirements.txt` publié était initialement vide. Après correction, j'ai pu installer les bibliothèques nécessaires. La dépendance `yt-dlp[default]` a ensuite été retenue pour inclure les composants standards de yt-dlp sans rendre Deno obligatoire.
- **Archivage :** le premier traitement XML a réussi jusqu'à l'upload et à la mise à jour de l'historique, mais l'archivage a échoué. `directories_setup()` créait `processed_xml` alors que le programme utilisait `uploaded_xml`. J'ai corrigé le nom du dossier, publié la modification et récupéré la nouvelle version sur Ubuntu. Au redémarrage, la vidéo a été reconnue comme doublon et son XML a été archivé dans `discarded_xml`. Un nouvel essai a ensuite confirmé l'archivage dans `uploaded_xml` après un traitement réussi.
- **Challenges JavaScript :** malgré la présence de Deno, yt-dlp signalait des échecs de résolution. La vérification des dépendances a montré que `yt-dlp-ejs` était absent. L'installation de `yt-dlp[default,deno]` a permis de résoudre les challenges lors d'un test indépendant avec `--simulate --verbose`, sans modifier le code Python. J'ai décidé de conserver Deno comme dépendance facultative et de documenter son installation.

Origine de l'idée : initiative personnelle pour vérifier la portabilité du projet, avec une assistance IA pour le diagnostic des erreurs et les commandes de vérification.

### Résultats des tests Ubuntu

Environnement : Ubuntu 24.04.2 LTS, Python 3.12.3, FFmpeg 6.1.1, yt-dlp 2026.12.6, Deno 2.9.9 et yt-dlp-ejs 0.9.0.

| Test | Résultat observé |
|---|---|
| Installation depuis GitHub et création du venv | Réussies après correction des dépendances |
| Création automatique des dossiers | Confirmée après correction du dossier uploaded_xml |
| Persistance de l'historique après redémarrage | Doublon détecté et XML archivé dans discarded_xml |
| Résolution des challenges JavaScript | Confirmée par le test yt-dlp en mode simulation |
| Nouveau XML valide | Téléchargement, conversion MP3, création de l'asset, upload et disponibilité du média confirmés |
| Archivage après succès | XML archivé sans erreur |
| Flux RSS valide | Une vidéo détectée et traitée avec succès |
| Historique et nettoyage | Mise à jour de l'historique et suppression des MP3 confirmées pour les traitements réussis |
| Ruff 0.17.7 | Aucune erreur de linting ; 21 fichiers correctement formatés |

## Finalisation de la documentation

J'ai actualisé le README et le guide INSTALL avec les résultats des tests Windows et Ubuntu, les instructions d'installation des dépendances, la configuration du token et l'installation facultative de Deno. J'ai conservé les instructions macOS en précisant que cette plateforme n'a pas été testée.

Origine de l'idée : critères de documentation et résultats de la recette Linux, avec une assistance IA pour la rédaction.

Difficultés rencontrées : distinguer les procédures proposées des scénarios effectivement validés et conserver une documentation cohérente avec les dépendances distribuées.

## Bilan final

Les pipelines XML et RSS ont été validés en conditions réelles sous Windows et Ubuntu 24.04. La persistance de l'historique après redémarrage a été vérifiée sur les deux systèmes. Les trois améliorations sont intégrées au code. L'intervalle de surveillance est configurable ; les derniers essais utilisent 60 secondes. Les vérifications Ruff finales ont réussi sur les deux plateformes.

J'ai décidé de ne pas réaliser les bonus d'interface graphique et de packaging pip afin de privilégier les fonctionnalités demandées, les tests et la documentation. Le bonus Git/GitHub est conservé.

## Utilisation de l'IA

J'ai développé le programme initial en autonomie dans VS Code, sans utiliser d'assistant IA intégré à l'IDE, tel que Codex. L'assistance IA concernant le code s'est limitée à sa correction et à son nettoyage, à l'intégration du RSS et à la préparation des tests de vérification. Les tests ont été exécutés manuellement.

### Regard critique

- J'ai retenu la proposition d'utiliser un bloc `finally` pour supprimer les MP3 temporaires. La suppression après un upload réussi a été vérifiée.
- J'ai préféré conserver `os.chdir()` plutôt que d'utiliser `pathlib`, et garder le traitement XML et RSS dans `main.py` plutôt que créer une fonction supplémentaire.

Les propositions de l'IA doivent être vérifiées par des tests. Le token PAM ne doit pas lui être communiqué.

## Choix de ne pas utiliser les annotations de types ni les docstrings

J'ai choisi de ne pas intégrer ces éléments au projet. Je préfère conserver des noms de fonctions explicites et des commentaires ciblés, ainsi qu'une syntaxe que je maîtrise.

L'assistant IA m'a proposé à plusieurs reprises d'ajouter des annotations de types et des docstrings. J'ai refusé ces propositions afin de conserver le style de code que je souhaite utiliser pour ce projet. Ce choix ne signifie pas que ces conventions sont inutiles dans un contexte professionnel, seulement qu'elles ne correspondent pas à ce que je souhaite utiliser dans ce projet.
