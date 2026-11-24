from tkinter import *
from tkinter import messagebox, simpledialog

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
    clearFrame(statsFrame)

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
    if len(students) > 0:
        average = totalPercentage / len(students)
    else:
        average = 0

    Label(statsFrame,
          text="Number of Students: " + str(len(students)),
          font=("Arial", 11, "bold")).grid(row=0, column=0, padx=10)

    Label(statsFrame,
          text="Class Average: " + str(round(average, 2)) + "%",
          font=("Arial", 11, "bold")).grid(row=0, column=1, padx=10)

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

            return

    messagebox.showerror("Error", "Student not found")

# Find highest or lowest student
def findStudent(highest=True):
    if len(students) == 0:
        messagebox.showerror("Error", "No student records")
        return

    if highest:
        best = max(students, key=lambda s: calculate(s)[1])
    else:
        best = min(students, key=lambda s: calculate(s)[1])

    entry.delete(0, END)
    entry.insert(0, best[0])

    showIndividual()
    viewOne()

def highest():
    findStudent(True)

def lowest():
    findStudent(False)

# Sort students
def sortAscending():
    students.sort(key=lambda s: calculate(s)[2])
    viewAll()

def sortDescending():
    students.sort(key=lambda s: calculate(s)[2], reverse=True)
    viewAll()

# Sort student records
def sortStudents():
    choice = messagebox.askyesno(
        "Sort Student Records",
        "Choose YES for ascending order or NO for descending order."
    )
    if choice:
        sortAscending()
    else:
        sortDescending()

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

        if not (0 <= marks[0] <= 20 and
                0 <= marks[1] <= 20 and
                0 <= marks[2] <= 20 and
                0 <= marks[3] <= 100):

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
            position = students.index(updateStudent)
            students[position] = newStudent

        saveFile()
        viewAll()
        form.destroy()

        messagebox.showinfo("Success", "Student record saved")

    Button(form, text="Save", command=saveStudent,
           width=15).grid(row=6, column=0, columnspan=2, pady=20)

# Add student
def addStudent():
    studentForm()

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

# Switch between screens
def showAllFrame():
    allFrame.tkraise()

def showIndividual():
    individualFrame.tkraise()

# Main window
root = Tk()
root.title("Student Manager")
root.geometry("1100x700")

# ALL STUDENT RECORDS SCREEN
allFrame = Frame(root)
allFrame.place(relx=0.5, rely=0.5, anchor="center",
               width=1050, height=650)

Label(allFrame, text="ALL STUDENT RECORDS",
      font=("Arial", 20, "bold")).pack(pady=20)

recordsFrame = Frame(allFrame, borderwidth=2, relief="solid")
recordsFrame.pack(pady=10)

statsFrame = Frame(allFrame)
statsFrame.pack(pady=10)

buttonFrame = Frame(allFrame)
buttonFrame.pack(pady=15)

# Buttons
buttons = [
    ("View all student records", viewAll),
    ("View individual student record", showIndividual),
    ("Show student with highest total score", highest),
    ("Show student with lowest total score", lowest),
    ("Sort student records", sortStudents),
    ("Add a student record", addStudent),
    ("Delete a student record", deleteStudent),
    ("Update a student's record", updateStudent)
]
for i, (name, command) in enumerate(buttons):
    Button(buttonFrame, text=name, command=command,
           width=35).grid(row=i // 2, column=i % 2, padx=5, pady=5)

# INDIVIDUAL STUDENT SCREEN
individualFrame = Frame(root)
individualFrame.place(relx=0.5, rely=0.5, anchor="center",
                      width=1050, height=650)

Label(individualFrame, text="INDIVIDUAL STUDENT RECORD",
      font=("Arial", 20, "bold")).pack(pady=20)

# Search area
searchFrame = Frame(individualFrame)
searchFrame.pack(pady=10)

Label(searchFrame, text="Enter student number or name:",
      font=("Arial", 11)).grid(row=0, column=0, padx=5)

entry = Entry(searchFrame, width=25)
entry.grid(row=0, column=1, padx=5)

Button(searchFrame, text="Search",
       command=viewOne).grid(row=0, column=2, padx=5)

# Display student details
resultFrame = Frame(individualFrame)
resultFrame.pack(pady=20)

Button(individualFrame, text="Back to All Records",
       command=showAllFrame, width=20).pack(pady=15)

# Start program
viewAll()
showAllFrame()

root.mainloop()
