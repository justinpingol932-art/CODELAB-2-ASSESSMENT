from tkinter import *
from tkinter import messagebox, simpledialog
import cv2 
from PIL import Image, ImageTk

# Read student records from file
students = []

with open("studentMarks.txt", "r") as file:
    lines = file.readlines()

for line in lines[1:]:
    students.append(line.strip().split(","))

# Calculate marks and grade
def calculate(student):
    coursework = int(student[2]) + int(student[3]) + int(student[4])
    exam = int(student[5])

    total = coursework + exam
    percentage = total / 160 * 100

    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    return coursework, total, percentage, grade

# Save student records
def saveFile():
    with open("studentMarks.txt", "w") as file:
        file.write(str(len(students)) + "\n")

        for student in students:
            file.write(",".join(student) + "\n")

# Clear all widgets from a frame
def clearFrame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

# View all students
def viewAll():
    clearFrame(recordsFrame)

    headings = ["Student Number", "Name", "Coursework",
                "Exam", "Percentage", "Grade"]

    for column, heading in enumerate(headings):
        Label(recordsFrame, text=heading,
              font=("Arial", 10, "bold"),
              padx=10, pady=8).grid(row=0, column=column)

    totalPercentage = 0

    for row, student in enumerate(students):
        coursework, total, percentage, grade = calculate(student)

        totalPercentage += percentage

        values = [student[0], student[1], coursework,
                  student[5], round(percentage, 2), grade]

        for column, value in enumerate(values):
            Label(recordsFrame, text=value,
                  padx=10, pady=5).grid(row=row + 1, column=column)

    # Calculate class average
    average = totalPercentage / len(students) if students else 0

    canvas.itemconfig(statsText,
                      text="Number of Students: " + str(len(students)) +
                           "      Class Average: " + str(round(average, 2)) + "%")

    showAllFrame()

# View one student
def viewOne():
    clearFrame(resultFrame)

    code = entry.get().lower()

    for student in students:
        if student[0] == code or student[1].lower() == code:

            coursework, total, percentage, grade = calculate(student)

            details = [
            "Student Number: " + student[0],
            "Name: " + student[1],
            "Coursework Total: " + str(coursework) + "/60",
            "Exam Mark: " + student[5] + "/100",
            "Total Mark: " + str(total) + "/160",
            "Percentage: " + str(round(percentage, 2)) + "%",
            "Grade: " + grade
            ]
            for row, detail in enumerate(details):
                Label(resultFrame, text=detail,
                      font=("Arial", 12, "bold" if row == 6 else "normal")
                      ).grid(row=row, column=0, pady=5)

            layout()

            return

    messagebox.showerror("Error", "Student not found")

# Find highest or lowest student
def findStudent(highest=True):
    if len(students) == 0:
        messagebox.showerror("Error", "No student records")
        return

    best = (max if highest else min)(students, key=lambda s: calculate(s)[1])

    entry.delete(0, END)
    entry.insert(0, best[0])

    showIndividual()
    viewOne()

# Sort student records
def sortStudents():
    choice = messagebox.askyesno(
        "Sort Student Records",
        "Choose YES for ascending order or NO for descending order."
    )
    students.sort(key=lambda s: calculate(s)[2], reverse=not choice)
    viewAll()

# Add or update student form
def studentForm(updateStudent=None):
    form = Toplevel(root)
    form.title("Student Details")
    form.geometry("350x400")

    labels = ["Student Number", "Name", "Coursework 1",
              "Coursework 2", "Coursework 3", "Exam Mark"]

    entries = []

    for row, label in enumerate(labels):
        Label(form, text=label).grid(row=row, column=0, padx=10, pady=8)

        newEntry = Entry(form)
        newEntry.grid(row=row, column=1, padx=10, pady=8)

        entries.append(newEntry)

    # Fill in existing information when updating
    if updateStudent != None:
        for i in range(6):
            entries[i].insert(0, updateStudent[i])

    # Save student details
    def saveStudent():
        number = entries[0].get()
        name = entries[1].get()
        marks = [entries[i].get() for i in range(2, 6)]

        if number == "" or name == "" or "" in marks:
            messagebox.showerror("Error", "Please fill in all fields")
            return

        if len(number) != 4 or not number.isdigit():
            messagebox.showerror("Error", "Student number must be 4 digits")
            return

        try:
            marks = [int(mark) for mark in marks]
        except ValueError:
            messagebox.showerror("Error", "Marks must be numbers")
            return

        if not (all(0 <= mark <= 20 for mark in marks[:3]) and 0 <= marks[3] <= 100):
            messagebox.showerror("Error", "Please enter valid marks")
            return

        # Check for duplicate student numbers
        for student in students:
            if student[0] == number and student != updateStudent:
                messagebox.showerror("Error", "Student number already exists")
                return

        newStudent = [number, name] + [str(mark) for mark in marks]

        if updateStudent == None:
            students.append(newStudent)
        else:
            students[students.index(updateStudent)] = newStudent

        saveFile()
        viewAll()
        form.destroy()

        messagebox.showinfo("Success", "Student record saved")

    Button(form, text="Save", command=saveStudent,
           width=15).grid(row=6, column=0, columnspan=2, pady=20)

