# Journal de développement — YT2PAM

## Intentions initiales

J'ai choisi une architecture modulaire dans laquelle chaque fonctionnalité principale possède son propre fichier Python. Le programme principal sert à orchestrer les différentes fonctions afin de faciliter la lecture, le débogage et la maintenance du code.

Mon objectif est de réaliser l'ensemble du cahier des charges, des améliorations et des bonus, en développant le plus possible de manière autonome.

---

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

Conservation des fichiers XML dans trois dossiers selon le résultat du traitement. Utilisation initiale de compteurs pour numéroter les fichiers.

**Origine de l'idée :** initiative personnelle pour améliorer la traçabilité.

**Difficultés rencontrées :** réinitialisation des compteurs à chaque itération et risque de collisions après redémarrage, traité ultérieurement dans la fonctionnalité 25.

## Fonctionnalité 8 : portabilité des chemins

Remplacement des chemins absolus par des chemins relatifs et définition du répertoire de travail à partir de l'emplacement de `main.py`.

**Origine de l'idée :** initiative personnelle avec l'aide de l'IA.

**Difficultés rencontrées :** distinction entre le répertoire de travail courant et l'emplacement du script Python.

## Fonctionnalité 9 : logs

Centralisation de la journalisation avec `logging` et `colorlog`. Affichage coloré des messages INFO et supérieurs dans le terminal, et conservation des messages DEBUG dans un fichier de logs avec horodatage des messages.

**Origine de l'idée :** cahier des charges et initiative personnelle pour la présentation des logs.

**Difficultés rencontrées :** compréhension des handlers, des formatters et des niveaux de journalisation.

## Fonctionnalité 10 : gestion des exceptions

Intégration de blocs `try/except` dans la boucle principale pour journaliser les erreurs XML et vidéo sans interrompre le programme. Centralisation initiale de l'archivage des fichiers en échec dans une fonction `failed()`.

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

## Fonctionnalité 15 : mp3_uploader

Envoi du fichier MP3 vers l'asset précédemment créé par une requête HTTP PUT authentifiée.

**Origine de l'idée :** jalon 3 et documentation de l'API du PAM.

**Difficultés rencontrées :** lecture d'un fichier en mode binaire, transmission des données brutes et compréhension du header `Content-Type`.

## Fonctionnalité 16 : gestion des exceptions HTTP

Extension de la gestion des exceptions aux erreurs HTTP, aux problèmes de connexion et aux timeouts. Traitement spécifique de l'erreur 507 pour inviter l'utilisateur à prévenir l'enseignant.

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

## Fonctionnalité 19 : history_updater

Ajout des informations du morceau dans l'historique JSON après confirmation de sa disponibilité sur le PAM.

**Origine de l'idée :** jalon 6 du cahier des charges.

**Difficultés rencontrées :** compréhension des modes d'ouverture des fichiers, modification d'un dictionnaire et utilisation de `json.dump()`.

## Fonctionnalité 20 : nettoyage des fichiers MP3

Suppression initiale du fichier MP3 local après confirmation de son upload sur le PAM afin d'éviter l'accumulation de fichiers temporaires.

**Origine de l'idée :** cahier des charges.

**Difficultés rencontrées :** récupération et utilisation du chemin retourné par `audio_downloader()`.

## Fonctionnalité 21 : directories_setup

Création automatique des dossiers nécessaires au fonctionnement du programme lors de son démarrage.

**Origine de l'idée :** initiative personnelle pour faciliter le déploiement depuis GitHub, avec génération de code par l'IA.

**Difficultés rencontrées :** compréhension de la gestion des dossiers vides par Git et utilisation de `os.makedirs()`.

## Fonctionnalité 22 : sécurisation des données XML

Ajout de vérifications permettant de détecter les titres et URI vides avant de poursuivre le traitement. Une description vide reste autorisée.

**Origine de l'idée :** amélioration de la robustesse à la suite d'une relecture du code avec l'IA.

**Difficultés rencontrées :** distinction entre une balise absente, une valeur `None` et une chaîne de caractères vide.

## Fonctionnalité 23 : gestion des durées inconnues

