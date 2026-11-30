#create two empty list
marks = []
grades = []

#get user input for 5 times
for i in range(5):
    mark = float(input("Please enter your marks : "))
    marks.append(mark)

#retriving marks from the lsit
for mark in marks:
    #finding the specific grade
    if mark >= 90:
        grade = "A"
    elif mark >= 80:
        grade = "B"
    elif mark >= 70:
        grade = "C"
    elif mark >= 60:
        grade = "D"
    else:
        grade = "F"

    #Adding the grade to list
    grades.append(grade)

#print the score and the grade
for mark,grade in zip(marks,grades):
    print(f"Your score is {mark} and your grade is {grade}")