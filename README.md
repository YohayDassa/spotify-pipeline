# 🎵 Spotify Artist Insights Pipeline

End-to-End Data Engineering project built to demonstrate core DE skills.

## 🏗️ Architecture

```
Spotify API → Apache Airflow → Data Lake (JSON) → Star Schema (CSV) → Snowflake
```

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Extract & Transform |
| Apache Airflow | Orchestration & Scheduling |
| Docker | Containerization |
| Snowflake | Data Warehouse |
| Pandas | Data Transformation |

## 📊 Data Model (Star Schema)

```
dim_artists ──┐
dim_tracks  ──┤── fact_tracks
dim_albums  ──┘
```

## 🚀 Pipeline Steps

1. **Extract** — Pulls top tracks data from Spotify Web API for 9 artists
2. **Transform** — Builds Star Schema (Fact + 3 Dimension tables)
3. **Load** — Uploads processed data to Snowflake Data Warehouse
4. **Orchestrate** — Airflow DAG runs automatically every day at 07:00

## ⚙️ Setup

### Prerequisites
- Python 3.x
- Docker Desktop
- Spotify Developer Account
- Snowflake Account

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/spotify-pipeline.git
cd spotify-pipeline

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
```

### Run with Airflow

```bash
docker-compose up airflow-init
docker-compose up airflow-webserver airflow-scheduler -d
```

Open http://localhost:8080 and trigger the `spotify_pipeline` DAG.

## 📁 Project Structure

```
spotify-pipeline/
├── dags/
│   └── spotify_pipeline.py
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── data_lake/
│   ├── raw/
│   └── processed/
├── docker-compose.yml
└── .env.example
```

## 📊 Dashboard

Interactive Tableau Public Dashboard:
[Spotify Music Insights by Country](https://public.tableau.com/app/profile/yohay.dassa/viz/SpotifyMusicInsightsbyCountry/Dashboard1)


## 👤 Author

Built as a career transition project into Data Engineering.
