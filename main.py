import streamlit as st
from apps import live

PAGES = {"Live Matches": live.app}

choice = st.sidebar.radio("Go to", list(PAGES.keys()))
PAGES[choice]()
