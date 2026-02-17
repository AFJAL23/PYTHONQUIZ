import time
import os


RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

questions = (
    "How many days are there in a week?",
    "How many days are there in a leap year?",
    "What is the size of integer in byte?",
    "Afjal is best! How much do you agree with it?",
    "How many letters are there in an alphabet?",
    "What is the highest winning prize of KBC?"
)

options = (
    ("A. 10", "B. 7", "C. 11", "D. 21"),
    ("A. 143", "B. 169", "C. 366", "D. 980"),
    ("A. 10", "B. 8", "C. 6", "D. 4"),
    ("A. 100%", "B. 10%", "C. 79%", "D. 89%"),
    ("A. 19", "B. 26", "C. 52", "D. 72"),
    ("A. 150rs", "B. 7crore", "C. 5lakh", "D. 1crore")
)

answers = ("B", "C", "D", "A", "B", "B")

guesses = []
score = 0
TIME_LIMIT = 10

for i, question in enumerate(questions):

    clear_screen() 

    print(CYAN + "------ QUIZ GAME ------" + RESET)
    print()

    print(RED + f"Q{i+1}. {question}" + RESET)
    print()

    for option in options[i]:
        print(option)

    print()
    print(f"You have {TIME_LIMIT} seconds to answer.")

    # Timer start
    start_time = time.time()

    guess = input("Enter answer (A/B/C/D): ").upper()

    # Timer end
    time_taken = time.time() - start_time

    if time_taken > TIME_LIMIT:
        print(RED + "⏰ Time Up! Answer counted wrong." + RESET)
        guess = " "

    guesses.append(guess)

    if guess == answers[i]:
        score += 1
        print(GREEN + " Correct!" + RESET)
    else:
        print(RED + f" Wrong! Correct answer: {answers[i]}" + RESET)

    print(f"Time taken: {round(time_taken,2)} sec")

    time.sleep(2)   

clear_screen()

print(YELLOW + "------ FINAL RESULT ------" + RESET)
print()

print(YELLOW + f"Score: {score}/{len(questions)}" + RESET)

percentage = (score / len(questions)) * 100
print(YELLOW + f"Percentage: {round(percentage,2)}%" + RESET)

print()

if percentage >= 80:
    print(GREEN + "Excellent!" + RESET)
elif percentage >= 50:
    print(CYAN + "Good Attempt!" + RESET)
else:
    print(RED + "Need Improvement!" + RESET)
