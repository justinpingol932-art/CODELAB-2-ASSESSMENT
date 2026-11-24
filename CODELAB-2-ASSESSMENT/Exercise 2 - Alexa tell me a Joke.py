from tkinter import *
import random

# Read jokes from the file
jokes = []

file = open("randomJokes.txt", "r")

for line in file:
    parts = line.strip().split("?", 1)

    if len(parts) == 2:
        setup = parts[0] + "?"
        punchline = parts[1]

        jokes.append((setup, punchline))

file.close()

# Store the punchline
punchline = ""

# Display a random joke
def tellJoke():
    global punchline

    if len(jokes) == 0:
        question_label.config(text="No jokes found!")
        answer_label.config(text="")
        return

    joke = random.choice(jokes)

    question_label.config(text=joke[0])
    punchline = joke[1]

    answer_label.config(text="")

# Show the punchline
def showPunchline():
    answer_label.config(text=punchline)

# Display the next joke
def nextJoke():
    tellJoke()

# Close the program
def quitProgram():
    window.destroy()

# Create the window
window = Tk()
window.title("Alexa Tell Me a Joke")
window.geometry("500x450")
window.config(bg="white")

# Title
title = Label(
    window,
    text="ALEXA TELL ME A JOKE",
    font=("Comic Sans MS", 20, "bold"),
    bg="white"
)
title.pack(pady=20)

# Joke question
question_label = Label(
    window,
    text="Press the button to hear a joke!",
    font=("Comic Sans MS", 14),
    bg="white",
    wraplength=450
)
question_label.pack(pady=20)

# Joke punchline
answer_label = Label(
    window,
    text="",
    font=("Comic Sans MS", 14, "bold"),
    bg="white",
    wraplength=450
)
answer_label.pack(pady=15)

# Buttons
Button(
    window,
    text="Alexa tell me a Joke",
    font=("Comic Sans MS", 12),
    command=tellJoke
).pack(pady=5)

Button(
    window,
    text="Show Punchline",
    font=("Comic Sans MS", 12),
    command=showPunchline
).pack(pady=5)

Button(
    window,
    text="Next Joke",
    font=("Comic Sans MS", 12),
    command=nextJoke
).pack(pady=5)

Button(
    window,
    text="Quit",
    font=("Comic Sans MS", 12),
    command=quitProgram
).pack(pady=5)

# Run the program
window.mainloop()
