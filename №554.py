students = {
    "B 01": ["Programming"],
    "B 02": ["Databases", "Networks"]
}
print(students)
students_no_space = {}
for key in students:
    new_key = key.replace(" ", "")
    students_no_space[new_key] = students[key]
print(students_no_space)