Ajout d'une exception `ValueError` lorsque `yt-dlp` ne permet pas de déterminer la durée d'une vidéo.

**Origine de l'idée :** anticipation d'un cas d'erreur lors de la relecture du code avec l'IA.

**Difficultés rencontrées :** gestion des valeurs `None` et déclenchement manuel d'une exception avec `raise`.

## Fonctionnalité 24 : sécurisation de l'historique JSON

Ajout d'exceptions permettant d'interrompre proprement le programme si l'historique JSON est absent, invalide ou contient certaines clés manquantes.

**Origine de l'idée :** prévention des doublons en cas de problème avec l'historique, avec aide de l'IA.

**Difficultés rencontrées :** distinction entre `JSONDecodeError`, `FileNotFoundError` et `KeyError`.

## Fonctionnalité 25 : xml_archiver

Centralisation de l'archivage dans une fonction dédiée, vers `discarded_xml`, `failed_xml` ou `uploaded_xml`. Remplacement des compteurs par un horodatage incluant les microsecondes afin de limiter les collisions après redémarrage.

**Origine de l'idée :** initiative personnelle et suggestions de l'IA lors de la relecture du code.

**Difficultés rencontrées :** utilisation de `datetime`, simplification des appels à `shutil.move()` et résolution d'une erreur d'importation liée à un module vide.

## Fonctionnalité 26 : nettoyage systématique des MP3

Déplacement de la suppression des fichiers MP3 dans un bloc `finally` afin de permettre leur nettoyage même lorsqu'une exception survient après le téléchargement.

**Origine de l'idée :** amélioration de la robustesse proposée lors de la relecture du code avec l'IA.

**Difficultés rencontrées :** compréhension de `finally`, initialisation des variables et indentation des blocs d'exceptions.

## Fonctionnalité 27 : nettoyage et refactorisation du code

Suppression des anciens blocs de test intégrés aux modules et simplification du programme principal grâce à la mutualisation de certaines opérations.

**Origine de l'idée :** initiative personnelle pour améliorer la maintenabilité, avec génération ponctuelle de code par l'IA.

**Difficultés rencontrées :** identification des portions devenues inutiles et adaptation des appels aux fonctions.

---

# Tests de validation

Réalisation de tests manuels à partir de fichiers XML valides et volontairement invalides, générés avec l'aide de l'IA.

| Test | Résultat observé |
| --- | --- |
| XML mal formé | Erreur détectée et archivage dans `failed_xml` |
| Balise obligatoire absente | Erreur détectée et archivage dans `failed_xml` |
| URI vide | Erreur détectée et archivage dans `failed_xml` |
| Titre vide | Erreur détectée et archivage dans `failed_xml` |
| URI YouTube mal formée | Erreur vidéo détectée, poursuite du programme |
| Vidéo de plus de 10 minutes | Rejet et archivage signalés dans les logs |
| Vidéo courte valide | Téléchargement, création de l'asset, upload et disponibilité du média confirmés |
| Historique, archivage et nettoyage après succès | Opérations confirmées par les logs |
| Continuité après une exception | Programme toujours actif |
| Arrêt avec Ctrl+C | Arrêt propre sans traceback |

**Difficultés rencontrées :** erreur d'importation de `xml_archiver`, résolue avant les tests, et avertissement de `yt-dlp` concernant l'absence d'un environnement d'exécution JavaScript compatible.

**Tests restants :** persistance des doublons après redémarrage, erreurs de configuration et d'historique, indisponibilité du PAM, échec d'upload et nettoyage du MP3 en cas d'erreur, épuisement des tentatives de vérification du média et collisions de noms d'archives. Ces tests sont reportés et ne sont pas considérés comme validés.

## Bilan intermédiaire

Le scénario nominal fonctionne en conditions réelles, depuis la détection du XML jusqu'à l'upload du MP3 sur le PAM, son inscription dans l'historique et son nettoyage local. L'uniformisation des délais est reportée à l'amélioration 2 ; l'intervalle minimal de 60 secondes demandé pendant les essais reste à respecter. Les améliorations RSS et configuration complète, puis les bonus d'interface graphique et de packaging, constituent les prochaines étapes.

---

# Utilisation de l'IA

