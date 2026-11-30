import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import get_pokemon, display_pokemon_card, extract_stats, STAT_LABELS

st.set_page_config(page_title="Pokédex", page_icon="🔍", layout="centered")

st.title("🔍 Pokédex")
st.write("Search for any Pokémon to see its sprite, types, stats, and abilities.")

pokemon_input = st.text_input("Enter a Pokémon name", placeholder="e.g. pikachu")
shiny_toggle = st.checkbox("✨ Show shiny sprite")

if pokemon_input:
    with st.spinner(f"Looking up {pokemon_input}..."):
        data = get_pokemon(pokemon_input)

    if data is None:
        st.error(f"**'{pokemon_input}' wasn't found.** Check the spelling and try again.")
    else:
        display_pokemon_card(data, shiny=shiny_toggle)

        st.divider()

        st.subheader("Base Stats")
        stats = extract_stats(data)
        chart_df = pd.DataFrame.from_dict(stats, orient="index", columns=["Value"])
        st.bar_chart(chart_df, horizontal=True)
