import json
import random
import os

QUESTION_FILE = "questions.json"
HIGHSCORE_FILE = "highscore.txt"


# Load questions
def load_questions():
    try:
        with open(QUESTION_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Questions file not found!")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return []


# Load high score
def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as file:
            try:
                return int(file.read())
            except ValueError:
                return 0
    return 0


# Save high score
def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as file:
        file.write(str(score))


# Start quiz
def start_quiz():

    highscore = load_highscore()

    print("\n================================")
    print("       WELCOME TO QUIZ GAME")
    print("================================")

    print("Previous High Score:", highscore)

    questions = load_questions()

    if not questions:
        return

    random.shuffle(questions)

    score = 0
    total = len(questions)

    for index, question in enumerate(questions, start=1):

        print(f"\nQuestion {index}/{total}")
        print(question["question"])

        options = question["options"].copy()
        random.shuffle(options)

        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

        while True:
            try:
                choice = int(input("Enter your answer (1-4): "))

                if 1 <= choice <= len(options):
                    break

                print("Invalid option! Try again.")

            except ValueError:
                print("Please enter a valid number.")

        selected_answer = options[choice - 1]
        correct_answer = question["answer"]

        if selected_answer == correct_answer:
            print("Correct Answer!")
            score += 1

        else:
            print("Wrong Answer!")
            print("Correct Answer:", correct_answer)

    # Display result
    percentage = (score / total) * 100

    print("\n================================")
    print("           QUIZ RESULT")
    print("================================")

    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Final Score:", score, "/", total)
    print(f"Percentage: {percentage:.2f}%")

    if percentage >= 80:
        print("Excellent Performance!")

    elif percentage >= 50:
        print("Good Job! Keep Practicing.")

    else:
        print("Keep Learning and Try Again!")

    # Update high score
    if score > highscore:
        print("\nCongratulations! New High Score!")
        save_highscore(score)

    else:
        print("\nPrevious High Score:", highscore)


# Play again option
def main():

    while True:
        start_quiz()

        play_again = input("\nDo you want to play again? (yes/no): ")
        if play_again.lower() not in ["yes", "y"]:
            print("\nThank you for playing!")
            break


if __name__ == "__main__":
    main()