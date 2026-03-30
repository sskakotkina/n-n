import random


def get_question_and_answer():
    number = random.randint(1, 100)
    correct_answer = "yes" if number % 2 == 0 else "no"
    return str(number), correct_answer


def get_game():
    description = 'Answer "yes" if the number is even, otherwise answer "no".'
    return description, get_question_and_answer
