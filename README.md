# Pokédex App 🔴

A multi-page Streamlit app that lets you look up Pokémon, compare them side by side, and test your knowledge with a stat quiz. Data is fetched live from the [PokéAPI](https://pokeapi.co/).

---

## Pages

| Page | Description |
|---|---|
| 🏠 Home | Landing page with a random Pokémon shown on load |
| 🔍 Pokédex | Search any Pokémon by name — see its sprite, types, height, weight, abilities, and base stats |
| ⚔️ Compare | Enter two Pokémon to compare their stats side by side with a grouped chart and winner table |
| 🎮 Stat Quiz | Guess which of two random Gen 1 Pokémon has the higher stat — score tracked across rounds |

---

## Project Structure

```
pokedex-frontend/
├── app.py              # Home page
├── utils.py            # Shared helpers: API fetch, type badges, stat extraction
├── pages/
│   ├── 1_Pokédex.py    # Single Pokémon lookup
│   ├── 2_Compare.py    # Side-by-side comparison
│   └── 3_Stat_Quiz.py  # Stat guessing game
├── .gitignore
└── README.md
```

---

## Getting Started

**1. Install dependencies**

```bash
pip install streamlit requests pandas
```

**2. Run the app**

```bash
cd pokedex-frontend
streamlit run app.py
```

Streamlit will open the app in your browser and show all three pages in the sidebar.

---

## Features

- **Live API data** — every search hits the PokéAPI in real time, no local database needed
- **Type badges** — colour-coded type pills using the official Pokémon type palette
- **Shiny sprites** — toggle between normal and shiny sprites on the Pokédex and Compare pages
- **Stat charts** — horizontal bar charts for quick visual comparison
- **Stat Quiz** — full English stat names with plain-English descriptions so you always know what you're comparing. Score persists across rounds and can be reset at any time.

---

## API

This app uses the [PokéAPI](https://pokeapi.co/) — a free, open Pokémon data API. No API key required.

Endpoint used: `GET https://pokeapi.co/api/v2/pokemon/{name or id}`
