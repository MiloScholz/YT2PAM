import yt_dlp

def audio_downloader():

with yt_dlp.YoutubeDL(
    {
        # Fichier nommé d'après l'identifiant de la vidéo : un titre peut
        # contenir des caractères interdits dans un nom de fichier
        "outtmpl": "tmp_audio/%(id)s.%(ext)s",
        "format": "bestaudio/best",
        "quiet": True,
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}
        ],
    }
) as ydl:
    info = ydl.extract_info(uri, download=True)

audio_path = f"tmp_audio/{info['id']}.mp3"







if __name__ == "__main__" :
    print(yt2mp3())