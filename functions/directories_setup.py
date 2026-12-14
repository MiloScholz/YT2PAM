import os


def directories_setup(xml_directory):
    directories = [
        xml_directory,
        "MP3_files_local",
        "config_files",
        "xml_archive/discarded_xml",
        "xml_archive/failed_xml",
        "xml_archive/processed_xml",
    ]

    for directory in directories:
        os.makedirs(directory, exist_ok=True)
