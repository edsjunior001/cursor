# Python Quiz Chatbot API

This project provides a simple RESTful API for a Python quiz chatbot, built using FastAPI. It allows a frontend application to fetch quiz questions and submit answers for validation.

## Endpoints

### 1. Get All Questions

- **URL:** `/questions`
- **Method:** `GET`
- **Description:** Retrieves a list of all quiz questions. The answers and feedback are not included in this response to prevent exposure of correct answers to the client.
- **Response:**
```json
[
  {
    "question": "What is the primary purpose of the `print()` function in Python?",
    "options": [
      "A. To display output to the console",
      "B. To get user input",
      "C. To define a new variable",
      "D. To perform mathematical calculations"
    ]
  },
  // ... more questions ...
]
```

### 2. Submit Answer

- **URL:** `/submit_answer`
- **Method:** `POST`
- **Description:** Submits a user's answer to a specific question and receives feedback on whether the answer was correct.
- **Request Body:**
```json
{
  "question_index": 0,
  "selected_option": "A"
}
```
  - `question_index`: The 0-based index of the question being answered.
  - `selected_option`: The option selected by the user (e.g., "A", "B", "C", "D").
- **Response (Correct Answer):**
```json
{
  "is_correct": true,
  "feedback": "Correct! The `print()` function is used to display information on the console."
}
```
- **Response (Incorrect Answer):**
```json
{
  "is_correct": false,
  "feedback": "Incorrect. The `print()` function is used to display output to the console. Options B, C, and D describe other functionalities."
}
```
- **Response (Invalid Question Index):**
```json
{
  "error": "Invalid question index"
}
```

## How to Run the API

1.  **Install Dependencies:**

    First, ensure you have Python 3.7+ installed. Then install FastAPI and Uvicorn:

    ```bash
    pip install fastapi "uvicorn[standard]"
    ```

2.  **Run the Application:**

    Navigate to the directory containing `chatbot_api.py` and run the following command:

    ```bash
    uvicorn chatbot_api:app --reload
    ```

    The API will be available at `http://127.0.0.1:8000`. You can access the interactive API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

## Frontend Integration

A frontend application can consume this API by:

- Making a `GET` request to `/questions` to display all questions to the user.
- For each question, making a `POST` request to `/submit_answer` with the `question_index` and the `selected_option` to get immediate feedback.

## How to Run the Frontend

To view the frontend application, you need a simple web server to serve the static HTML, CSS, and JavaScript files. You can use Python's built-in HTTP server for this.

1.  **Navigate to the `frontend` directory:**

    ```bash
    cd frontend
    ```

2.  **Start a simple HTTP server:**

    ```bash
    python3 -m http.server 8001
    ```

    This will serve the frontend files at `http://localhost:8001`. Open this URL in your web browser to access the quiz chatbot interface.

    **Note:** Ensure your FastAPI backend is running before accessing the frontend, as the frontend will try to fetch questions from `http://127.0.0.1:8000/questions`.
