import yt_dlp

def audio_downloader(song_details):

    with yt_dlp.YoutubeDL(
        {
            # Fichier nommé d'après l'identifiant de la vidéo : un titre peut
            # contenir des caractères interdits dans un nom de fichier
            "outtmpl": "MP3_files_local/%(id)s.%(ext)s",
            "format": "bestaudio/best",
            "quiet": True,
            "postprocessors": [
                {"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}
            ],
        }
    ) as ydl:
        info = ydl.extract_info(song_details["uri"], download=True)

    audio_path = f"MP3_files_local/{info['id']}.mp3"

    return audio_path



if __name__ == "__main__" :
    print(yt2mp3())