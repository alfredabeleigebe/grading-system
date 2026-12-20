def grade(score):
    print(f"Your score is: {score}")
    if score > 100 or score < 0:
        print("Your score can only be between 0 and 100")
        return
    elif score <= 100 and score >= 70:
        grade_score = "A"
    elif score <= 69 and score >= 60:
        grade_score = "B"
    elif score <= 59 and score >= 50:
        grade_score = "C"
    elif score <= 49 and score >= 45:
        grade_score = "D"
    elif score <= 44 and score >= 40:
        grade_score = "E"
    elif score <= 39 and score >= 0:
        grade_score = "F"
    else:
        print("Invalid score, please input a score between 0 and 100.")
    if grade_score == "A":
        print(f"You have done remarkably well, you got an {grade_score}")
    elif grade_score == "B":
        print(f"You have perfomed well, your grade is a {grade_score}")
    elif grade_score == "C":
        print(f"You have done decently well, you got a {grade_score}")
    elif grade_score == "D":
        print(f"You got a {grade_score}, you can do better")
    elif grade_score == "E":
        print(f"You got an {grade_score}, this is a very poor performance")
    elif grade_score == "F":
        print(f"You have failed and will repeat the class next year. You got an {grade_score}")
