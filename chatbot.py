questions = [
    {
        "question": "What is the primary purpose of the `print()` function in Python?",
        "options": [
            "A. To display output to the console",
            "B. To get user input",
            "C. To define a new variable",
            "D. To perform mathematical calculations",
        ],
        "answer": "B",
        "feedback": "Correct! The `print()` function is used to display information on the console.",
        "incorrect_feedback": "Incorrect. The `print()` function is used to display output to the console. Options A, C, and D describe other functionalities.",
    },
    {
        "question": "Which of the following data types is used to store a sequence of characters in Python?",
        "options": ["A. int", "B. float", "C. str", "D. bool"],
        "answer": "C",
        "feedback": "Correct! The `str` (string) data type is used to store text.",
        "incorrect_feedback": "Incorrect. The `str` data type is used for sequences of characters (text). `int` is for integers, `float` for decimal numbers, and `bool` for True/False values.",
    },
    {
        "question": "How do you start a single-line comment in Python?",
        "options": ["A. //", "B. /*", "C. #", "D. --"],
        "answer": "C",
        "feedback": "Correct! The `#` symbol is used to denote a single-line comment in Python.",
        "incorrect_feedback": "Incorrect. In Python, single-line comments begin with `#`. Other options are used in different programming languages.",
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. func", "D. define"],
        "answer": "B",
        "feedback": "Correct! The `def` keyword is used to define a function in Python.",
        "incorrect_feedback": "Incorrect. The `def` keyword is used to define functions in Python. Options A, C, and D are not valid Python keywords for this purpose.",
    },
]

def run_quiz():
    score = 0
    print("Welcome to the Python Quiz!")
    print("Answer the questions by typing A, B, C, or D. Type 'exit' to quit at any time.")

    for q_data in questions:
        print("\n" + q_data["question"])
        for option in q_data["options"]:
            print(option)

        user_answer = input("Your answer: ").strip().upper()

        if user_answer == 'EXIT':
            print("Exiting the quiz. Your final score is:", score)
            return

        if user_answer == q_data["answer"]:
            print(q_data["feedback"])
            score += 1
        else:
            print(q_data["incorrect_feedback"])
    
    print("\nQuiz finished! You answered", score, "out of", len(questions), "questions correctly.")

if __name__ == "__main__":
    while True:
        run_quiz()
