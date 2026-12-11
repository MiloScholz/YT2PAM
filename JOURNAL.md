# Journal de développement

### Intentions

Code modulaire, chaque fonction à son propre fichier python, le programe principal ne sert qu'à appeler les autres programmes.
Permet de débugguer facilement.

# Implémentations : 

Avant tout j'ai créé l'environnement virtuel et créé le versioning avec git (puis publié sur github).

J'ai aussi ajouté des fonctionnalités : la vérification préalable de la présence de ffmpeg et la présence d'un token en tant que variable d'environnement.

## Fonctionnalité 1 : xml_checker
    Lecture continuelle du dossier drop_XML_here.
    Détection de l'apparition d'un fichier XML et return du nom de ce fichier.

    Origine de l'idée : précisé dans le besoin.

## Fonctionalité 2 : ffmpeg_checker
    Lecture de la présence d'ffmpeg sur la machine.
    Si ffmpeg est absent, retourne False, sinon retourne True.

    Origine de l'idée : moi, si le programme ne fonctionne pas sans ffmpeg, il faut vérifier en amont si on l'a.

## Fonctionnalité 3 : xml_reader
    Lit le contenu du fichier xml et retourne un dictionnaire Song_details avec title, description et uri.

    Origine de l'idée : Jalon 1

## Fonctionnalité 4 : is_file_unique
    Vérifie si l'uri de la chanson qui s'apprête à être téléchargée n'est pas déjà uploadé.
    Si c'est un doublon, le ficher xml est supprimé et l'utilisateur est informé.
    On retourne ensuite à l'analyse du dossier après un petit temps mort.

    Origine de l'idée : Jalon 6.

## Fonctionnalité 5 : length_checker
    Vérifie la durée de l'audio qui s'apprête à être téléchargé.
    Si celui-ci est strictement supérieur à 10 minutes, son xml sera mis de côté.

    Origine de l'idée : Jalon 4, mais la partie déplacer.

## Fonctionnalité 6 : audio_downloader
    Télécharge l'audio et le convertit en mp3 avec ffmpeg dont nous avons au préalable vérifié la présence.




# Utilisation de l'IA :




