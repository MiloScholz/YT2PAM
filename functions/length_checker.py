import yt_dlp as ydl

def length_checker(song_details):

    info = ydl.YoutubeDL({"quiet": True}).extract_info(song_details["uri"], download=False)

    duration = info.get("duration")

    return duration


if __name__ == "__main__" :
    print(xml_checker())