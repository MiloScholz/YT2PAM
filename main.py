from functions.ffmpeg_checker import ffmpeg_checker
from functions.xml_checker import xml_checker
from functions.xml_reader import xml_reader
import sys
import os


def main():

    try:
            
        # Verify if ffmpeg is installed
        if ffmpeg_checker == False :
            sys.exit("Error : Please install ffmpeg.")
        else :
            pass

        # Assign PAM token from environment variable
        token = os.environ["PAM_TOKEN"]

        # Continuously check for .xml files in the drop_XML_here folder.
        xml_file = 0
        while True :
            xml_file = xml_checker()
            if xml_file == False :
                pass
            else :
                print(f"File found in directory : {xml_file}")
                break

        # Read XML file and return information
        song_details = xml_reader(rf"C:\Users\milo.scholz\python\YT2PAM\drop_XML_here\{xml_file}")
        print(song_details)

        


    except KeyError :
        print("Error : Please define PAM access token as environment variable")



    
            
            





main()