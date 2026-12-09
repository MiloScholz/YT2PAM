from functions.ffmpeg_checker import ffmpeg_checker
from functions.xml_checker import xml_checker
from functions.xml_reader import xml_reader
from functions.is_file_unique import is_file_unique
from functions.length_checker import length_checker
import sys
import os
import time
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
    discarded_files = 0
    
    while True :
        xml_file = xml_checker()

        if xml_file == False :
            time.sleep(2)
            continue

        else :
            print(f"File found in directory : {xml_file}")

        # Read XML file and return information
        song_details = xml_reader(rf"C:\Users\milo.scholz\python\YT2PAM\drop_XML_here\{xml_file}")
        print(song_details)

        # Verify if song hasn't already been uploaded
        if is_file_unique(song_details) == 1 :
            shutil.move(rf"C:\Users\milo.scholz\python\YT2PAM\drop_XML_here\{xml_file}", rf"C:\Users\milo.scholz\python\YT2PAM\discarded_xml\{discarded_files}_{xml_file}")
            discarded_files += 1
            print("Le mp3 est déjà uploadé sur le PAM. Le fichier xml à été mis de côté.")
            time.sleep(20)

        else :
            pass

        # Check video length
        duration = length_checker(song_details)

        #Download MP3



if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nYT2PAM stopped by user.")