# Delete student
def deleteStudent():
    number = simpledialog.askstring("Delete Student", "Enter student number:")

    if number == None:
        return

    for student in students:
        if student[0] == number:

            answer = messagebox.askyesno(
                "Confirm", "Are you sure you want to delete this student?"
            )

            if answer:
                students.remove(student)
                saveFile()
                viewAll()
            messagebox.showinfo("Success", "Student deleted")

            return

    messagebox.showerror("Error", "Student not found")

# Update student
def updateStudent():
    number = simpledialog.askstring("Update Student", "Enter student number:")

    if number == None:
        return

    for student in students:
        if student[0] == number:
            studentForm(student)
            return

    messagebox.showerror("Error", "Student not found")

# Position items on the current screen
def layout():
    canvas.update_idletasks()
    cx = canvas.winfo_width() / 2
    y = 45

    if currentScreen == "all":
        items = [(allTitle, 30), (recordsWin, 20), (statsText, 30)]
    else:
        items = [(indTitle, 30), (searchWin, 20), (resultWin, 20), (backWin, 0)]

    for item, gap in items:
        canvas.coords(item, cx, y)
        y = canvas.bbox(item)[3] + gap

    if currentScreen == "all":
        x1, y1, x2, y2 = canvas.bbox(buttonWins[0])
        bw, bh = x2 - x1, y2 - y1

        for i, win in enumerate(buttonWins):
            side = -1 if i % 2 == 0 else 1
            canvas.coords(win, cx + side * (bw / 2 + 5), y + (i // 2) * (bh + 10))

# Switch between screens
def showScreen(screen):
    global currentScreen
    currentScreen = screen

    for item in allItems:
        canvas.itemconfigure(item, state="normal" if screen == "all" else "hidden")
    for item in indItems:
        canvas.itemconfigure(item, state="hidden" if screen == "all" else "normal")

    layout()

def showAllFrame():
    showScreen("all")

def showIndividual():
    showScreen("individual")

    # Main window
root = Tk()
root.title("Student Manager")
root.geometry("1100x700")

    # Video background
video = cv2.VideoCapture("student_manager_background.mp4")
print("Video opened successfully!" if video.isOpened() else "Video could not be opened!")

canvas = Canvas(root, width=450, height=500, highlightthickness=0)
canvas.place(x=0, y=0, relwidth=1, relheight=1)
canvas.tk.call("lower", canvas._w)

bg_image = None
video_image = canvas.create_image(0, 0, anchor=NW)

def playVideo():
    global bg_image

    ret, frame = video.read()
    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (max(root.winfo_width(), 1), max(root.winfo_height(), 1)))

        bg_image = ImageTk.PhotoImage(Image.fromarray(frame))
        canvas.itemconfig(video_image, image=bg_image)

    else:
        video.set(cv2.CAP_PROP_POS_FRAMES, 0)

    root.after(30, playVideo)

playVideo()

currentScreen = "all"

# ALL STUDENT RECORDS SCREEN
allTitle = canvas.create_text(0, 0, text="ALL STUDENT RECORDS",
                              font=("Arial", 20, "bold"), anchor="n")

recordsFrame = Frame(canvas, borderwidth=2, relief="solid")
recordsWin = canvas.create_window(0, 0, window=recordsFrame, anchor="n")

statsText = canvas.create_text(0, 0, text="",
                               font=("Arial", 11, "bold"), anchor="n")

# Buttons
buttons = [
    ("View all student records", viewAll),
    ("View individual student record", showIndividual),
    ("Show student with highest total score", lambda: findStudent(True)),
    ("Show student with lowest total score", lambda: findStudent(False)),
    ("Sort student records", sortStudents),
    ("Add a student record", studentForm),
    ("Delete a student record", deleteStudent),
    ("Update a student's record", updateStudent)
]

buttonWins = [canvas.create_window(0, 0, anchor="n",
                                   window=Button(canvas, text=name, command=command, width=35))
              for name, command in buttons]

# INDIVIDUAL STUDENT SCREEN
indTitle = canvas.create_text(0, 0, text="INDIVIDUAL STUDENT RECORD",
                              font=("Arial", 20, "bold"), anchor="n")

# Search area
searchFrame = Frame(canvas)
searchWin = canvas.create_window(0, 0, window=searchFrame, anchor="n")

Label(searchFrame, text="Enter student number or name:",
      font=("Arial", 11)).grid(row=0, column=0, padx=5, pady=5)

entry = Entry(searchFrame, width=25)
entry.grid(row=0, column=1, padx=5, pady=5)

Button(searchFrame, text="Search",
       command=viewOne).grid(row=0, column=2, padx=5, pady=5)

# Display student details
resultFrame = Frame(canvas)
resultWin = canvas.create_window(0, 0, window=resultFrame, anchor="n")

backWin = canvas.create_window(0, 0, anchor="n",
                               window=Button(canvas, text="Back to All Records",
                                             command=showAllFrame, width=20))

allItems = [allTitle, recordsWin, statsText] + buttonWins
indItems = [indTitle, searchWin, resultWin, backWin]

canvas.bind("<Configure>", lambda event: layout())

# Start program
viewAll()
showAllFrame()

root.mainloop()