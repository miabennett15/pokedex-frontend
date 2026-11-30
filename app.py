import streamlit as st
import random
from utils import get_pokemon, display_pokemon_card

st.set_page_config(page_title="Pokédex", page_icon="🔴", layout="centered")

st.title("Pokédex 🔴")
st.write("Your Pokémon companion. Use the sidebar to navigate between pages.")

st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("### 🔍 Pokédex")
    st.write("Look up any Pokémon by name. See its sprite, types, stats, and abilities.")
with col2:
    st.markdown("### ⚔️ Compare")
    st.write("Search two Pokémon and compare their stats side by side with a full breakdown.")
with col3:
    st.markdown("### 🎮 Stat Quiz")
    st.write("Test your knowledge — guess which Pokémon has the higher stat to earn points.")

st.divider()

# --- Show a random Gen 1 Pokémon as a teaser ---
st.subheader("Pokémon of the moment")
random_id = random.randint(1, 151)
data = get_pokemon(random_id)
if data:
    display_pokemon_card(data, shiny=False)
