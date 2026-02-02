# 🎩 Probability Calculator Project
## 📌 Project Overview

This project estimates the probability of drawing specific colored balls from a hat using random simulation.
Instead of solving the problem using complex mathematics, the program performs thousands of random experiments to calculate an approximate probability.

The project is implemented entirely in Python and follows object-oriented programming principles.

---
## 🔗 Table of Contents

- [Project Overview](project-overview)
- [How the Project Works](how-the-project-works)
- [Project Structure](project-structure)
- [Features](feature)
- [Example Problem](example-problem)
- [Code Explanation](code-explanation)
- [Technologies Used](technologies-used)
- [Key Python Concepts Used](key-python-concepts-used)
- [Author](author)

---

## 🧠 How the Project Works

* A Hat contains balls of different colors.
* Balls are drawn randomly without replacement.
* An experiment is repeated many times.
* The probability is calculated based on how often the expected balls appear.

---

## 🗂️ Project Structure
Probability-Calculator/


├── main.py        # Main Python code

├── README.md      # Project documentation

---

## 🧱 Features

- Object-oriented design using a `Hat` class
- Random ball selection without replacement
- Supports any number of colors
- Uses simulation to estimate probability
- Accurate results with higher experiment count

---

## 🧪 Example Problem

What is the probability of drawing at least 2 red balls and 1 green ball when 5 balls are drawn from a hat containing:

* 6 black balls
* 4 red balls
* 3 green balls

---

## 🧾 Code Explanation
### 1️⃣ Hat Class

* Initializes the hat with balls of different colors
* Stores balls in a list called contents
* Randomly draws balls using the draw() method

## 2️⃣ experiment Function

* Repeats the drawing process many times
* Counts successful experiments
* Returns probability as a decimal value

---
▶️ Example Usage

hat = Hat(black=6, red=4, green=3)

probability = experiment(

    hat=hat,
    expected_balls={'red': 2, 'green': 1},
    num_balls_drawn=5,
    num_experiments=2000
)

print(probability)

### Sample Output
0.356

The value changes slightly every run because the experiment is random.

---

## 🛠️ Technologies Used

- Python 
- random module
- copy module

---

## 🧠 Key Python Concepts Used

- Classes and Objects
- Lists and Dictionaries
- Random sampling
- Deep Copy
- Looping and condition checking

---

## 👨‍💻 Author

**Ranjan Singh**

📧Email: singhranjano602@gmail.com

🔗[linkedIn](https://www.linkedin.com/in/ranjan-singh-699735354/)