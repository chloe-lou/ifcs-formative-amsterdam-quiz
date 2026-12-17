# 🌷How well do you know Amsterdam? 🌷

A terminal quiz that tests your knowledge of Amsterdam. I created it to demonstrate the python functions and modular programming i have been learning in the Intensive Foundations of Computer Science module. 

---

# 📖 User Documentation

## What you need

- A computer with **Python 3.9 or later** installed. If you don't have it, download it from [python.org/downloads](https://www.python.org/downloads/) and follow the installer.
- Nothing else. The quiz uses no extra libraries.

## Playing the quiz

1. A question appears with two options, A and B (*Figure 1*).
2. Type **A** or **B** (capital letters) and press Enter.
3. If you are right, you'll see a congratulations message (*Figure 2*).
4. If you are wrong, you'll be told the correct answer (*Figure 3*).
5. If you type anything else, the quiz says it doesn't understand and asks the same question again (*Figure 4*).
6. After all 4 questions, your score is shown as a percentage (*Figure 5*).

*Figure 1: A question as displayed in the terminal*

<img width="345" height="140" alt="image" src="https://github.com/user-attachments/assets/8e6a6fda-c147-4434-8657-8d33a8cd4e66" /> 

*Figure 2: Correct answer feedback* 

<img width="106" height="21" alt="image" src="https://github.com/user-attachments/assets/64f1d8be-02ad-473b-83cd-2428ff753ad8" />

*Figure 3: Incorrect answer feedback* 

<img width="322" height="21" alt="image" src="https://github.com/user-attachments/assets/d74b0153-d20e-45fb-9cfd-0217b28be885" />

*Figure 4: Message shown for invalid input*

<img width="444" height="152" alt="image" src="https://github.com/user-attachments/assets/3b875e0e-21a3-4de6-a603-76153fdcf78a" />

*Figure 5: Final score*

<img width="186" height="21" alt="image" src="https://github.com/user-attachments/assets/a74a53ed-1b49-42c2-b2fa-48e5b8c10617" />

---

# 💻 Technical Documentation

## Requirements
Python 3.9 or later. 

## Code structure

| File | Purpose |
| --- | --- |
| `main.py` | Runs the quiz: loops through the questions, gets and validates input, records results and prints the score |
| `amsterdam_quiz.py` | Module containing the quiz functions, imported by `main.py` |

## Functions

| Function | Description |
| --- | --- |
| `ask_questions` | Returns a list of `(question_text, correct_answer)` tuples. |
| `check_answers` | Takes whether the player was correct and the right answer, and returns a feedback message. |
| `calculate_percentage` | Takes the list of True/False results and returns the score as a percentage. |

## How it works
`main.py` loops over the tuples from `ask_questions()`. For each one, it displays the question, reads the player's answer and compares it with the correct answer. The True/False outcome is stored in a `results` list, and `check_answers` turns it into a message. When the loop ends, `calculate_percentage(results)` produces the final score.

---

# 👩🏼‍🦰 Author

I'm [Chloe](https://github.com/chloe-lou) and I am in my first year of the Northeastern University Data Science Apprenticeship. I have worked for Skydance (formerly Paramount, Viacom) for 12+ years in various Business Intelligence roles, gathering all technical knowledge on the job. I am looking forward to developing a deeper technical foundation and a qualification in Data Science. 

---

# 💭 Feedback

Please provide me with your feedback. As a complete novice to Python and github, i welcome all feedback and constructive criticism. Please help me to improve in the discussion ‪‪❤︎
