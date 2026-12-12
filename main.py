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

import sys
import os
import time
import shutil
import logging
import xml.etree.ElementTree as ET
import yt_dlp
import requests


def main():

    # Run program from main.py root folder
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # Create required directories
    directories_setup()

    # Setup logging
    logs()
                
    # Verify if ffmpeg is installed
    if ffmpeg_checker() == False :
        logging.critical("Please install ffmpeg.")
        sys.exit(1)
    else :
        pass

    # Assign PAM token from environment variable
    try :
        token = os.environ["PAM_TOKEN"]
    except KeyError :
        logging.critical("Please define PAM access token as environment variable")
        sys.exit(1)

    # Define PAM url and PAM name
    pam_url, pam_name = json_config()

    # Initialize counters
    discarded_files = 0
    uploaded_files = 0
    failed_files = 0

    logging.info("Program Started")

    
    while True :
        try :
            # Continuously check for .xml files in the drop_XML_here folder.
            xml_file = xml_checker()
            if xml_file == False :
                time.sleep(2)
                continue
            else :
                logging.info(f"File found in directory : {xml_file}")

            # Read XML file and return information
            song_details = xml_reader(rf"drop_XML_here/{xml_file}")
            logging.debug(song_details)

            # Verify if song hasn't already been uploaded
            if is_file_unique(song_details) == 1 :
                shutil.move(rf"drop_XML_here/{xml_file}", rf"xml_archive/discarded_xml/{discarded_files}_{xml_file}")
                discarded_files += 1
                logging.warning("The mp3 is already uploaded to the PAM, your xml file has been discarded.")
                time.sleep(10)
                continue
            else :
                pass

            # Check video length and if it's above the limit, discard it.
            duration = length_checker(song_details)

            if duration > 600 :
                logging.warning("This audio cannot be downloaded, as it is above the length limit (10 minutes).XML has been discarded.")
                shutil.move(rf"drop_XML_here/{xml_file}", rf"xml_archive/discarded_xml/{discarded_files}_{xml_file}")
                discarded_files += 1
                time.sleep(10)
                continue
            else :
                pass

            if not pam_healthcheck(pam_url):
                logging.warning("Retrying in 60 seconds")
                time.sleep(60)
                continue

            # Download MP3 file.
            audio_path = audio_downloader(song_details)

            # Create asset
            asset_id = asset_maker(token, pam_url, pam_name, song_details)

            # Upload the mp3 file
            mp3_uploader(token, pam_url, audio_path, asset_id)

            # Verify that the media file has been uploaded
            for attempt in range(3):
                if media_status_checker(pam_url, asset_id) == True :
                    break
                logging.warning(f"Media unavailable. Attempt {attempt + 1}/3.Retrying in 5 seconds.")
                if attempt < 2:
                    time.sleep(5)
            else:
                logging.error("Media unavailable after 3 attempts.")
                failed_files = failed(xml_file, failed_files)
                continue

            # Add the song to the upladed_songs json file.
            history_updater(song_details)

            # Delete the .mp3 file once uploaded
            os.remove(audio_path)
            logging.info("Temporary MP3 file deleted.")

            

            # Place the xml file into the uploaded_xml folder.
            shutil.move(rf"drop_XML_here/{xml_file}", rf"xml_archive/uploaded_xml/{xml_file}")
            logging.info("XML file placed into archive.")
            logging.info("Checking for next song.")
            continue



        # Exceptions raised by the program
        except ET.ParseError:
            logging.error("Invalid XML file.")
            failed_files = failed(xml_file, failed_files)
            continue

        except AttributeError:
            logging.error("Missing XML tag.")
            failed_files = failed(xml_file, failed_files)
            continue

        except yt_dlp.utils.DownloadError:
            logging.error("Video download failed.")
            failed_files = failed(xml_file, failed_files)
            continue

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 507 :
                logging.error("No space left on PAM. Please notify the teacher.")
            logging.error(f"PAM HTTP error: {e}")
            failed_files = failed(xml_file, failed_files)
            continue

        except requests.exceptions.Timeout:
            logging.error("PAM request timed out.")
            failed_files = failed(xml_file, failed_files)
            continue

        except requests.exceptions.ConnectionError:
            logging.error("Connection to PAM failed.")
            failed_files = failed(xml_file, failed_files)
            continue
            



# Define a helper function to simplify exception handling (Archive failed XML files and increment the failure counter)
def failed(xml_file, failed_files):
    shutil.move(rf"drop_XML_here/{xml_file}", rf"xml_archive/failed_xml/{failed_files}_{xml_file}")
    failed_files += 1
    return failed_files



if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n")
        logging.warning("YT2PAM stopped by user.")