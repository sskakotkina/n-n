import random


def calculate(number1, number2, operator):
    if operator == "+":
        return number1 + number2
    if operator == "-":
        return number1 - number2
    return number1 * number2


def get_question_and_answer():
    number1 = random.randint(1, 50)
    number2 = random.randint(1, 50)
    operator = random.choice(["+", "-", "*"])

    question = f"{number1} {operator} {number2}"
    correct_answer = str(calculate(number1, number2, operator))

    return question, correct_answer


def get_game():
    description = "What is the result of the expression?"
    return description, get_question_and_answer
