import feedparser
import logging
import requests


def rss_reader(channel_id, videos_per_channel):
    url = (
        "https://www.youtube.com/feeds/videos.xml"
        f"?channel_id={channel_id}"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        logging.error(f"Unable to retrieve RSS feed {channel_id}: {e}")
        return []

    feed = feedparser.parse(response.content)

    if feed.bozo:
        logging.error(
            f"Invalid RSS feed {channel_id}: {feed.bozo_exception}"
        )
        return []

    songs = []

    for entry in feed.entries[:videos_per_channel]:
        song_details = {
            "title": entry.title,
            "description": entry.get("summary", ""),
            "uri": entry.link,
        }

        songs.append(song_details)

    logging.info(f"{len(songs)} videos found for channel {channel_id}.")

    return songs