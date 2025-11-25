import streamlit as st
from utils.api_client import fetch_live_matches, fetch_scorecard
from utils.live_helpers import save_performance_from_scorecard

def app():
    st.title("Live Matches (API)")
    data = fetch_live_matches()
    type_matches = data.get("typeMatches", [])
    if not type_matches:
        st.info("No live matches")
        return
    for block in type_matches:
        for m in block.get("seriesMatches", []):
            info = m.get("matchInfo", {})
            mid = info.get("matchId")
            st.subheader(info.get("matchDesc"))
            if st.button(f"Show scorecard {mid}", key=str(mid)):
                sc = fetch_scorecard(mid)
                st.json(sc)
