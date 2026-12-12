import os


def directories_setup():
    directories = [
        "drop_XML_here",
        "MP3_files_local",
        "logs",
        "config_files",
        "xml_archive/discarded_xml",
        "xml_archive/failed_xml",
        "xml_archive/processed_xml",
    ]

    for directory in directories:
        os.makedirs(directory, exist_ok=True)