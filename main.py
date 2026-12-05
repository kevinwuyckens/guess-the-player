from dataclasses import dataclass
from dataclasses import fields
import pandas as pd
import numpy as np
import random
from unidecode import unidecode

TOTAL_NUMBER_OF_STATS = 18
INITIAL_NUMBER_OF_STATS = 8
NUMBER_OF_QUESTIONS_AFTER_ALL_STATS_SHOWN = 3
TOTAL_NUMBER_OF_ATTEMPTS = TOTAL_NUMBER_OF_STATS - INITIAL_NUMBER_OF_STATS + NUMBER_OF_QUESTIONS_AFTER_ALL_STATS_SHOWN + 1

INCLUDE_GK = "Include"
EXCLUDE_GK = "Exclude"
GOALKEEPER_CHOICES = [EXCLUDE_GK, INCLUDE_GK]
DIFFICULTIES = [
        {"difficulty":"easy", "min_rating_cutoff":83, "max_rating_cutoff":100, "menu_option":1},
        {"difficulty":"medium", "min_rating_cutoff":79, "max_rating_cutoff":100, "menu_option":2},
        {"difficulty":"hard", "min_rating_cutoff":75, "max_rating_cutoff":100, "menu_option":3}
    ]

WIN_STATUS = "WIN"
LOSE_STATUS = "LOSE"

DISPLAY_NAMES = {
    # player info
    "name": "Name",
    "club": "Club",
    "league": "League",
    "nationality": "Nationality",
    "position": "Position",
    "overall_rating": "Overall",

    # attacking
    "crossing": "Crossing",
    "finishing": "Finishing",
    "heading": "Heading",
    "short_passing": "Short Passing",
    "volleys": "Volleys",

    # skill
    "dribbling": "Dribbling",
    "curve": "Curve",
    "fk_accuracy": "FK Accuracy",
    "long_passing": "Long Passing",
    "ball_control": "Ball Control",

    # movement
    "acceleration": "Acceleration",
    "sprint_speed": "Sprint Speed",
    "agility": "Agility",
    "reactions": "Reactions",
    "balance": "Balance",

    # power
    "shot_power": "Shot Power",
    "jumping": "Jumping",
    "stamina": "Stamina",
    "strength": "Strength",
    "long_shots": "Long Shots",

    # mentality
    "aggression": "Aggression",
    "interceptions": "Interceptions",
    "attacking_positioning": "Att. Positioning",
    "vision": "Vision",
    "penalties": "Penalties",
    "composure": "Composure",

    # defending
    "awareness": "Awareness",
    "standing_tackle": "Standing Tackle",
    "sliding_tackle": "Sliding Tackle",

    # goalkeeping
    "goalkeeper_diving": "GK Diving",
    "goalkeeper_handling": "GK Handling",
    "goalkeeper_kicking": "GK Kicking",
    "goalkeeper_positioning": "GK Positioning",
    "goalkeeper_reflexes": "GK Reflexes",
}

def load_players_df():
    players_df = pd.read_csv("datasets/players.csv")
    players_df = players_df[players_df["gender"]=="Men's Football"]
    players_df = players_df.drop(columns=["edition", "snapshot_date", "gender"])
    no_common_name = players_df["first_name"] + " " + players_df["last_name"]
    players_df["name"] = players_df["common_name"].fillna(no_common_name)
    players_df = players_df.drop(columns=["first_name", "last_name", "common_name"])
    players_df["name"] = players_df["name"].map(unidecode)
    return players_df

@dataclass
class Stats:
    # attacking
    crossing: int
    finishing: int
    heading: int
    short_passing: int
    volleys: int

    # skill
    dribbling: int
    curve: int
    fk_accuracy: int
    long_passing: int
    ball_control: int

    # movement
    acceleration: int
    sprint_speed: int
    agility: int
    reactions: int
    balance: int

    # power
    shot_power: int
    jumping: int
    stamina: int
    strength: int
    long_shots: int

    # mentality
    aggression: int
    interceptions: int
    attacking_positioning: int
    vision: int
    penalties: int
    composure: int

    # defending
    awareness: int
    standing_tackle: int
    sliding_tackle: int

    # goalkeeping
    goalkeeper_diving: int
    goalkeeper_handling: int
    goalkeeper_kicking: int
    goalkeeper_positioning: int
    goalkeeper_reflexes: int

