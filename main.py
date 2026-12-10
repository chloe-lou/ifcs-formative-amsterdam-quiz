
"""Amsterdam quiz: asks the questions, checks the answers and shows a score."""
from amsterdam_quiz import  ask_questions, check_answers, calculate_percentage

# Stores True/False for each question so the score can be calculated at the end     
results = []


for question, answer in ask_questions():
        user_answer = input (question)

        # Keep asking the same question until the player types A or B
        while user_answer not in ("A", "B"):
            print("I don't understand your input, please try again")
            user_answer = input(question)

        # Record whether this answer was correct for the final score
        is_correct = user_answer == answer
        results.append(is_correct)

        # Blank lines make the feedback easier to read
        print()
        print (check_answers (is_correct, answer))
        print()

# Runs once after all questions have been answered
print(f"Your score is {round(calculate_percentage(results))}% 🌷")