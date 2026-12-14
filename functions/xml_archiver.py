import shutil
from datetime import datetime


def xml_archiver(xml_file, destination):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    shutil.move(
        f"drop_XML_here/{xml_file}",
        f"xml_archive/{destination}/{timestamp}_{xml_file}",
    )
