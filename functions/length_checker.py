import yt_dlp

def length_checker(song_details):

    info = yt_dlp.YoutubeDL({"quiet": True}).extract_info(song_details["uri"], download=False)

    duration = info.get("duration")

    return duration


if __name__ == "__main__" :
    print(xml_checker())