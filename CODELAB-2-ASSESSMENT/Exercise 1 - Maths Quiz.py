from tkinter import *
import random
import cv2 
from PIL import Image, ImageTk

score = 0
question = 0
attempt = 0
num1 = 0
num2 = 0
answer = 0
minimum = 0
maximum = 9

# Used AI for Reference for the Effects

HAPPY_EMOJIS = ["😀", "😄", "😁", "🥳", "😍", "🤩", "😎"]
SAD_EMOJIS = ["😢", "😭", "😞", "☹️", "😔"]

def showHappyEmojis():
    canvas.delete("fx")
    emojis = []

    for i in range(12):
        x = random.randint(30, 420)
        y = random.randint(500, 580)
        e = canvas.create_text(x, y, text=random.choice(HAPPY_EMOJIS),
                               font=("Segoe UI Emoji", 26), tags="fx")
        emojis.append([e, random.uniform(-14, -8)])

    animateHappyEmojis(emojis, 0)

def animateHappyEmojis(emojis, frame):
    if frame >= 28:
        canvas.delete("fx")
        return

    for e in emojis:
        canvas.move(e[0], 0, e[1])

    root.after(30, animateHappyEmojis, emojis, frame + 1)

def showSadEmojis():
    canvas.delete("fx")
    emojis = []

    for i in range(10):
        x = random.randint(30, 420)
        y = random.randint(-80, 0)
        e = canvas.create_text(x, y, text=random.choice(SAD_EMOJIS),
                               font=("Segoe UI Emoji", 26), tags="fx")
        emojis.append([e, random.uniform(5, 9)])

    animateSadEmojis(emojis, 0)

def animateSadEmojis(emojis, frame):
    if frame >= 45:
        canvas.delete("fx")
        return

    for e in emojis:
        canvas.move(e[0], 0, e[1])

    root.after(30, animateSadEmojis, emojis, frame + 1)

# Display menu
def displayMenu():
    clear()

    canvas.itemconfig(question_text, text="Choose Difficulty")
    canvas.itemconfig(feedback_text, text="")

    easy_button.pack(pady=(210, 5))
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
    canvas.delete("fx")

    randomInt()
    operation = decideOperation()

    if operation == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2

    canvas.itemconfig(
        question_text,
        text="Question " + str(question + 1) + " of 10\n\n"
        + str(num1) + " " + operation + " " + str(num2) + " = ?"
    )
    answer_box.delete(0, END)
    canvas.itemconfig(feedback_text, text="Enter your answer")

    answer_box.pack(pady=(210, 10))
    submit_button.pack(pady=5)

# Check answer
def isCorrect():
    global score, attempt, question

    try:
        user_answer = int(answer_box.get())
    except ValueError:
        canvas.itemconfig(feedback_text, text="Please enter a number!")
        return

    attempt = attempt + 1

    if user_answer == answer:

        if attempt == 1:
            score = score + 10
            canvas.itemconfig(feedback_text, text="Correct! +10 points")
        else:
            score = score + 5
            canvas.itemconfig(feedback_text, text="Correct! +5 points")

        showHappyEmojis()

        question = question + 1

        if question == 10:
            root.after(1000, displayResults)
        else:
            root.after(1000, displayProblem)

    else:
        showSadEmojis()

        if attempt == 1:
            canvas.itemconfig(feedback_text, text="Wrong! Try again")
            answer_box.delete(0, END)
        else:
            canvas.itemconfig(
                feedback_text,
                text="Wrong! The answer is " + str(answer)  
            )
            question = question + 1

            if question == 10:
                root.after(1500, displayResults)
            else:
                root.after(1500, displayProblem)

    canvas.itemconfig(score_text, text="Score:" + str(score) + "/100")

# Display results
def displayResults():
    clear()

    canvas.itemconfig(
        question_text,
        text="QUIZ FINISHED!\n\nYour Score:"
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

    canvas.itemconfig(feedback_text, text="Your Grade:" + grade)

    replay_button.pack(pady=(210, 10))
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
    canvas.itemconfig(score_text, text="")
    canvas.delete("fx")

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
    canvas.itemconfig(score_text, text="Score: 0/100")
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

# Video background
video = cv2.VideoCapture("dino_run (1).mp4")

if not video.isOpened():
    print("Video could not be opened!")
else:
    print("Video opened successfully!")

canvas = Canvas(root, width=450, height=500)
canvas.place(x=0, y=0, relwidth=1, relheight=1)
canvas.tk.call("lower", canvas._w)

bg_image = None
video_image = canvas.create_image(0, 0, anchor=NW)

# Label
title_text = canvas.create_text(
    225, 40,
    text="MATHS QUIZ",
    font=("Comic Sans MS", 22, "bold"),
    fill="black",
    justify="center",
    width=420
)

question_text = canvas.create_text(
    225, 110,
    text="Choose Difficulty",
    font=("Comic Sans MS", 16, "bold"),
    fill="black",
    justify="center",
    width=420
)

feedback_text = canvas.create_text(
    225, 190,
    text="",
    font=("Comic Sans MS", 12),
    fill="black"
)

score_text = canvas.create_text(
    225, 465,
    text="",
    font=("Comic Sans MS", 12, "bold"),
    fill="black"
)

def playVideo():
    global bg_image

    ret, frame = video.read()
    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (450, 500))

        img = Image.fromarray(frame)
        bg_image = ImageTk.PhotoImage(img)

        canvas.itemconfig(video_image, image=bg_image)

    else:
        video.set(cv2.CAP_PROP_POS_FRAMES, 0)

    root.after(30, playVideo)

playVideo()

# Difficulty buttons
easy_button = Button(
    root,
    text="Easy",
    font=("Comic Sans MS", 12),
    width=20,
    command=chooseEasy,
)
moderate_button = Button(
    root,
    text="Moderate",
    font=("Comic Sans MS", 12),
    width=20,
    command=chooseModerate,
    bg=("grey")
)
advanced_button = Button(
    root,
    text="Advanced",
    font=("Comic Sans MS", 12),
    width=20,
    command=chooseAdvanced,
    bg=("black"),
    fg=("white")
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