import requests
import streamlit as st

BASE_URL = "https://pokeapi.co/api/v2/pokemon"

# Stat display names in display order
STAT_LABELS = {
    "hp": "HP",
    "attack": "Attack",
    "defense": "Defense",
    "special-attack": "Sp. Atk",
    "special-defense": "Sp. Def",
    "speed": "Speed",
}

# Standard Pokémon type colours
TYPE_COLOURS = {
    "normal": "#A8A77A", "fire": "#EE8130", "water": "#6390F0",
    "electric": "#F7D02C", "grass": "#7AC74C", "ice": "#96D9D6",
    "fighting": "#C22E28", "poison": "#A33EA1", "ground": "#E2BF65",
    "flying": "#A98FF3", "psychic": "#F95587", "bug": "#A6B91A",
    "rock": "#B6A136", "ghost": "#735797", "dragon": "#6F35FC",
    "dark": "#705746", "steel": "#B7B7CE", "fairy": "#D685AD",
}


def get_pokemon(name: str):
    """Fetch Pokémon data from the PokéAPI by name or Pokédex ID.
    Returns parsed JSON dict on success, or None on failure.
    """
    try:
        url = f"{BASE_URL}/{str(name).strip().lower()}"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except requests.RequestException:
        return None


def type_badge(type_name: str) -> str:
    """Return an HTML pill badge for a given Pokémon type."""
    colour = TYPE_COLOURS.get(type_name.lower(), "#777777")
    return (
        f'<span style="background-color:{colour};color:white;'
        f'padding:3px 10px;border-radius:12px;font-size:0.85em;'
        f'font-weight:600;margin-right:4px;">{type_name.capitalize()}</span>'
    )


def extract_stats(data: dict) -> dict:
    """Return an ordered {display_label: base_stat} dict."""
    raw = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
    return {STAT_LABELS[k]: raw[k] for k in STAT_LABELS if k in raw}


def display_pokemon_card(data: dict, shiny: bool = False):
    """Render sprite + core info (used by both Pokédex and Compare pages)."""
    sprites = data["sprites"]
    sprite_url = sprites["front_shiny"] if shiny else sprites["front_default"]

    col_img, col_info = st.columns([1, 2])
    with col_img:
        if sprite_url:
            st.image(sprite_url, width=160)
        else:
            st.write("No sprite available.")

    with col_info:
        st.subheader(data["name"].capitalize())

        type_names = [t["type"]["name"] for t in data["types"]]
        badges_html = "".join(type_badge(t) for t in type_names)
        st.markdown(badges_html, unsafe_allow_html=True)

        st.write("")
        st.write(f"**Height:** {data['height'] / 10} m")
        st.write(f"**Weight:** {data['weight'] / 10} kg")

        visible_abilities = [
            a["ability"]["name"].replace("-", " ").capitalize()
            for a in data["abilities"]
            if not a["is_hidden"]
        ]
        if visible_abilities:
            st.write(f"**Abilities:** {', '.join(visible_abilities)}")
