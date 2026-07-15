import json
import requests
import os
from dotenv import load_dotenv

# password cB4*Mvq6.H*$A?#

load_dotenv()

SERPAPI_API_KEY =  os.getenv("api_key")

params = {
    "api_key": SERPAPI_API_KEY, 
    "engine": "youtube_video_transcript",
    "v": "kSBungpssc4",
    "type": "asr"
}

search = requests.get("https://serpapi.com/search", params=params)
response = search.json()
print(json.dumps(response, indent=2))

