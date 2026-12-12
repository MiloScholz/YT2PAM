import json
import logging

def history_updater(song_details):
    with open(r"config_files/uploaded_songs.json", "r") as file:
        song_update = json.load(file)

    song_add = {
        "name": song_details["title"],
        "uri": song_details["uri"]
    }

    song_update["songs"].append(song_add)

    with open("config_files/uploaded_songs.json", "w") as file:
        json.dump(song_update, file, indent=4)

    logging.info("Song added to history.")

