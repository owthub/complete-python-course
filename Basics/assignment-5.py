name = input("Enter Student Name? ")
roll_no = input("Enter Roll Number? ")
due_fee = input("What is the due fee for this student? ")
subject_marks = input("Enter Two Subject Marks (separated by space)? ")

subject1, subject2 = subject_marks.split()

print("*" * 40)
print(f"Student Name: {name} || Roll Number: {int(roll_no):05d} || Due Fee: {int(due_fee):,} || Total Marks = {int(subject1) + int(subject2)}")
print("*" * 40)