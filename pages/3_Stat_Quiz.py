import streamlit as st
import random
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import get_pokemon, type_badge, extract_stats, STAT_LABELS

# Full English names and plain-English descriptions shown in the quiz
STAT_FULL = {
    "hp":               ("HP (Hit Points)",         "How much damage a Pokémon can take before fainting"),
    "attack":           ("Attack",                  "How hard it hits with physical moves"),
    "defense":          ("Defense",                 "How well it resists physical moves"),
    "special-attack":   ("Special Attack",          "How hard it hits with special moves like Fire Blast"),
    "special-defense":  ("Special Defense",         "How well it resists special moves"),
    "speed":            ("Speed",                   "Who attacks first — higher speed goes first"),
}

st.set_page_config(page_title="Stat Quiz", page_icon="🎮", layout="centered")

st.title("🎮 Stat Quiz")
st.write("Two Pokémon appear — guess which one has the higher stat to score a point!")

# ── Session state initialisation ─────────────────────────────────────────────
if "score" not in st.session_state:
    st.session_state.score = 0
if "total" not in st.session_state:
    st.session_state.total = 0
if "pokemon_a" not in st.session_state:
    st.session_state.pokemon_a = None
if "pokemon_b" not in st.session_state:
    st.session_state.pokemon_b = None
if "stat_key" not in st.session_state:
    st.session_state.stat_key = None
if "answered" not in st.session_state:
    st.session_state.answered = False
if "correct_name" not in st.session_state:
    st.session_state.correct_name = None


def load_new_question():
    """Pick two distinct random Gen 1 Pokémon and a random stat."""
    id_a, id_b = random.sample(range(1, 152), 2)
    data_a = get_pokemon(id_a)
    data_b = get_pokemon(id_b)
    # Retry once if either fetch fails
    if data_a is None:
        data_a = get_pokemon(random.randint(1, 151))
    if data_b is None:
        data_b = get_pokemon(random.randint(1, 151))

    stat_key = random.choice(list(STAT_LABELS.keys()))

    st.session_state.pokemon_a = data_a
    st.session_state.pokemon_b = data_b
    st.session_state.stat_key = stat_key
    st.session_state.answered = False
    st.session_state.correct_name = None


def get_stat_value(data: dict, stat_key: str) -> int:
    raw = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
    return raw.get(stat_key, 0)


# ── Score display ─────────────────────────────────────────────────────────────
score_col, reset_col = st.columns([3, 1])
with score_col:
    st.metric(
        label="Score",
        value=f"{st.session_state.score} / {st.session_state.total}",
    )
with reset_col:
    if st.button("Reset score"):
        st.session_state.score = 0
        st.session_state.total = 0

st.divider()

# ── Load first question automatically ────────────────────────────────────────
if st.session_state.pokemon_a is None:
    with st.spinner("Loading question..."):
        load_new_question()

data_a = st.session_state.pokemon_a
data_b = st.session_state.pokemon_b
stat_key = st.session_state.stat_key

if data_a and data_b and stat_key:
    stat_label = STAT_LABELS[stat_key]
    stat_full_name, stat_description = STAT_FULL[stat_key]
    name_a = data_a["name"].capitalize()
    name_b = data_b["name"].capitalize()

    st.subheader(f"Which Pokémon has higher **{stat_full_name}**?")
    st.caption(f"_{stat_description}_")
    st.write("")

    # --- Sprites ---
    col_a, col_b = st.columns(2)
    with col_a:
        sprite_a = data_a["sprites"]["front_default"]
        if sprite_a:
            st.image(sprite_a, width=160)
        types_a = [t["type"]["name"] for t in data_a["types"]]
        st.markdown("".join(type_badge(t) for t in types_a), unsafe_allow_html=True)
        st.write(f"**{name_a}**")

    with col_b:
        sprite_b = data_b["sprites"]["front_default"]
        if sprite_b:
            st.image(sprite_b, width=160)
        types_b = [t["type"]["name"] for t in data_b["types"]]
        st.markdown("".join(type_badge(t) for t in types_b), unsafe_allow_html=True)
        st.write(f"**{name_b}**")

    st.write("")

    # --- Answer buttons (only shown before answering) ---
    if not st.session_state.answered:
        btn_col_a, btn_col_b = st.columns(2)
        with btn_col_a:
            if st.button(f"👆 {name_a}", use_container_width=True):
                val_a = get_stat_value(data_a, stat_key)
                val_b = get_stat_value(data_b, stat_key)
                st.session_state.total += 1
                if val_a >= val_b:
                    st.session_state.score += 1
                    st.session_state.correct_name = name_a
                else:
                    st.session_state.correct_name = name_b
                st.session_state.answered = True
                st.rerun()

        with btn_col_b:
            if st.button(f"👆 {name_b}", use_container_width=True):
                val_a = get_stat_value(data_a, stat_key)
                val_b = get_stat_value(data_b, stat_key)
                st.session_state.total += 1
                if val_b >= val_a:
                    st.session_state.score += 1
                    st.session_state.correct_name = name_b
                else:
                    st.session_state.correct_name = name_a
                st.session_state.answered = True
                st.rerun()

    # --- Reveal answer ---
    if st.session_state.answered:
        val_a = get_stat_value(data_a, stat_key)
        val_b = get_stat_value(data_b, stat_key)
        correct = st.session_state.correct_name

        st.divider()

        # Was the last answer correct?
        # Determine what the user picked by comparing the state — infer from score delta
        # We show the result via correct_name matching the button clicked
        # (The score was already updated when the button was pressed)
        st.markdown(f"**{name_a}** {stat_full_name}: `{val_a}` &nbsp;|&nbsp; **{name_b}** {stat_full_name}: `{val_b}`")

        if val_a == val_b:
            st.info(f"🤝 It's a tie! Both have {val_a} {stat_full_name}. Either answer counted.")
        else:
            st.success(f"✅ **{correct}** has higher {stat_full_name}!")

        st.write("")
        if st.button("➡️ Next question", use_container_width=True):
            with st.spinner("Loading next question..."):
                load_new_question()
            st.rerun()
