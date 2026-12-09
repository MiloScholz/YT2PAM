import json
import sys

def is_file_unique(song_details):

    double = False

    try :
        with open(r"C:\Users\milo.scholz\python\YT2PAM\functions\uploaded_songs.json", "r") as file:
            song_library = json.load(file)
        for song in song_library["songs"]:
            if song["uri"] == song_details["uri"] :
                double = True
            else :
                pass

        if double == True :
            return 1
        else :
            return 0

    except json.JSONDecodeError:
        sys.exit("Couldn't verify if file is unique : is_file_unique.json - Invalid data structure")

if __name__ == "__main__" :
    print(is_file_unique())