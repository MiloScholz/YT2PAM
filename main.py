from functions.ffmpeg_checker import ffmpeg_checker
from functions.xml_checker import xml_checker
from functions.xml_reader import xml_reader
from functions.is_file_unique import is_file_unique
from functions.length_checker import length_checker
from functions.audio_downloader import audio_downloader
from functions.logs import logs
from functions.pam_healthcheck import pam_healthcheck
from functions.asset_maker import asset_maker
from functions.json_config import json_config
from functions.mp3_uploader import mp3_uploader
from functions.media_status_checker import media_status_checker
from functions.history_updater import history_updater
from functions.directories_setup import directories_setup
from functions.xml_archiver import xml_archiver
from functions.rss_checker import rss_checker

import sys
import os
import time
import logging
import xml.etree.ElementTree as ET
import yt_dlp
import requests


def main() -> None:
    """Monitor XML files and RSS feeds and upload audio to the PAM."""

    # Run program from main.py root folder
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # Setup logging
    os.makedirs("logs", exist_ok=True)
    logs()

    # Load config parameters
    config = json_config()

    try:
        pam_url = config["pam"]["url"]
        pam_name = config["pam"]["author"]
        polling_interval = config["watcher"]["polling_interval"]
        xml_directory = config["watcher"]["xml_directory"]
        max_duration = config["youtube"]["max_duration"]
        rss_channels = config["rss"]["channels"]
        videos_per_channel = config["rss"]["videos_per_channel"]

    except KeyError as e:
        logging.critical(f"Missing configuration parameter: {e}")
        sys.exit(1)

    # Create required directories
    directories_setup(xml_directory)

    # Verify if ffmpeg is installed
    if not ffmpeg_checker():
        logging.critical("Please install ffmpeg.")
        sys.exit(1)

    # Assign PAM token from environment variable
    try:
        token = os.environ["PAM_TOKEN"]

    except KeyError:
        logging.critical(
            "Please define PAM access token as environment variable."
        )
        sys.exit(1)

    logging.info("Program Started")

    while True:
        songs_to_process = []

        # Continuously check for XML files
        xml_file = xml_checker(xml_directory)

        if xml_file:
            try:
                logging.info(f"File found in directory: {xml_file}")

                # Read XML file and return information
                song_details = xml_reader(f"{xml_directory}/{xml_file}")

                songs_to_process.append((song_details, xml_file))

            except ET.ParseError as e:
                logging.error(f"Invalid XML file {xml_file}: {e}")
                xml_archiver(xml_file, "failed_xml", xml_directory)

            except AttributeError as e:
                logging.error(f"Missing XML tag in {xml_file}: {e}")
                xml_archiver(xml_file, "failed_xml", xml_directory)

            except ValueError as e:
                logging.error(f"Invalid value in {xml_file}: {e}")
                xml_archiver(xml_file, "failed_xml", xml_directory)

        # Continuously check RSS feeds
        rss_songs = rss_checker(
            rss_channels,
            videos_per_channel,
            max_duration,
        )

        # Add RSS songs to the processing list
        for song_details in rss_songs:
            songs_to_process.append((song_details, None))

        # Process songs from XML files and RSS feeds
        for song_details, xml_file in songs_to_process:
            audio_path = None
            uri = song_details["uri"]
            title = song_details["title"]

            try:
                logging.debug(song_details)

                # Verify if song hasn't already been uploaded
                if is_file_unique(song_details) == 1:
                    logging.warning(
                        f"Song already uploaded to the PAM: {title}"
                    )

                    if xml_file:
                        xml_archiver(
                            xml_file,
                            "discarded_xml",
                            xml_directory,
                        )

                    continue

                # Check video length for XML songs
                # RSS songs have already been checked
                if xml_file:
                    duration = length_checker(song_details)

                    if duration > max_duration:
                        logging.warning(
                            f"{title} cannot be downloaded, "
                            f"as it exceeds the length limit "
                            f"({max_duration} seconds)."
                        )

                        xml_archiver(
                            xml_file,
                            "discarded_xml",
                            xml_directory,
                        )

                        continue

                # Verify PAM availability
                if not pam_healthcheck(pam_url):
                    logging.warning(
                        f"PAM unavailable for {title}. "
                        f"Retrying in {polling_interval} seconds."
                    )
                    break

                # Download MP3 file
                audio_path = audio_downloader(song_details)

                # Create asset
                asset_id = asset_maker(token, pam_url, pam_name, song_details)

                # Upload the MP3 file
                mp3_uploader(token, pam_url, audio_path, asset_id)

                # Verify that the media file has been uploaded
                for attempt in range(3):
                    if media_status_checker(pam_url, asset_id):
                        break

                    logging.warning(
                        f"Media unavailable for {title}. "
                        f"Attempt {attempt + 1}/3."
                    )

                    if attempt < 2:
                        logging.info("Retrying in 5 seconds.")
                        time.sleep(5)

                else:
                    logging.error(
                        f"Media unavailable after 3 attempts: {title}"
                    )

                    if xml_file:
                        xml_archiver(
                            xml_file,
                            "failed_xml",
                            xml_directory,
                        )

                    continue

                # Add the song to the uploaded_songs JSON file
                history_updater(song_details)

                # Archive the successfully processed XML file
                if xml_file:
                    xml_archiver(
                        xml_file,
                        "uploaded_xml",
                        xml_directory,
                    )

                    logging.info(f"XML file placed into archive: {xml_file}")

                logging.info(f"Successfully processed: {title}")
                logging.info("Checking for next song.")

            # Exceptions raised by the program
            except yt_dlp.utils.DownloadError as e:
                logging.error(f"Video download failed for {uri}: {e}")

                if xml_file:
                    xml_archiver(xml_file, "failed_xml", xml_directory)

            except requests.exceptions.HTTPError as e:
                if e.response is not None and e.response.status_code == 507:
                    logging.error(
                        "No space left on PAM. Please notify the teacher."
                    )

                logging.error(f"PAM HTTP error for {uri}: {e}")

                if xml_file:
                    xml_archiver(xml_file, "failed_xml", xml_directory)

            except requests.exceptions.Timeout as e:
                logging.error(f"PAM request timed out for {uri}: {e}")

                if xml_file:
                    xml_archiver(xml_file, "failed_xml", xml_directory)

            except requests.exceptions.ConnectionError as e:
                logging.error(f"Connection to PAM failed for {uri}: {e}")

                if xml_file:
                    xml_archiver(xml_file, "failed_xml", xml_directory)

            except ValueError as e:
                logging.error(f"Invalid value for {uri}: {e}")

                if xml_file:
                    xml_archiver(xml_file, "failed_xml", xml_directory)

            finally:
                # Delete temporary MP3 file
                if audio_path and os.path.isfile(audio_path):
                    try:
                        os.remove(audio_path)

                        logging.info(f"Temporary MP3 deleted: {audio_path}")

                    except OSError as e:
                        logging.error(f"Unable to delete {audio_path}: {e}")

        # Wait before checking XML files and RSS feeds again
        time.sleep(polling_interval)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n")
        logging.warning("YT2PAM stopped by user.")