## Méthode de travail

Dans le cadre de ce projet, j'utilise ChatGPT comme assistant de développement et d'apprentissage. Mon objectif initial est de développer le programme avec le plus d'autonomie possible, tout en approfondissant mes connaissances en Python.

Je privilégie généralement les explications, les pistes de réflexion et les corrections de mon propre code plutôt que la génération directe de fonctionnalités complètes. Cependant, j'ai également sollicité la génération de portions de code et de certaines fonctions, ainsi qu'une version refactorisée du programme principal.

## Principales utilisations

- Compréhension de la syntaxe Python et du fonctionnement des bibliothèques.
- Identification et résolution des erreurs d'exécution.
- Apprentissage de la gestion des exceptions et de la journalisation.
- Compréhension des requêtes HTTP et de la communication avec une API REST.
- Génération ponctuelle de fonctions et refactorisation du programme principal.
- Relecture du dépôt GitHub et identification des faiblesses du programme.
- Génération de fichiers XML et élaboration de scénarios de test.
- Assistance à la rédaction du journal de conception.

## Regard critique sur les propositions de l'IA

Les propositions de l'IA ne sont pas systématiquement adaptées à mon projet. Certaines solutions ont été simplifiées, modifiées, reportées ou refusées afin de conserver une architecture que je maîtrise et qui correspond à mes objectifs.

- **Gestion des chemins :** l'utilisation de `pathlib` m'a été proposée. J'ai préféré conserver les chemins relatifs et utiliser `os.chdir()`, une solution que je comprends davantage à ce stade.
- **Gestion des identifiants :** l'idée initiale d'utiliser un fichier JSON pour stocker les identifiants a été abandonnée au profit d'une variable d'environnement, conformément au cahier des charges.
- **Fréquence de surveillance :** une uniformisation des délais m'a été proposée. J'ai décidé de reporter cette modification à l'amélioration portant sur la configuration JSON.
- **Communication avec le PAM :** les propositions relatives aux requêtes HTTP ont été confrontées à la documentation Swagger de l'API et testées sur le serveur. L'identification de la bonne route de vérification du média a nécessité une consultation de cette documentation.
- **Tests de validation :** les fichiers XML générés par l'IA ont été exécutés localement. Les résultats ont été examinés à partir des logs et, pour les erreurs XML, des dossiers d'archivage. Le test présenté comme celui d'une vidéo inexistante correspondait en réalité à un identifiant YouTube mal formé.
- **Refactorisation :** certaines portions de code générées par l'IA ont été intégrées directement, notamment pour centraliser l'archivage et simplifier la gestion des exceptions. Leur intégration a nécessité des corrections, notamment sur l'indentation du bloc `finally`, puis des tests.

## Limites et précautions

L'IA ne dispose pas systématiquement d'une vision complète de mon environnement de développement ni de la dernière version de mon code. Elle peut donc proposer des solutions incompatibles avec certaines parties du programme ou interpréter incorrectement un résultat.

Les tests réellement exécutés restent indispensables pour valider ses propositions. Une fonctionnalité considérée comme correcte lors d'une relecture ne peut pas être considérée comme entièrement validée sans test. Les essais sur le PAM partagé doivent rester limités afin de ne pas créer inutilement des assets.

Le token d'authentification du PAM est conservé dans une variable d'environnement et ne doit pas être communiqué à l'IA.

## Bilan personnel intermédiaire

L'utilisation de l'IA m'a permis d'accélérer mon apprentissage et de découvrir des mécanismes Python que je ne maîtrisais pas initialement, notamment les exceptions, les handlers de journalisation, les requêtes HTTP et la structure `try/except/finally`.

Elle m'a également permis d'identifier des cas d'erreur auxquels je n'avais pas pensé lors de la conception initiale.

Je souhaite néanmoins conserver la maîtrise des choix techniques et être capable d'expliquer le fonctionnement du code rendu, y compris lorsque certaines portions ont été générées par l'IA.

Ce bilan sera complété au fil des prochaines étapes du développement et synthétisé dans le `README.md`.



# Utilisation de l'intelligence artificielle

## Méthode de travail

