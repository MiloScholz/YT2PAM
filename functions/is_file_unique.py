import json
import sys
import logging

def is_file_unique(song_details):

import json
import sys
import logging


def is_file_unique(song_details):

    try:
        with open("config_files/uploaded_songs.json", "r", encoding="utf-8") as file:
            song_library = json.load(file)

        for song in song_library["songs"]:
            if song["uri"] == song_details["uri"]:
                return 1

        return 0

    except json.JSONDecodeError as e:
        logging.critical(f"Invalid song history JSON: {e}")
        sys.exit(1)

    except FileNotFoundError:
        logging.critical("Song history file not found.")
        sys.exit(1)

    except KeyError as e:
        logging.critical(f"Missing key in song history or song details: {e}")
        sys.exit(1)