@dataclass
class Player:
    name: str
    club: str
    league: str
    nationality: str
    overall_rating: str
    position: str
    stats: Stats
    
def get_players_object_list(players_df):
    players = []
    for index, row in players_df.iterrows():
        stats = Stats(
            # attacking
            crossing=row["attacking_crossing"],
            finishing=row["attacking_finishing"],
            heading=row["attacking_heading_accuracy"],
            short_passing=row["attacking_short_passing"],
            volleys=row["attacking_volleys"],

            # skill
            dribbling=row["skill_dribbling"],
            curve=row["skill_curve"],
            fk_accuracy=row["skill_fk_accuracy"],
            long_passing=row["skill_long_passing"],
            ball_control=row["skill_ball_control"],

            # movement
            acceleration=row["movement_acceleration"],
            sprint_speed=row["movement_sprint_speed"],
            agility=row["movement_agility"],
            reactions=row["movement_reactions"],
            balance=row["movement_balance"],

            # power
            shot_power=row["power_shot_power"],
            jumping=row["power_jumping"],
            stamina=row["power_stamina"],
            strength=row["power_strength"],
            long_shots=row["power_long_shots"],

            # mentality
            aggression=row["mentality_aggression"],
            interceptions=row["mentality_interceptions"],
            attacking_positioning=row["mentality_positioning"],
            vision=row["mentality_vision"],
            penalties=row["mentality_penalties"],
            composure=row["mentality_composure"],

            # defending
            awareness=row["defending_awareness"],
            standing_tackle=row["defending_standing_tackle"],
            sliding_tackle=row["defending_sliding_tackle"],

            # goalkeeping
            goalkeeper_diving=row["goalkeeping_diving"],
            goalkeeper_handling=row["goalkeeping_handling"],
            goalkeeper_kicking=row["goalkeeping_kicking"],
            goalkeeper_positioning=row["goalkeeping_positioning"],
            goalkeeper_reflexes=row["goalkeeping_reflexes"],
        )

        player = Player(
            row["name"],
            row["club"],
            row["league"],
            row["nationality"],
            row["overall_rating"],
            row["position"],
            stats
        )
        players.append(player)
    return players

def initialise_data():
    players_df = load_players_df()
    players = get_players_object_list(players_df)
    return players

def get_selected_difficulty_dict(user_difficulty):
    for i in DIFFICULTIES:
        if i["difficulty"] == user_difficulty:
            return i

def get_difficulties_list():
    difficulties_list = []
    for i in DIFFICULTIES:
        difficulties_list.append(i["difficulty"])
    return difficulties_list

def filter_players_by_difficulty(players_list, selected_difficulty):
    players_list_copy = players_list.copy()
    for i in range(0, len(players_list), 1):
        if not selected_difficulty["min_rating_cutoff"] <= players_list[i].overall_rating <= selected_difficulty["max_rating_cutoff"]:
            players_list_copy.remove(players_list[i])    
    return players_list_copy


def filter_players_by_goalkeeper(players_list, goalkeeper_choice):
    players_list_copy = players_list.copy()

    # If exclude goalkeeper, filter out goalkeepers from the list
    if goalkeeper_choice == EXCLUDE_GK:
        for i in range(0, len(players_list), 1):
            if players_list[i].position == "GK":
                players_list_copy.remove(players_list[i])

    return players_list_copy