Dans le cadre de ce projet, j'utilise ChatGPT comme assistant de développement et d'apprentissage. Mon objectif initial est de développer le programme avec le plus d'autonomie possible, tout en approfondissant mes connaissances en Python.

Je privilégie généralement les explications, les pistes de réflexion et les corrections de mon propre code plutôt que la génération directe de fonctionnalités complètes. Cependant, j'ai également sollicité la génération de portions de code pour certaines fonctionnalités ou opérations de refactorisation.

## Principales utilisations

- Compréhension de la syntaxe Python et du fonctionnement des bibliothèques.
- Identification et résolution des erreurs d'exécution.
- Apprentissage de la gestion des exceptions et de la journalisation.
- Compréhension des requêtes HTTP et de la communication avec une API REST.
- Génération ponctuelle de fonctions et refactorisation du programme principal.
- Relecture du dépôt GitHub et identification des faiblesses du programme.
- Génération de fichiers XML et élaboration de scénarios de test.
- Assistance à la rédaction du journal de conception.

## Regard critique sur les propositions de l'IA

Les propositions de l'IA ne sont pas systématiquement adaptées à mon projet. Certaines solutions ont été simplifiées, modifiées, reportées ou refusées afin de conserver une architecture que je maîtrise et qui correspond à mes objectifs.

Quelques exemples :

- **Gestion des chemins :** l'utilisation de `pathlib` m'a été proposée. J'ai préféré conserver les chemins relatifs et utiliser `os.chdir()`, une solution que je comprends davantage à ce stade.
- **Gestion des identifiants :** l'idée initiale d'utiliser un fichier JSON pour stocker les identifiants a été abandonnée au profit d'une variable d'environnement, conformément au cahier des charges.
- **Fréquence de surveillance :** une uniformisation des délais m'a été proposée. J'ai décidé de reporter cette modification à l'amélioration portant sur la configuration JSON.
- **Communication avec le PAM :** les propositions relatives aux requêtes HTTP ont été confrontées à la documentation Swagger de l'API et testées sur le serveur.
- **Tests de validation :** les fichiers XML générés par l'IA ont été exécutés localement. Leurs résultats ont été vérifiés à partir des logs et des dossiers d'archivage. Le test présenté comme celui d'une vidéo inexistante correspondait en réalité à un identifiant YouTube mal formé.
- **Refactorisation :** certaines portions de code générées par l'IA ont été intégrées directement, notamment pour centraliser l'archivage et simplifier la gestion des exceptions. Leur intégration a nécessité des corrections et des tests.

## Limites et précautions

L'IA ne dispose pas systématiquement d'une vision complète de mon environnement de développement ni de la dernière version de mon code. Elle peut donc proposer des solutions incompatibles avec certaines parties du programme ou interpréter incorrectement un résultat.

Les tests réellement exécutés restent indispensables pour valider ses propositions. Une fonctionnalité considérée comme correcte lors d'une relecture ne peut pas être considérée comme entièrement validée sans test.

Le token d'authentification du PAM est conservé dans une variable d'environnement et n'est pas communiqué à l'IA.

## Bilan personnel intermédiaire

L'utilisation de l'IA m'a permis d'accélérer mon apprentissage et de découvrir des mécanismes Python que je ne maîtrisais pas initialement, notamment les handlers de journalisation.

Elle m'a également permis d'identifier des cas d'erreur auxquels je n'avais pas pensé lors de la conception initiale.

Je souhaite néanmoins conserver la maîtrise des choix techniques et être capable d'expliquer le fonctionnement du code rendu, y compris lorsque certaines portions ont été générées par l'IA.





# Choix de ne pas utiliser les docstrings

Bien que les docstrings soient recommandées dans les conventions de développement Python et demandées dans la grille d'évaluation, j'ai choisi de ne pas les intégrer à mon projet.

Je préfère utiliser des noms de fonctions explicites et des commentaires ciblés pour expliquer les différentes étapes du programme. Dans le cadre de ce projet, je considère que les docstrings alourdissent la lecture du code sans m'apporter suffisamment d'informations supplémentaires.

Ce choix est volontaire et assumé, même s'il peut entraîner une perte de points sur le critère de qualité du code.