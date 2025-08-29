# --- Detect duplicate video names in a YouTube playlist (without downloading) ---
import yt_dlp
from collections import Counter

playlist_url = "url"  # Replace with your playlist URL

ydl_opts = {
    'extract_flat': True,  # Extract metadata only, do not download
    'quiet': True,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(playlist_url, download=False)
    titles = [entry['title'] for entry in info['entries']]
    duplicates = [item for item, count in Counter(titles).items() if count > 1]
    print("Duplicate names:", duplicates)
