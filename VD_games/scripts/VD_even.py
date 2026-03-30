from VD_games.engine import run_game
from VD_games.games.vd_even import get_game


def main():
    description, get_question_and_answer = get_game()
    run_game(description, get_question_and_answer)
