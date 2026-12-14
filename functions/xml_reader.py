import xml.etree.ElementTree as ET


def xml_reader(xml_file):

    tree = ET.parse(xml_file)
    root = tree.getroot()
    song_title = root.find("title").text
    song_description = root.find("description").text
    song_uri = root.find("uri").text

    song_details = dict(
        title=song_title, description=song_description, uri=song_uri
    )

    if not song_title or not song_title.strip():
        raise ValueError("XML title is empty.")

    if not song_uri or not song_uri.strip():
        raise ValueError("XML URI is empty.")

    if song_description is None:
        song_description = ""

    return song_details
