stu_info = {
    "name" : "Ravi",
    "marks" : [48,78]
}
stu_info["marks"][1] = 90
print(stu_info["marks"][1]) 

for k , v in stu_info.items():
    print(k)
    for mark in v:
        print(mark)



# Dictionary inside a dictionary     
students = {
"Asha": {
"Python": 88,
"SQL": 82
},
"Ravi": {
"Python": 76,
"SQL": 84
 }
} 
for student_name, marks in students.items():
    print(student_name)
for subject, mark in marks.items():
    print(subject, mark)