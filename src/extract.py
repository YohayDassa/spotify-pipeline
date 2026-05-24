import requests
import os
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

def get_access_token():
    url = "https://accounts.spotify.com/api/token"
    response = requests.post(url, data={
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    })
    token = response.json()["access_token"]
    print("Access Token: OK ✓")
    return token

def get_top_tracks(token, artist_name):
    url = "https://api.spotify.com/v1/search"
    headers = {"Authorization": f"Bearer {token}"}
    params = {
        "q": artist_name,
        "type": "track",
        "market": "IL",
        "limit": 10
    }
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    tracks = data["tracks"]["items"]

    print(f"\n--- Top tracks for: {artist_name} ---")
    for i, track in enumerate(tracks, 1):
        print(f"{i}. {track['name']} — {track['artists'][0]['name']}")

    return tracks

import json
from datetime import datetime

def save_to_data_lake(data, artist_name):
    # יצירת תיקיית data_lake אם לא קיימת
    os.makedirs("data_lake/raw", exist_ok=True)
    
    # שם קובץ עם תאריך ושעה — כך נדע מתי נשלף
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data_lake/raw/{artist_name.replace(' ', '_')}_{timestamp}.json"
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ נשמר בהצלחה: {filename}")
    return filename

artists = [
    "BNXN",
    "Burna Boy",
    "Teddy Afro",
    "WizKid",
    "Popcaan",
    "Vybz Kartel",
    "Bad Bunny",
    "Bizi Bee",
    "Ofek Adank"
]

token = get_access_token()

for artist in artists:
    tracks = get_top_tracks(token, artist)
    save_to_data_lake(tracks, artist)