

from amsterdam_quiz import  ask_questions, check_answers, calculate_percentage
     
results = []


for question, answer in ask_questions():
        user_answer = input (question)

        while user_answer not in ("A", "B"):
            print("I don't understand your input, please try again")
            user_answer = input(question)


        is_correct = user_answer == answer
        results.append(is_correct)
        print()
        print (check_answers (is_correct, answer))
        print()


print(f"Your score is {round(calculate_percentage(results))}% 🌷")