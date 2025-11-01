# Fix for YouTube Search Python "proxies" Error

## Problem
The error `TypeError: post() got an unexpected keyword argument 'proxies'` occurs due to a version incompatibility in the `youtube-search-python` library.

## Solutions (Try in order)

### Solution 1: Downgrade to stable version (RECOMMENDED)
```bash
pip uninstall youtube-search-python
pip install youtube-search-python==1.6.6
```

### Solution 2: Upgrade to latest version
```bash
pip install --upgrade youtube-search-python
```

### Solution 3: Install all requirements from scratch
```bash
pip install -r requirements.txt
```

### Solution 4: Use alternative library (yt-dlp)
If the above solutions don't work, you can use `yt-dlp` instead:
```bash
pip install yt-dlp
```

Then modify the search code to use yt-dlp's search functionality.

## After Fixing

Run your script:
```bash
python datascraping.py
```

## Additional Notes

- The issue is often caused by conflicts between `httpx` and `youtube-search-python`
- Make sure you're using Python 3.7 or higher
- Consider using a virtual environment to avoid dependency conflicts:
  ```bash
  python -m venv venv
  source venv/bin/activate  # On Windows: venv\Scripts\activate
  pip install -r requirements.txt
  ```

## What the Fixed Code Does

1. Searches for "Kill Tony Podcast" videos
2. Filters episodes >= #450
3. Downloads transcripts for each video
4. Searches for keywords: HEB, Buc-ee's, Bucees, Buckees, Buckys
5. Saves results with timestamps to `podcast_keyword_mentions.csv`
