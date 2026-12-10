# Create questions Function
def ask_questions():
    return [
            ("1. Which country is Amsterdam in? 🌎\n\n A) Holland?\n B) The Netherlands?\n\n Type A or B: ", "B"),
            ("2. What is the capital of the Netherlands? 🚲\n\n A) Amsterdam\n B) Rotterdam\n\n Type A or B: ", "A"),
            ("3. Which famous painter has a museum in Amsterdam? 🎨\n\n A) Vincent van Gogh\n B) Claude Monet\n\n Type A or B: ", "A"),
            ("4. What is Amsterdam best known for having lots of?\n\n A) Canals 🛶\n B) Volcanoes 🌋\n\n Type A or B: ", "A")
       ]


# Check if answers are correct function
def check_answers (is_correct, answer):
    if is_correct:
        return "Well done! 🎉"
    else: 
        return f"Incorrect ❌ The correct answer is {answer}" 



# Calculate a percentage score function
def calculate_percentage (results):
    return sum(results) / len(results)*100 