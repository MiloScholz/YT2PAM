import logging
import yt_dlp

from functions.rss_reader import rss_reader
from functions.is_file_unique import is_file_unique
from functions.length_checker import length_checker


def rss_checker(rss_channels, videos_per_channel, max_duration):
    new_songs = []

    for channel_id in rss_channels:
        songs = rss_reader(channel_id, videos_per_channel)

        for song_details in songs:
            if is_file_unique(song_details) == 1:
                continue

            try:
                duration = length_checker(song_details)

            except (yt_dlp.utils.DownloadError, ValueError) as e:
                logging.error(
                    f"Unable to check {song_details['uri']}: {e}"
                )
                continue

            if duration > max_duration:
                logging.warning(
                    f"Video too long: {song_details['title']}"
                )
                continue

            logging.info(
                f"New video found: {song_details['title']}"
            )

            new_songs.append(song_details)

    return new_songs