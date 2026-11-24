from tkinter import *
import random

score = 0
question = 0
attempt = 0
num1 = 0
num2 = 0
answer = 0
minimum = 0
maximum = 9

# Display menu
def displayMenu():
    clear()

    question_label.config(text="Choose Difficulty")

    easy_button.pack(pady=5)
    moderate_button.pack(pady=5)
    advanced_button.pack(pady=5)

# Generate random numbers
def randomInt():
    global num1, num2

    num1 = random.randint(minimum, maximum)
    num2 = random.randint(minimum, maximum)

# Choose addition or subtraction
def decideOperation():
    return random.choice(["+", "-"])

# Display question
def displayProblem():
    global answer, attempt

    attempt = 0

    randomInt()
    operation = decideOperation()

    if operation == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2

    question_label.config(
        text="Question " + str(question + 1) + " of 10\n\n"
        + str(num1) + " " + operation + " " + str(num2) + " = ?"
    )
    answer_box.delete(0, END)
    feedback_label.config(text="Enter your answer")

    answer_box.pack(pady=10)
    submit_button.pack(pady=5)

# Check answer
def isCorrect():
    global score, attempt, question

    try:
        user_answer = int(answer_box.get())
    except ValueError:
        feedback_label.config(text="Please enter a number!")
        return

    attempt = attempt + 1

    if user_answer == answer:

        if attempt == 1:
            score = score + 10
            feedback_label.config(text="Correct! +10 points")
        else:
            score = score + 5
            feedback_label.config(text="Correct! +5 points")

        question = question + 1

        if question == 10:
            root.after(1000, displayResults)
        else:
            root.after(1000, displayProblem)

    else:
        if attempt == 1:
            feedback_label.config(text="Wrong! Try again")
            answer_box.delete(0, END)
        else:
            feedback_label.config(
                text="Wrong! The answer is " + str(answer)
            )

            question = question + 1

            if question == 10:
                root.after(1500, displayResults)
            else:
                root.after(1500, displayProblem)

    score_label.config(text="Score: " + str(score) + "/100")

# Display results
def displayResults():
    clear()

    question_label.config(
        text="QUIZ FINISHED!\n\nYour Score: "
        + str(score) + "/100"
    )

    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    feedback_label.config(text="Your Grade: " + grade)

    replay_button.pack(pady=10)
    exit_button.pack(pady=5)

# Clear buttons
def clear():
    easy_button.pack_forget()
    moderate_button.pack_forget()
    advanced_button.pack_forget()
    answer_box.pack_forget()
    submit_button.pack_forget()
    replay_button.pack_forget()
    exit_button.pack_forget()
    score_label.pack_forget()

# Easy difficulty
def chooseEasy():
    global minimum, maximum
    minimum = 0
    maximum = 9
    startQuiz()

# Moderate difficulty
def chooseModerate():
    global minimum, maximum
    minimum = 10
    maximum = 99
    startQuiz()

# Advanced difficulty
def chooseAdvanced():
    global minimum, maximum
    minimum = 1000
    maximum = 9999
    startQuiz()

# Start quiz
def startQuiz():
    global score, question

    score = 0
    question = 0

    clear()
    score_label.config(text="Score: 0/100")
    score_label.pack(pady=10)

    displayProblem()

# Play again
def playAgain():
    displayMenu()

# Exit program
def exitGame():
    root.destroy()

# Create window
root = Tk()
root.title("Maths Quiz")
root.geometry("450x500")
root.config(bg="white")

# Title
title_label = Label(
    root,
    text="MATHS QUIZ",
    font=("Comic Sans MS", 22, "bold"),
    bg="white",
    fg="black"
)
title_label.pack(pady=20)
# Question label
question_label = Label(
    root,
    text="Choose Difficulty",
    font=("Comic Sans MS", 16, "bold"),
    bg="white",
    fg="black"
)
question_label.pack(pady=20)

# Difficulty buttons
easy_button = Button(
    root,
    text="Easy",
    font=("Comic Sans MS", 12),
    width=20,
    command=chooseEasy
)
moderate_button = Button(
    root,
    text="Moderate",
    font=("Comic Sans MS", 12),
    width=20,
    command=chooseModerate
)
advanced_button = Button(
    root,
    text="Advanced",
    font=("Comic Sans MS", 12),
    width=20,
    command=chooseAdvanced
)
# Answer entry
answer_box = Entry(
    root,
    font=("Comic Sans MS", 16),
    justify="center"
)
# Submit button
submit_button = Button(
    root,
    text="Submit Answer",
    font=("Comic Sans MS", 12, "bold"),
    command=isCorrect
)
# Feedback label
feedback_label = Label(
    root,
    text="",
    font=("Comic Sans MS", 12),
    bg="white",
    fg="black"
)
feedback_label.pack(pady=10)
# Score label
score_label = Label(
    root,
    text="",
    font=("Comic Sans MS", 12, "bold"),
    bg="white",
    fg="black"
)
# Replay button
replay_button = Button(
    root,
    text="Play Again",
    font=("Comic Sans MS", 12),
    width=20,
    command=playAgain
)
# Exit button
exit_button = Button(
    root,
    text="Exit",
    font=("Comic Sans MS", 12),
    width=20,
    command=exitGame
)
# Display menu
displayMenu()
# Run program
root.mainloop()
