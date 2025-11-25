import os, requests, streamlit as st, json
from requests.exceptions import HTTPError

API_KEY = st.secrets.get("rapidapi_key")
BASE = "https://cricbuzz-cricket.p.rapidapi.com"
HEADERS = {"x-rapidapi-key": API_KEY, "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"}

def fetch_live_matches():
    url = f"{BASE}/matches/v1/live"
    r = requests.get(url, headers=HEADERS)
    r.raise_for_status()
    return r.json()

def fetch_scorecard(match_id):
    url = f"{BASE}/mcenter/v1/{match_id}"
    r = requests.get(url, headers=HEADERS)
    r.raise_for_status()
    return r.json()
