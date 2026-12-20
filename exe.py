import grade 
student_name = (input("What is your name?: "))
while True:
    try:
        student_score = int(input(f"Hello {student_name}!, please input your score: "))
        grade.grade(student_score)
        break
    except ValueError:
        print("Invalid input, please enter a valid score.")
        continue



