import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import get_pokemon, display_pokemon_card, extract_stats, STAT_LABELS

st.set_page_config(page_title="Compare", page_icon="⚔️", layout="wide")

st.title("⚔️ Compare Pokémon")
st.write("Search two Pokémon to compare their stats side by side.")

col1, col2 = st.columns(2)
with col1:
    input_a = st.text_input("First Pokémon", placeholder="e.g. charizard")
with col2:
    input_b = st.text_input("Second Pokémon", placeholder="e.g. blastoise")

shiny_toggle = st.checkbox("✨ Show shiny sprites")

if input_a and input_b:
    with st.spinner("Fetching both Pokémon..."):
        data_a = get_pokemon(input_a)
        data_b = get_pokemon(input_b)

    errors = []
    if data_a is None:
        errors.append(f"**'{input_a}'**")
    if data_b is None:
        errors.append(f"**'{input_b}'**")

    if errors:
        st.error(f"{' and '.join(errors)} wasn't found. Check the spelling and try again.")
    else:
        name_a = data_a["name"].capitalize()
        name_b = data_b["name"].capitalize()

        # --- Side by side cards ---
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f"### {name_a}")
            display_pokemon_card(data_a, shiny=shiny_toggle)
        with col_b:
            st.markdown(f"### {name_b}")
            display_pokemon_card(data_b, shiny=shiny_toggle)

        st.divider()

        # --- Grouped stat chart ---
        st.subheader("Stat Comparison")
        stats_a = extract_stats(data_a)
        stats_b = extract_stats(data_b)
        all_stats = list(STAT_LABELS.values())

        compare_df = pd.DataFrame(
            {name_a: [stats_a.get(s, 0) for s in all_stats],
             name_b: [stats_b.get(s, 0) for s in all_stats]},
            index=all_stats,
        )
        st.bar_chart(compare_df, horizontal=True)

        # --- Winner table ---
        st.subheader("Who wins each stat?")
        rows = []
        for stat in all_stats:
            val_a = stats_a.get(stat, 0)
            val_b = stats_b.get(stat, 0)
            if val_a > val_b:
                winner = f"✅ {name_a}"
            elif val_b > val_a:
                winner = f"✅ {name_b}"
            else:
                winner = "🤝 Tie"
            rows.append({"Stat": stat, name_a: val_a, name_b: val_b, "Winner": winner})

        summary_df = pd.DataFrame(rows).set_index("Stat")
        st.dataframe(summary_df, use_container_width=True)

elif input_a or input_b:
    st.info("Enter both Pokémon names to compare.")
