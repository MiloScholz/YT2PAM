import xml.etree.ElementTree as ET
import json
import os

def xml_checker():

    file_list = []

    for file in os.listdir(r"C:\Users\milo.scholz\python\YT2PAM\drop_XML_here") :
        if file.endswith(".xml") :
            file_list.append(file)
        else :
           continue
    return file_list






if __name__ == "__main__" :
    print(xml_checker())
    