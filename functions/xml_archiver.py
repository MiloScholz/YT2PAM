import shutil
from datetime import datetime


def xml_archiver(xml_file, destination, xml_directory):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    shutil.move(
        f"{xml_directory}/{xml_file}",
        f"xml_archive/{destination}/{timestamp}_{xml_file}",
    )
