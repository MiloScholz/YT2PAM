import os

def xml_checker():

    xml_file = False

    for file in os.listdir(r"C:\Users\milo.scholz\python\YT2PAM\drop_XML_here") :
        if file.endswith(".xml") :
            xml_file = file
        else :
           continue
    return xml_file



if __name__ == "__main__" :
    print(xml_checker())
    