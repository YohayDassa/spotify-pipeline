import json
import os
import pandas as pd
from pathlib import Path

def load_raw_files():
    """קורא את כל קבצי ה-JSON מה-Data Lake"""
    raw_path = Path("data_lake/raw")
    all_tracks = []

    for file in raw_path.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            tracks = json.load(f)
            all_tracks.extend(tracks)
    
    print(f"✅ נטענו {len(all_tracks)} שירים מ-{len(list(raw_path.glob('*.json')))} קבצים")
    return all_tracks

def build_dim_artists(all_tracks):
    """בונה טבלת אמנים ייחודיים"""
    artists = []
    for track in all_tracks:
        for artist in track["artists"]:
            artists.append({
                "artist_id": artist["id"],
                "artist_name": artist["name"]
            })
    
    df = pd.DataFrame(artists)
    df = df.drop_duplicates(subset="artist_id")
    print(f"✅ dim_artists: {len(df)} אמנים ייחודיים")
    return df

def build_dim_tracks(all_tracks):
    """בונה טבלת שירים"""
    tracks = []
    for track in all_tracks:
        tracks.append({
            "track_id": track["id"],
            "track_name": track["name"],
            "duration_ms": track["duration_ms"],
            "explicit": track["explicit"]
        })
    
    df = pd.DataFrame(tracks)
    df = df.drop_duplicates(subset="track_id")
    print(f"✅ dim_tracks: {len(df)} שירים ייחודיים")
    return df

def build_dim_albums(all_tracks):
    """בונה טבלת אלבומים"""
    albums = []
    for track in all_tracks:
        album = track["album"]
        albums.append({
            "album_id": album["id"],
            "album_name": album["name"],
            "release_date": album["release_date"],
            "total_tracks": album["total_tracks"]
        })
    
    df = pd.DataFrame(albums)
    df = df.drop_duplicates(subset="album_id")
    print(f"✅ dim_albums: {len(df)} אלבומים ייחודיים")
    return df

def build_fact_tracks(all_tracks):
    """בונה את טבלת העובדות המרכזית"""
    facts = []
    for rank, track in enumerate(all_tracks, 1):
        facts.append({
            "track_id": track["id"],
            "artist_id": track["artists"][0]["id"],
            "album_id": track["album"]["id"],
            "rank": rank,
            "popularity": track.get("popularity", 0)
        })
    
    df = pd.DataFrame(facts)
    print(f"✅ fact_tracks: {len(df)} רשומות")
    return df

def save_to_processed(dim_artists, dim_tracks, dim_albums, fact_tracks):
    """שומר את כל הטבלאות לתיקיית processed"""
    os.makedirs("data_lake/processed", exist_ok=True)
    
    dim_artists.to_csv("data_lake/processed/dim_artists.csv", index=False)
    dim_tracks.to_csv("data_lake/processed/dim_tracks.csv", index=False)
    dim_albums.to_csv("data_lake/processed/dim_albums.csv", index=False)
    fact_tracks.to_csv("data_lake/processed/fact_tracks.csv", index=False)
    
    print("\n✅ כל הטבלאות נשמרו בתיקיית data_lake/processed/")
    print("   - dim_artists.csv")
    print("   - dim_tracks.csv")
    print("   - dim_albums.csv")
    print("   - fact_tracks.csv")



all_tracks = load_raw_files()
dim_artists = build_dim_artists(all_tracks)
dim_tracks = build_dim_tracks(all_tracks)
dim_albums = build_dim_albums(all_tracks)
fact_tracks = build_fact_tracks(all_tracks)
save_to_processed(dim_artists, dim_tracks, dim_albums, fact_tracks)
