import streamlit as st
import main

st.set_page_config(layout="wide")

@st.cache_data
def get_players():
    return main.initialise_data()

players = get_players()


def start_new_game():
    (
        st.session_state.selected_player,
        st.session_state.current_stats,
        st.session_state.remaining_stats,
        st.session_state.current_guess,
        st.session_state.current_number_of_stats,
    ) = main.start_game(
        st.session_state.difficulty_dict,
        st.session_state.goalkeeper_choice,
        players,
    )
    st.session_state.game = True


@st.dialog("You Won!")
def get_winning_message(message):
    st.write(message)
    if st.button("Back to menu"):
        st.session_state.clear()
        st.rerun()
    if st.button("Play Again"):
        start_new_game()
        st.rerun()


@st.dialog("You Lost.")
def get_losing_message(message):
    st.write(message)
    if st.button("Back to menu"):
        st.session_state.clear()
        st.rerun()
    if st.button("Play Again"):
        start_new_game()
        st.rerun()


title_col, counter_col = st.columns([5, 1], vertical_alignment="center")
title_col.title("Player Guessing Game")

# ---------- Menu screen ----------
if "game" not in st.session_state:
    difficulty = st.radio("Choose difficulty", main.get_difficulties_list())
    goalkeeper_choice = st.radio("Do you want to include or exclude goalkeepers?", main.GOALKEEPER_CHOICES)

    if st.button("Play"):
        st.session_state.difficulty_dict = main.get_selected_difficulty_dict(difficulty)
        st.session_state.goalkeeper_choice = goalkeeper_choice
        start_new_game()
        st.rerun()

# ---------- Game screen ----------
else:
    counter_col.metric(
        "Guesses",
        f"{st.session_state.current_guess} / {main.TOTAL_NUMBER_OF_ATTEMPTS}",
    )
    all_stats = st.session_state.current_stats
    number_stats = [(stat, rating) for stat, rating in all_stats if not isinstance(rating, str)]
    text_hints = [(stat, rating) for stat, rating in all_stats if isinstance(rating, str)]

    # Text hints: 4 wide columns
    if text_hints:
        hint_cols = st.columns(4)
        for index, (stat, rating) in enumerate(text_hints):
            hint_cols[index % 4].metric(stat, rating)

    # Number stats: 6 narrow columns
    cols = st.columns(6)
    for index, (stat, rating) in enumerate(number_stats):
        cols[index % 6].metric(stat, rating)

    # Guess form
    with st.form("guess_form", clear_on_submit=True):
        guess = st.text_input("Your guess")
        submitted = st.form_submit_button("Guess")

    if guess and submitted:
        (
            st.session_state.result,
            st.session_state.current_stats,
            st.session_state.current_guess,
            st.session_state.current_number_of_stats,
        ) = main.main_logic(
            guess,
            st.session_state.selected_player,
            st.session_state.current_stats,
            st.session_state.remaining_stats,
            st.session_state.current_guess,
            st.session_state.current_number_of_stats,
        )

        # if game ending result
        if st.session_state.result == main.WIN_STATUS:
            get_winning_message(st.session_state.current_number_of_stats)
        elif st.session_state.result == main.LOSE_STATUS:
            get_losing_message(st.session_state.current_number_of_stats)
        else:
            st.rerun()