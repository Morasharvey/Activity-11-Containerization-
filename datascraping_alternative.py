from youtube_transcript_api import YouTubeTranscriptApi
import pandas as pd
import datetime
import re
import unidecode
import requests
from urllib.parse import quote

# -----------------------------
# User settings
# -----------------------------
keywords = ['HEB', 'Buc-ee's', 'Bucees', 'Buckees', 'Buckys']  # Keywords to search
video_limit = 50  # Number of videos to fetch
search_query = 'Kill Tony Podcast'  # Search query

# -----------------------------
# Alternative: Search using YouTube Data API v3 (requires API key)
# Or use youtubesearchpython with fixed settings
# -----------------------------

def search_youtube_videos(query, max_results=50):
    """
    Search YouTube videos using youtubesearchpython library
    with proper error handling for the proxies issue
    """
    videos = []
    
    try:
        # Method 1: Try with VideosSearch
        from youtubesearchpython import VideosSearch
        search = VideosSearch(query, limit=max_results)
        results = search.result()['result']
        
        for video in results:
            videos.append({
                'title': video['title'],
                'link': video['link'],
                'id': video['id']
            })
    except TypeError as e:
        if 'proxies' in str(e):
            print("Detected proxies error. This is a known issue with youtube-search-python.")
            print("\nSolutions:")
            print("1. Downgrade the library: pip install youtube-search-python==1.6.6")
            print("2. Or upgrade: pip install --upgrade youtube-search-python")
            print("3. Or use yt-dlp instead: pip install yt-dlp")
            raise
        else:
            raise
    
    return videos

# -----------------------------
# Search for videos
# -----------------------------
print(f"Searching for: {search_query}")
videos = search_youtube_videos(search_query, video_limit)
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
