import yt_dlp


def length_checker(song_details):

    info = yt_dlp.YoutubeDL({"quiet": True}).extract_info(
        song_details["uri"], download=False
    )

    duration = info.get("duration")

    if duration is None:
        raise ValueError("Unable to determine video duration.")

    return duration
