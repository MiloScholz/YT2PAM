import os


def xml_checker(xml_directory):

    for file in os.listdir(xml_directory):
        if file.endswith(".xml"):
            return file

    return False
