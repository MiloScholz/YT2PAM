import xml.etree.ElementTree as ET

def xml_reader(xml_file):

    tree = ET.parse(r{mxl_file})
    root = tree.getroot()
    song_title = root.find("title").text
    song_description = root.find("description").text
    song_uri = root.find("uri").text

    song_details = dict(title = song_title, description = song_description, uri = song_uri)

    return song_details

if __name__ == "__main__" :
    print(xml_reader())