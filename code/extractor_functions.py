import urllib.parse as urlparse
from yt_dlp import YoutubeDL
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound, VideoUnavailable, IpBlocked
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
    InvalidVideoId
)

def get_youtube_id(url: str) -> str:
    """
    Extracts the unique 11-character video ID from a YouTube URL.
    """
    parsed_url = urlparse.urlparse(url)
    
    if parsed_url.netloc == 'youtu.be':
        return parsed_url.path[1:]
    if parsed_url.path == '/watch':
        return urlparse.parse_qs(parsed_url.query).get('v', [None])[0]
    if parsed_url.path.startswith('/shorts/'):
        return parsed_url.path.split('/')[2]
    return None

def web_scrape(keywords: list, n: int) -> dict:
    """
    Searches YouTube and returns a dictionary containing a list of 
    video URLs and a list of unique video IDs.
    """
    search_query = " ".join(keywords)
    
    ydl_opts = {
        'quiet': True,
        'extract_flat': 'in_playlist',
        'skip_download': True,
    }
    
    video_urls = []  # List 'a'
    unique_ids = []  # List 'c'
    
    with YoutubeDL(ydl_opts) as ydl:
        result = ydl.extract_info(f"ytsearch{n}:{search_query}", download=False)
        
        if 'entries' in result:
            for entry in result['entries']:
                if entry:
                    video_url = entry.get('url')
                    video_id = get_youtube_id(video_url) if video_url else entry.get('id')
                    
                    # If yt-dlp only gave an ID, reconstruct the standard URL
                    if video_id and not video_url:
                        video_url = f"https://www.youtube.com/watch?v={video_id}"
                    
                    if video_url and video_id:
                        video_urls.append(video_url)
                        unique_ids.append(video_id)
                        
    return {
        "video_urls": video_urls,
        "unique_ids": unique_ids
    }


#for extracting transcription

def transcription(ids: list) -> list:
    trc = []
    client = YouTubeTranscriptApi()
    
    for video_id in ids:
        # Basic validation for empty or malformed strings before network calls
        if not video_id or not isinstance(video_id, str):
            trc.append("no_transcription_ignore")
            continue
            
        try:
            transcript_list = client.fetch(video_id)
            txt = " ".join([entry['text'] for entry in transcript_list])
        except (TranscriptsDisabled, NoTranscriptFound, VideoUnavailable, InvalidVideoId):
            txt = "no_transcription_ignore"
        except Exception:
            # Fallback for unexpected network issues or library errors
            txt = "no_transcription_ignore"
            
        trc.append(txt)
        
    return trc


#for use in this file only , for spacing b/w lines
def diffbw(l:int=1):
    for i in range(l):
        print()



# --- Example Usage ---
if __name__ == "__main__":
    search_terms = ["space x","elon musk"]
    num_videos = 1
    
    results = web_scrape(search_terms, num_videos)
    
    print("Extracted URLs:")
    print(results["video_urls"])
    diffbw(3)

    
    print("\nExtracted Unique IDs:")
    print(results["unique_ids"])
    diffbw(3)

    print("extracted transcriptions")
    print(transcription(results["unique_ids"]))