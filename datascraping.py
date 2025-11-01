from youtube_transcript_api import YouTubeTranscriptApi
from youtubesearchpython import VideosSearch
import pandas as pd
import datetime
import re
import unidecode

# -----------------------------
# User settings
# -----------------------------
keywords = ['HEB', 'Buc-ee's', 'Bucees', 'Buckees', 'Buckys']  # Keywords to search
video_limit = 50  # Number of videos to fetch
search_query = 'Kill Tony Podcast'  # Search query

# -----------------------------
# Search for videos
# -----------------------------
try:
    # Try without proxies by using sync mode explicitly
    search = VideosSearch(search_query, limit=video_limit)
    results = search.result()['result']
except Exception as e:
    print(f"Error during search: {e}")
    print("Trying alternative search method...")
    try:
        # Alternative: use custom search without proxies
        from youtubesearchpython import CustomSearch
        search = CustomSearch(search_query, limit=video_limit)
        results = search.result()['result']
    except:
        print("Alternative method also failed. Please check your library versions.")
        print("Try: pip install --upgrade youtube-search-python")
        exit(1)

videos = []
for video in results:
    videos.append({
        'title': video['title'],
        'link': video['link'],
        'id': video['id']
    })

print(f"Found {len(videos)} videos.")

# -----------------------------
# Optional: filter by episode number >= 450
# -----------------------------
filtered_videos = []
for video in videos:
    match = re.search(r'#(\d+)', video['title'])
    if match:
        episode_num = int(match.group(1))
        if episode_num >= 450:
            filtered_videos.append(video)

if len(filtered_videos) == 0:
    print("No videos matched the episode filter. Using all videos.")
    filtered_videos = videos

print(f"Filtered videos count: {len(filtered_videos)}")

# -----------------------------
# Extract keywords from transcripts
# -----------------------------
data = []

for video in filtered_videos:
    video_id = video['id']
    title = video['title']
    url = video['link']
    print(f"Processing video: {title}")
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        for entry in transcript:
            text = entry['text']
            normalized_text = unidecode.unidecode(text).lower()  # Normalize text
            for kw in keywords:
                if kw.lower() in normalized_text:
                    timestamp_sec = entry['start']
                    timestamp_str = str(datetime.timedelta(seconds=int(timestamp_sec)))
                    data.append({
                        'Title': title,
                        'URL': url,
                        'Timestamp': timestamp_str,
                        'Snippet': text
                    })
                    break
    except Exception as e:
        print(f"Skipping {title}, reason: {e}")

# -----------------------------
# Save results to CSV
# -----------------------------
if len(data) > 0:
    df = pd.DataFrame(data)
    csv_filename = 'podcast_keyword_mentions.csv'
    df.to_csv(csv_filename, index=False)
    print(f"Saved {len(df)} keyword mentions to '{csv_filename}'")
else:
    print("No keyword mentions found in any videos.")
