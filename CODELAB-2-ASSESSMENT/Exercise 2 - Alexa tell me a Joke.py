from tkinter import *
import random
import cv2 
from PIL import Image, ImageTk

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
        canvas.itemconfig(question_text, text="No jokes found!")
        canvas.itemconfig(answer_text, text="")
        return

    joke = random.choice(jokes)

    canvas.itemconfig(question_text, text=joke[0])
    punchline = joke[1]

    canvas.itemconfig(answer_text, text="")

# Show the punchline
def showPunchline():
    canvas.itemconfig(answer_text, text=punchline)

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

# Video background
video = cv2.VideoCapture("joke_background_fullscreen.mp4")

if not video.isOpened():
    print("Video could not be opened!")
else:
    print("Video opened successfully!")

canvas = Canvas(window, width=450, height=500)
canvas.place(x=0, y=0, relwidth=1, relheight=1)
canvas.tk.call("lower", canvas._w)

bg_image = None
video_image = canvas.create_image(0, 0, anchor=NW)

# Title 
title_text = canvas.create_text(
    250, 40,
    text="ALEXA TELL ME A JOKE",
    font=("Comic Sans MS", 20, "bold")
)

def playVideo():
    global bg_image

    ret, frame = video.read()
    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (900, 500))

        img = Image.fromarray(frame)
        bg_image = ImageTk.PhotoImage(img)

        canvas.itemconfig(video_image, image=bg_image)

    else:
        video.set(cv2.CAP_PROP_POS_FRAMES, 0)

    window.after(30, playVideo)

playVideo()

# Joke question
question_text = canvas.create_text(
    250, 115,
    text="Press the button to hear a joke!",
    font=("Comic Sans MS", 14, "bold"),
    width=450,
    justify="center"
)

# Joke punchline
answer_text = canvas.create_text(
    250, 190,
    text="",
    font=("Comic Sans MS", 14, "bold"),
    width=450,
    justify="center"
)

# Buttons
Button(
    window,
    text="Alexa tell me a Joke",
    font=("Comic Sans MS", 12),
     bg=("Yellow"),
    command=tellJoke
).pack(pady=(230, 5))

Button(
    window,
    text="Show Punchline",
    font=("Comic Sans MS", 12),
     bg=("#F4C347"),
    command=showPunchline
).pack(pady=5)

Button(
    window,
    text="Next Joke",
    font=("Comic Sans MS", 12),
     bg=("pink"),
    command=nextJoke
).pack(pady=5)

Button(
    window,
    text="Quit",
    font=("Comic Sans MS", 12),
     bg=("#ff6767"),
    command=quitProgram
).pack(pady=5)

# Run the program
window.mainloop()