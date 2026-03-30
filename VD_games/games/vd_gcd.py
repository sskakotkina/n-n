import math
import random


def get_question_and_answer():
    number1 = random.randint(1, 100)
    number2 = random.randint(1, 100)

    question = f"{number1} {number2}"
    correct_answer = str(math.gcd(number1, number2))

    return question, correct_answer


def get_game():
    description = "Find the greatest common divisor of given numbers."
    return description, get_question_and_answer
