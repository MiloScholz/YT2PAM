import feedparser


def rss_reader(channel_id, videos_per_channel):

    feed = feedparser.parse(
        f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
    )

    for entry in feed.entries[:videos_per_channel]:
        print(entry.title)
        print(entry.link)
        print(entry.get("summary", ""))
