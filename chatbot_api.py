from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

questions = [
    {
        "question": "What is the primary purpose of the `print()` function in Python?",
        "options": [
            "A. To display output to the console",
            "B. To get user input",
            "C. To define a new variable",
            "D. To perform mathematical calculations",
        ],
        "answer": "A", # Corrected answer
        "feedback": "Correct! The `print()` function is used to display information on the console.",
        "incorrect_feedback": "Incorrect. The `print()` function is used to display output to the console. Options B, C, and D describe other functionalities.",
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

@app.get("/questions", response_model=List[Dict])
async def get_questions():
    """Retrieve all quiz questions."""
    # Exclude the 'answer', 'feedback', and 'incorrect_feedback' from the response
    # to avoid exposing answers directly to the frontend.
    safe_questions = []
    for q in questions:
        safe_q = q.copy()
        safe_q.pop("answer", None)
        safe_q.pop("feedback", None)
        safe_q.pop("incorrect_feedback", None)
        safe_questions.append(safe_q)
    return safe_questions

class Answer(BaseModel):
    question_index: int
    selected_option: str

@app.post("/submit_answer")
async def submit_answer(answer: Answer):
    """Submit an answer to a question and get feedback."""
    if 0 <= answer.question_index < len(questions):
        q_data = questions[answer.question_index]
        if answer.selected_option.upper() == q_data["answer"]:
            return {"is_correct": True, "feedback": q_data["feedback"]}
        else:
            return {"is_correct": False, "feedback": q_data["incorrect_feedback"]}
    else:
        return {"error": "Invalid question index"}
