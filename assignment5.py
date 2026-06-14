# calculate the final grade function 
def calculate_final_grade (attendance , homework , quiz, participation):
    final_grade = (attendance * 0.2)+(homework * 0.35) + (quiz * 0.35)+(participation*0.1)
    return final_grade
# get student status function 
def get_student_status(final_grade, attendance):
    if attendance < 50:
        return("Failed because of low attendance")
    elif final_grade >= 85:
        return("Excellent")
    elif final_grade >= 70:
        return("Good")
    elif final_grade >= 50:
        return("Needs Improvement")
    else:
        return("Failed")
# get student advice function 
def get_student_advice(attendance, homework, quiz, participation) :
    if attendance < 50:
        return("you need to attend more session")   
    elif homework < 50:
        return("you need to focus more on homework")
    elif quiz < 50:
        return("you need to study more for quizzes")
    elif participation < 50:
        return("try to participate during sessions")
    else:
        return("keep up the good work")
# student report function 
def print_student_report(name, final_grade, status, advice):
    print (50 * "-")
    print ("Student Report")
    print(f"Name: {name}")
    print(f"Final Grade: {final_grade}")
    print(f"Status: {status}") 
    print(f"Advice: {advice}")
    print (50 * "-") 
# get valid score function 
def get_valid_score(message):
    score = int(input(message))
    while score < 0 or score > 100:
        print("Invalid score. Please enter a number between 0 and 100")
        score = int(input(message))
    return score    
# get valid student number function 
def get_valid_student_number():
    students_num = int(input("How many student do you want to evaluate?  "))
    while students_num <= 0:
        print("Invalid number.Please enter a number greater than 0")
        students_num = int(input("How many student do you want to evaluate?  "))
    return students_num
# start the Program 
def main ():
    students_number = get_valid_student_number()
    total_grades = 0
    excellent_count = 0
    good_count = 0
    need_improvement_count = 0
    failed_count = 0
    highest_grade = 0
    lowest_grade = 0
    for i in range (1, students_number + 1):
        print(f"Student {i}")
        name = input("Enter student name:  ") 
        attendance = get_valid_score("Enter attendance score: ")
        homework = get_valid_score("Enter homework score:  ")
        quiz = get_valid_score("Enter quiz score:  ")
        participation = get_valid_score("Enter participation score:  ")
        final_grade =                calculate_final_grade(attendance, homework, quiz, participation)
        status = get_student_status(final_grade,attendance )
        advice = get_student_advice(attendance, homework, quiz, participation)
        print_student_report(name, final_grade, status, advice)
        total_grades += final_grade
        if status =="Excellent":
            excellent_count += 1
        elif status == "Good":
            good_count += 1
        elif status == "Needs Improvement":
            need_improvement_count += 1
        else:
            failed_count += 1
        if final_grade > highest_grade:
            highest_grade = final_grade
        if final_grade < lowest_grade or                               lowest_grade == 0:
            lowest_grade = final_grade        
        class_averge = total_grades /                             students_number
    print(50 * "=")
    print("Final Group Summary")
    print(f"Total students: {students_number}")
    print(f"Excellent students: {excellent_count}")
    print(f"Good students: {good_count}")
    print(f"Needs improvement students: {need_improvement_count}")
    print(f"Failed students: {failed_count}")
    print(f"Class averge: {class_averge}")
    print(f"Highest grade: {highest_grade}")
    print(f"Lowest grade: {lowest_grade}")
    print(50 * "=")
# call the main function    
main() 







        