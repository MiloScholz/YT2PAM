from xml_checker import xml_checker

def main():

    # Continuously check for .xml files in the drop_XML_here folder.
    xml_files = 0
    while True :
        xml_files = xml_checker()
        if xml_files == [] :
            continue
        else : 
            break
    print(xml_files)


    
            
            





main()