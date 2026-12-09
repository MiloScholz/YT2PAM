from functions.ffmpeg_checker import ffmpeg_checker
from functions.xml_checker import xml_checker
from functions.xml_reader import xml_reader
from functions.is_file_unique import is_file_unique
import sys
import os
import time
import yt_dlp
import shutil


def main():
            
    # Verify if ffmpeg is installed
    if ffmpeg_checker() == False :
        sys.exit("Error : Please install ffmpeg.")
    else :
        pass

    # Assign PAM token from environment variable
    try :
        token = os.environ["PAM_TOKEN"]
    except KeyError :
        print("Error : Please define PAM access token as environment variable")


    # Continuously check for .xml files in the drop_XML_here folder.
    while True :
        xml_file = xml_checker()

        if xml_file == False :
            time.sleep(10)
            continue

        else :
            print(f"File found in directory : {xml_file}")

        # Read XML file and return information
        song_details = xml_reader(rf"C:\Users\milo.scholz\python\YT2PAM\drop_XML_here\{xml_file}")
        print(song_details)

        # Verify if song hasn't already been uploaded
        if is_file_unique(song_details) == 1 :
            shutil.move(rf"C:\Users\milo.scholz\python\YT2PAM\drop_XML_here\{xml_file}", r"C:\Users\milo.scholz\python\YT2PAM\discarded_xml")
            print("Le mp3 est déjà uploadé sur le PAM. Le fichier xml à été mis de côté.")
            time.sleep(20)

        else :
            pass





main()