def choose_random_player(players_list, goalkeeper_choice):
    # Chooses a random player
    random_player_index = random.randint(0, len(players_list)-1)
    selected_player = players_list[random_player_index]

    # If include goalkeeper, include all player stats
    if goalkeeper_choice == INCLUDE_GK:
        selected_stats = random.sample(fields(Stats), TOTAL_NUMBER_OF_STATS)

    # If exclude goalkeeper, exclude all goalkeeper stats
    elif goalkeeper_choice == EXCLUDE_GK:
        exclude = ["goalkeeper_diving", "goalkeeper_handling", "goalkeeper_kicking", "goalkeeper_positioning", "goalkeeper_reflexes"]
        options = []
        for field in fields(Stats):
            if field.name not in exclude:
                options.append(field)
        selected_stats = random.sample(options, TOTAL_NUMBER_OF_STATS)

    # Adds the randomly chosen player's stats to the selected stats dictionary
    selected_stats_dict = {}
    for field in selected_stats:
        selected_stats_dict[field.name] = getattr(selected_player.stats, field.name)

    # Converts dict into list
    selected_stats = list(selected_stats_dict.items())

    return selected_player, selected_stats


def get_user_answer(user_input, selected_player):
    return user_input.strip().upper() == selected_player.name.strip().upper()


def format_list(current_stats):
    formatted_list = []
    for stat, value in current_stats:
        formatted = (DISPLAY_NAMES.get(stat, stat), value)
        if formatted not in formatted_list:
            formatted_list.append(formatted)
    return formatted_list


def start_game(difficulty, goalkeeper_choice, players_list):
    # Get randomly selected players and stats
    players_filtered_difficulty = filter_players_by_difficulty(players_list, difficulty)
    players_filtered_goalkeeper = filter_players_by_goalkeeper(players_filtered_difficulty, goalkeeper_choice)
    selected_player, selected_stats = choose_random_player(players_filtered_goalkeeper, goalkeeper_choice)

    # Build initial stats
    initial_stats = selected_stats[:INITIAL_NUMBER_OF_STATS]
    remaining_stats = selected_stats[INITIAL_NUMBER_OF_STATS:]
    current_stats = []
    current_stats.append(('overall_rating', selected_player.overall_rating))
    current_stats.extend(initial_stats)

    current_stats = format_list(current_stats)

    # initalise current guess and current number of stats
    current_guess = 0
    current_number_of_stats = INITIAL_NUMBER_OF_STATS

    return selected_player, current_stats, remaining_stats, current_guess, current_number_of_stats


def main_logic(user_input, selected_player, current_stats, remaining_stats, current_guess, current_number_of_stats):

    END_MESSAGE =  f"The player was {selected_player.name}."

    answer_is_correct = get_user_answer(user_input, selected_player)

    # Correct guess
    if answer_is_correct:
        return WIN_STATUS, current_stats, current_guess, END_MESSAGE

    # incorrect guess
    else:
        current_guess += 1

    if current_guess < TOTAL_NUMBER_OF_ATTEMPTS:
    # Incorrect guess
        if current_number_of_stats < TOTAL_NUMBER_OF_STATS:
            current_stats.append(remaining_stats[current_number_of_stats - INITIAL_NUMBER_OF_STATS])
            current_number_of_stats += 1

            # hints to add after x number of guesses
            if current_number_of_stats == 10:
                current_stats.append(('position', selected_player.position))
        
            elif current_number_of_stats == 12:
                current_stats.append(('nationality', selected_player.nationality))
        
            elif current_number_of_stats == 14:
                current_stats.append(('league', selected_player.league))
        
            elif current_number_of_stats == 16:
                current_stats.append(('club', selected_player.club))

            current_stats = format_list(current_stats)
            return None, current_stats, current_guess, current_number_of_stats

        # Final guesses after all stats have been added 
        else:
            return None, current_stats, current_guess, current_number_of_stats

    # Maximum guesses reached: current_guess > TOTAL_NUMBER_OF_ATTEMPTS
    else:
        return LOSE_STATUS, current_stats, current_guess, END_MESSAGE