import shutil


def ffmpeg_checker():
    if shutil.which("ffmpeg") is None:
        return False
    else:
        return True
