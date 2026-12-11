from functions.ffmpeg_checker import ffmpeg_checker
from functions.xml_checker import xml_checker
from functions.xml_reader import xml_reader
from functions.is_file_unique import is_file_unique
from functions.length_checker import length_checker
from functions.audio_downloader import audio_downloader
import sys
import os
import time
import shutil


def main():

    os.chdir(os.path.dirname(os.path.abspath(__file__)))
            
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
    downloaded_files = 0

    print("[Program Started]")
    
    while True :
        xml_file = xml_checker()

        if xml_file == False :
            time.sleep(2)
            continue

        else :
            print(f"File found in directory : {xml_file}")

        # Read XML file and return information
        song_details = xml_reader(rf"drop_XML_here/{xml_file}")
        print(song_details)

        # Verify if song hasn't already been uploaded
        if is_file_unique(song_details) == 1 :
            shutil.move(rf"drop_XML_here/{xml_file}", rf"xml_archive/discarded_xml/{discarded_files}_{xml_file}")
            discarded_files += 1
            print("The mp3 is already uploaded to the PAM, your xml file has been discarded.")
            time.sleep(10)
            continue
        else :
            pass

        # Check video length and if it's above the limit, discard it.
        duration = length_checker(song_details)

        if duration > 600 :
            print("This audio cannot be downloaded, as it is above the length limit (10 minutes).\nXML has been discarded.")
            shutil.move(rf"drop_XML_here/{xml_file}", rf"xml_archive/discarded_xml/{discarded_files}_{xml_file}")
            discarded_files += 1
            time.sleep(10)
            continue
        else :
            pass

        #Download MP3 file and place the xml file into the downloaded_xml folder.
        audio_path = audio_downloader(song_details)

        print("[MP3 Downloaded and XML file placed into archive.]")
        shutil.move(rf"drop_XML_here/{xml_file}", rf"xml_archive/downloaded_xml/{downloaded_files}_{xml_file}")
        downloaded_files += 1
        continue
        

        



if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[YT2PAM stopped by user.]")