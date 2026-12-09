import shutil

def ffmpeg_checker():
    if shutil.which("ffmpeg") == None :
        return False
    else :
        return True


if __name__ == "__main__" :
    print(ffmpeg_checker())