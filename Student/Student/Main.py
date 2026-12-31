from Student import Student

student1 = Student("John", 101)
student2 = Student("Sarah", 102)

student1.add_grade(18)
student1.add_grade(16)
student1.add_grade(20)

student2.add_grade(15)
student2.add_grade(17)
student2.add_grade(20)

print(student1)
print(student2)

if student1 == student2:
    print("Both students have the same average.")
else:
    print("Students have different averages.")
