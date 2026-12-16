# 🎯 Quiz Game Using Python

A simple interactive Quiz Game developed using Python. The game asks multiple-choice questions related to Python, Artificial Intelligence, Data Structures, DBMS, SQL, and Computer Networks.

Players answer questions, earn points, and try to achieve the highest score.

## ✨ Features

- 10 multiple-choice questions.
- Questions stored in a separate JSON file.
- Random shuffling of questions.
- Random shuffling of answer options.
- Displays one question at a time.
- Checks answers and displays the correct answer if incorrect.
- Calculates final score and percentage.
- Displays a performance message based on the score.
- Saves the highest score in a text file.
- Option to play the quiz again.
- Handles invalid user input.

## 🛠️ Technologies Used

- Python
- JSON
- Random Module
- OS Module

## 📂 Project Structure

```text
Quiz-Game/
│
├── main.py
├── questions.json
├── highscore.txt
└── README.md
```

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/Deva5000/Quiz_game.git
```

### Step 2: Open the Project Folder

```bash
cd Quiz-Game
```

### Step 3: Run the Program

```bash
python main.py
```

No external Python libraries are required.

## 🎮 Sample Output

```text
================================
       WELCOME TO QUIZ GAME
================================

Previous High Score: 7

Question 1/10

Which data type is mutable in Python?

1. Tuple
2. String
3. List
4. Integer

Enter your answer (1-4): 3

Correct Answer!

================================
           QUIZ RESULT
================================

Total Questions: 10
Correct Answers: 8
Wrong Answers: 2
Final Score: 8 / 10
Percentage: 80.00%

Excellent Performance!

Congratulations! New High Score!

Do you want to play again? (yes/no):
```

*Sample output is for demonstration. Actual questions and options are shuffled.*

## 🏆 High Score System

The game stores the highest score in `highscore.txt`.

- The previous high score is displayed when the game starts.
- If the player achieves a higher score, the file is updated.
- The high score remains saved even after closing and restarting the game.

## 📚 Topics Covered

- Python Programming
- Data Structures
- Database Management Systems
- SQL
- Artificial Intelligence
- Machine Learning
- Computer Networks

## 👩‍💻 Author

**Devdatta Desai**