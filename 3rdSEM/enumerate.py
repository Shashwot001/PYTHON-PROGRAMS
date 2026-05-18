subjects = ["Math", "Science", "English", "History", "Art"]
marks = [85, 90, 78, 88, 92]

for i, v in enumerate(subjects):
    name = v
    marks = marks[i]
    print(f"The marks of {name} are {marks}")


# Dictionary Definition

marks_dict = {
    "Math": 85,
    "Science": 90,
    "English": 78,
    "History": 88,
    "Art": 92
}
# Iteration using keys()
print("Subjects:")
for subject in marks_dict.keys():
    print(subject)

# Iteration using values()
print("\nMarks:")
for marks in marks_dict.values():
    print(marks)

# Iteration using items()
print("\nSubjects and their Marks:")
for subject, marks in marks_dict.items():
    print(f"The marks of {subject} are {marks}")


