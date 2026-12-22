import time
import random
import sys

# Main variables of the GradeX
assignements = 0
quizes = 0
midterm_exams = 0
a1_score = 0
a2_score = 0
a3_score = 0
a4_score = 0
q1_score = 0
q2_score = 0
m1_score = 0
m2_score = 0
final_exam_score = 0
totalgrade = 0


# Main functions of GradeX


def starting_menu():  # Starting Menu (The main function)

    while True:
        print("""hi student , How the school year work :
    this app is responisble for the assignements and the queizes and exams
    not responsible for the classes or attendance 
    after your fist class at college : you take Assingement 1
    after your second class : Asignement 2
    after your third class (revison class) : Quiz 1
    Then its time for the midterm exam
    after your fourth class : Assignement 3
    after your fifth class : Assignement 4
    after yoour sixth class : quiz 2 
    then second midterm exam 
    then final revison class
    then final exam """)

        time.sleep(5)

        print("""Please choose you destination
    1. Assignements
    2. Quizes
    3. Midterm exams
    4. Final exam
    5. Guide to how grade is calculated
    6. My stats
    7. Exit GradeX
    """)

        try:
            menu_input = int(input("enter a number between 1-7"))

            if menu_input == 1:
                assignments_tab()

            elif menu_input == 2:
                quizes_tab()

            elif menu_input == 3:
                midterm_tab()

            elif menu_input == 4:
                if final_exam_score >= 20:
                    print("Final exam already taken")
                    continue

                elif assignements >= 10 and quizes >= 5 and midterm_exams >= 15:
                    final_exam_tab()

                else:
                    print(
                        "Not ready yet , must get atleast 50%% score in each of Assignements , Quizes , Midterm exams"
                    )
                    continue

            elif menu_input == 5:
                grade_calculation_system()

            elif menu_input == 6:
                stats_tab()
            elif menu_input == 7:
                print("Exitting GradeX in 5 seconds...")
                time.sleep(5)
                sys.exit()
            else:
                print("PLease enter a number between 1 and 7")

        except ValueError:
            print("Please enter a number between 1 and 7")


# Grade Calculation system
def grade_calculation_system():

    global assignements, quizes, midterm_exams, final_exam_score

    while True:

        print("""Students guide : How total grade is calculated : 
    Assignements : 20%
    Quizes : 10%
    midterm_exam : 30%
    final_exam = 40%""")

        guide_entry = input("Return to main menu? (Y/N):  ")

        if guide_entry == "Y":
            return

        elif guide_entry == "N":
            continue

        else:
            print("Please choose Y or N")


# The assignment tab ( The main assignement function)
def assignments_tab():

    global a1_score, a2_score, a3_score, a4_score, assignements

    while True:

        print(
            "Welcome to assignements tab , #note : an assignement cant be retaken unless score = zero"
        )

        time.sleep(3)

        print("""Choose yor assignement
        1.A1
        2.A2
        3.A3
        4.A4
        5.Return to main menu""")

        try:

            assignement_input = int(input("Choose a nu,ber from 1-5"))

            if assignement_input == 1:
                a1_entry = input("Have yo finished class 1? (Y/N)")

                if a1_entry == "Y":
                    if a1_score > 0:
                        print("Already taken")
                        continue

                    elif a1_score == 0:
                        print("Assinment 1 Starts in 5 seconds")
                        time.sleep(5)
                        a1_score = assignemet_system(
                            "Assignment 1",
                            a1_score,
                            """Question 1: What do we actually mean when we say we're programming a computer?

A. Giving the computer instructions to follow
B. Teaching the computer how to build itself
C. Connecting the computer to the internet""",
                            "a",
                            """Question 2: Which of these is a programming language?

A. Windows
B. Python
C. Google Chrome""",
                            "b",
                            """Question 3: When you run a Python program, what does the interpreter do?

A. Deletes the code after reading it
B. Converts the code into a picture
C. Reads and executes the Python instructions""",
                            "c",
                            """Question 4: You run your program, but it doesn't behave as expected. What should you do?

A. Check the code and look for the problem
B. Immediately delete the whole program
C. Restart the computer every time""",
                            "a",
                            """Question 5: What is debugging?

A. Writing a program without making mistakes
B. Finding and fixing problems in a program
C. Changing the computer's settings""",
                            "b",
                        )
                        assignements = assignements + a1_score

                elif a1_entry == "N":
                    print("Cant join Assignement 1 unless you finish class 1")
                    continue

            elif assignement_input == 2:
                a2_entry = input("Have yo finished class 2? (Y/N)")
                if a2_entry == "Y":

                    if a2_score > 0:
                        print("Already taken")
                        continue

                    elif a2_score == 0:
                        print("Assinment 2 Starts in 5 seconds")
                        time.sleep(5)
                        a2_score = assignemet_system(
                            "Assignment 2",
                            a2_score,
                            """Question 1: You want to store the number 25 so you can use it later. What would be the best way?

A. number == 25
B. 25 = number
C. number = 25""",
                            "c",
                            """Question 2: Which of these is a valid Python variable name?

A. student_name
B. student-name
C. 2student
""",
                            "a",
                            """Question 3: What will this code display?

print(10 + 5 * 2)

A. 30
B. 20
C. 25
""",
                            "b",
                            """Question 4: Which data type is used to store a number such as 3.5?

A. String
B. Integer
C. Float""",
                            "c",
                            """Question 5: What does the = operator do in Python?

A. Assigns a value to a variable
B. Checks whether two values are equal
C. Adds two numbers together""",
                            "a",
                        )
                        assignements = assignements + a2_score

                elif a2_entry == "N":
                    print("Cant join Assignement 2 unless you finish class 2")
                    continue

            elif assignement_input == 3:
                a3_entry = input("Have yo finished class 3? (Y/N)")
                if a3_entry == "Y":
                    if a3_score > 0:
                        print("Already taken")
                        continue

                    elif a3_score == 0:
                        print("Assinment 3 Starts in 5 seconds")
                        time.sleep(5)
                        a3_score = assignemet_system(
                            "Assignment 3",
                            a3_score,
                            """Question 1: What does the input() function allow your program to do?

A. Close the program
B. Receive information from the user
C. Automatically calculate the user's age""",
                            "b",
                            """Question 2: What type of value does input() return by default?

A. Integer
B. Float
C. String""",
                            "c",
                            """Question 3: What is the purpose of int()?

A. Convert a suitable value into an integer
B. Convert a number into a string
C. Display a message on the screen""",
                            "a",
                            """Question 4: What will this code display?

print(10 % 3)

A. 3
B. 1
C. 0""",
                            "b",
                            """Question 5: Which of these is a comment in Python?

A. // This is a comment
B. print("This is a comment")
C. # This is a comment""",
                            "c",
                        )
                        assignements = assignements + a3_score

                elif a3_entry == "N":
                    print("Cant join Assignement 3 unless you finish class 4")
                    continue

            elif assignement_input == 4:
                a4_entry = input("Have yo finished class 4? (Y/N)")
                if a4_entry == "Y":
                    if a4_score > 0:
                        print("Already taken")
                        continue

                    elif a4_score == 0:
                        print("Assinment 4 Starts in 5 seconds")
                        time.sleep(5)
                        a4_score = assignemet_system(
                            "Assignment 4",
                            a4_score,
                            """Question 1: What is the purpose of an if statement?

A. To repeat a block of code
B. To make a decision based on a condition
C. To create a new function""",
                            "b",
                            """Question 2: What type of value does a comparison such as 5 > 3 produce?

A. Boolean
B. String
C. Float
""",
                            "a",
                            """Question 3: What happens when an if condition is false and there is an else block?

A. Both blocks run
B. The program always stops
C. The else block runs""",
                            "c",
                            """Question 4: Why would you use elif?

A. To repeat a condition forever
B. To check another condition if the previous one was false
C. To define a function""",
                            "b",
                            """Question 5: What is the purpose of try and except?

A. To handle errors that may happen while the program runs
B. To create variables
C. To make calculations faster""",
                            "a",
                        )
                        assignements = assignements + a4_score

                elif a4_entry == "N":
                    print("Cant join Assignement 4 unless you finish class 5")
                    continue

            elif assignement_input == 5:
                break

            else:
                print("Please enter a number between 1-5")

        except ValueError:
            print("Please enter a number between 1-5")


# Assignment systems (system that runs Assignments Tab)
def assignemet_system(
    selected_assigneent,
    selected_score,
    selected_q1,
    correct_answer1,
    selected_q2,
    correct_answer2,
    slected_q3,
    correct_answer3,
    selected_q4,
    correct_answer4,
    slected_q5,
    correct_answer5,
):

    while True:
        selected_score = selected_score + question(selected_q1, correct_answer1)
        selected_score = selected_score + question(selected_q2, correct_answer2)
        selected_score = selected_score + question(slected_q3, correct_answer3)
        selected_score = selected_score + question(selected_q4, correct_answer4)
        selected_score = selected_score + question(slected_q5, correct_answer5)

        print(f"Final {selected_assigneent} score is : {selected_score} / 5")

        time.sleep(5)

        return selected_score


# Question function (The question system that the whole GradeX depends on)
def question(text_question, correct_answer):

    while True:
        print(f"{text_question} choose answer (a/b/c)  : ")
        student_answer = input("Q1 : (a/b/c)").lower().strip()

        if student_answer == correct_answer:
            print("Correct Answer")
            return 1

        elif student_answer == "a" or student_answer == "b" or student_answer == "c":
            print("Wrong answer")
            return 0

        else:
            print("Please choose between (a,b,c)")


# Quizes  Tab (The main quizes function)
def quizes_tab():

    global quizes, q1_score, q2_score

    while True:
        print("""welcome to the quizes menu , please choose you quiz
                1.Quiz 1
                2.Quiz 2
                3.Return to main menu""")

        try:
            quizes_entry1 = int(input("please choose a number from 1 to 3"))

            if quizes_entry1 == 1:
                print("Have you finished you first revision class? (class3)  (Y/N)")
                quizes_entry2 = input("Choose Y or N")

                if quizes_entry2 == "Y":
                    if q1_score > 0:
                        print("Already taken")
                        continue

                    elif q1_score == 0:
                        print("Quiz 1 Starts in 5 seconds")
                        time.sleep(5)
                        q1_score = quizes_system(
                            "Quiz 1",
                            q1_score,
                            """Question 1: What is the main purpose of a programming language?

A. To communicate instructions to a computer
B. To improve the computer's internet connection
C. To replace the computer's operating system""",
                            "a",
                            """Question 2: Which of these is a valid variable assignment in Python?

A. age == 18
B. age = 18
C. 18 = age""",
                            "b",
                            """Question 3: What will this code display?

print(8 + 2 * 3)

A. 30
B. 14
C. 18""",
                            "b",
                            """Question 4: Which data type would be used to store "Hello"?

A. Integer
B. Float
C. String""",
                            "c",
                            """Question 5: What does the input() function do?

A. Allows the user to enter information
B. Automatically converts text into numbers
C. Prints information on the screen""",
                            "a",
                            """Question 6: What will this code display?

print(int("25") + 5)

A. 255
B. 30
C. "255" """,
                            "b",
                            """Question 7: Which symbol is used to write a comment in Python?

A. #
B. //
C. **""",
                            "a",
                            """Question 8: What will this code display?

name = "Ali"
print("Hello", name)

A. Hello name
B. Ali Hello
C. Hello Ali""",
                            "c",
                            """Question 9: What is the result of 17 % 5?

A. 2
B. 3
C. 5""",
                            "a",
                            """Question 10: Why do we use meaningful variable names?

A. To make Python execute code faster
B. To make code easier to understand
C. To avoid using functions""",
                            "b",
                        )
                        quizes = quizes + q1_score

                elif quizes_entry2 == "N":
                    print("Cant join Quiz 1 until you finish the first revison class")
                    continue

                else:
                    print("Please choose Y or N")

            elif quizes_entry1 == 2:
                print("Have you finished you second revision class? (class6)  (Y/N)")
                quizes_entry2 = input("Choose Y oor N")
                if quizes_entry2 == "Y":
                    if q2_score > 0:
                        print("Already taken")
                        continue

                    elif q2_score == 0:
                        print("Quiz 2 Starts in 5 seconds")
                        time.sleep(5)
                        q2_score = quizes_system(
                            "Quiz 2",
                            q2_score,
                            """Question 1: What will this code display?

age = 18

if age >= 18:
    print("Adult")
else:
    print("Minor")

A. Minor
B. Adult
C. Nothing""",
                            "b",
                            """Question 2: Which value does a comparison such as 10 == 10 return?

A. True
B. 10
C. "True" """,
                            "a",
                            """Question 3: What is the purpose of elif?

A. To define a function
B. To check another condition if the previous condition was false
C. To repeat a block of code""",
                            "b",
                            """Question 4: What does the return statement do inside a function?

A. Repeats the function
B. Prints the function's name
C. Sends a value back to where the function was called""",
                            "c",
                            """Question 5: Which keyword is used to define a function?

A. def
B. function
C. create""",
                            "a",
                            """Question 6: What will this function display?

def add(a, b):
    return a + b

print(add(4, 6))

A. 46
B. 10
C. 2""",
                            "b",
                            """Question 7: Which loop is commonly used when you want to repeat code while a condition remains true?

A. if
B. for
C. while""",
                            "c",
                            """Question 8: What does break do inside a loop?

A. Immediately ends the loop
B. Skips only the current iteration
C. Restarts the loop""",
                            "a",
                            """Question 9: What does continue do inside a loop?

A. Ends the entire program
B. Skips the current iteration and moves to the next one
C. Permanently stops the loop""",
                            "b",
                            """Question 10: What is an infinite loop?

A. A loop that runs exactly five times
B. A loop that runs only once
C. A loop that continues without reaching a stopping condition""",
                            "c",
                        )
                        quizes = quizes + q2_score

                elif quizes_entry2 == "N":
                    print("Cant join Quiz 2 until you finish the second revison class")
                    continue

                else:
                    print("Please choose Y or N")

            elif quizes_entry1 == 3:
                print("Returining back to main menu in five seconds")
                time.sleep(5)
                return

            else:
                print("Please enter a number between 1 and 3")
        except ValueError:
            print("Please enter a number between 1 and 3")


# Quizes system ( the system that runs within quizes tab )
def quizes_system(
    selected_quiz,
    selected_quiz_score,
    selected_q1,
    correct_answer1,
    selected_q2,
    correct_answer2,
    selected_q3,
    correct_answer3,
    selected_q4,
    correct_answer4,
    selected_q5,
    correct_answer5,
    selected_q6,
    correct_answer6,
    selected_q7,
    correct_answer7,
    selected_q8,
    correct_answer8,
    selected_q9,
    correct_answer9,
    selected_q10,
    correct_answer10,
):

    global quizes, q1_score, q2_score

    while True:
        selected_quiz_score = selected_quiz_score + (
            question(selected_q1, correct_answer1) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q2, correct_answer2) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q3, correct_answer3) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q4, correct_answer4) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q5, correct_answer5) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q6, correct_answer6) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q7, correct_answer7) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q8, correct_answer8) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q9, correct_answer9) * 0.5
        )
        selected_quiz_score = selected_quiz_score + (
            question(selected_q10, correct_answer10) * 0.5
        )

        print(f"Final score of {selected_quiz} is {selected_quiz_score} / 5")

        time.sleep(5)

        return selected_quiz_score


# Main midterm function
def midterm_tab():

    global midterm_exams, m1_score, m2_score

    print("""Welcome to the midterm exams : 
        1.1st Midterm 
        2.2nd Midterm 
        3.Return to main menu""")

    while True:
        try:
            midterm_entry = int(input("Choose 1 or 2 or 3"))
            if midterm_entry == 1:
                print("Have you finished the first 3 classes ? (Y/N)")
                midterm_entry2 = input("Y or N")
                if midterm_entry2 == "Y":
                    if m1_score > 0:
                        print("Already taken")
                        continue

                    elif m1_score == 0:

                        print("Midterm 1 Starts in 5 seconds")
                        time.sleep(5)
                        m1_score = midterm_system(
                            "Midterm 1",
                            m1_score,
                            """Question 1: What is the main purpose of programming?

A. To give instructions to a computer
B. To repair computer hardware
C. To browse the internet""",
                            "a",
                            """Question 2: Which of these is a valid Python variable name?

A. 2student
B. student_name
C. student-name""",
                            "b",
                            """Question 3: What will this code display?

print(5 + 3 * 2)

A. 16
B. 13
C. 11""",
                            "c",
                            """Question 4: Which data type is used to store text?

A. String
B. Integer
C. Float""",
                            "a",
                            """Question 5: What does the input() function do?

A. Prints a message
B. Receives information from the user
C. Closes the program""",
                            "b",
                            """Question 6: What does int() do?

A. Converts a suitable value into an integer
B. Converts a number into text
C. Creates a new variable""",
                            "a",
                            """Question 7: What will this code display?

name = "Python"
print(name[0])

A. n
B. Python
C. P""",
                            "c",
                            """Question 8: Which symbol is used to write a comment in Python?

A. //
B. #
C. **""",
                            "b",
                            """Question 9: What is the result of 17 % 4?

A. 1
B. 4
C. 5""",
                            "a",
                            """Question 10: What will this code display?

x = 10
x = x + 5
print(x)

A. 10
B. 5
C. 15""",
                            "c",
                            """Question 11: Which operator is used for exponentiation?

A. //
B. **
C. %""",
                            "b",
                            """Question 12: What does type() tell us?

A. The data type of a value
B. The length of a string
C. The value of a variable""",
                            "a",
                            """Question 13: What will this code display?

print("Hello" + " World")

A. HelloWorld
B. Hello + World
C. Hello World""",
                            "c",
                            """Question 14: What does len() return when used with a string?

A. The first character
B. The number of characters
C. The data type""",
                            "b",
                            """Question 15: What is the purpose of float()?

A. Converts a suitable value into a floating-point number
B. Converts a value into a string
C. Removes spaces from text""",
                            "a",
                        )
                        midterm_exams = midterm_exams + m1_score

                elif midterm_entry2 == "N":
                    print("Must finish first 3 classes to enter 1st Midterm exam")
                    continue
                else:
                    print("Please enter Y or N")

            elif midterm_entry == 2:
                print("Have you classes(4,5,6) ? (Y/N)")
                midterm_entry2 = input("Y or N")
                if midterm_entry2 == "Y":
                    if m2_score > 0:
                        print("Already taken")
                        continue

                    elif m2_score == 0:
                        print("Midterm 2 Starts in 5 seconds")
                        time.sleep(5)
                        m2_score = midterm_system(
                            "Midterm 2",
                            m2_score,
                            """Question 1: What does an if statement allow us to do?

A. Repeat code
B. Make decisions based on conditions
C. Create a string""",
                            "b",
                            """Question 2: What will this code display?

x = 8

if x > 5:
    print("Yes")
else:
    print("No")

A. Yes
B. No
C. Nothing""",
                            "a",
                            """Question 3: What does the == operator check?

A. Whether two values are different
B. Whether one value is greater
C. Whether two values are equal""",
                            "c",
                            """Question 4: What is the purpose of elif?

A. To end a program
B. To check another condition if the previous one was false
C. To repeat a loop""",
                            "b",
                            """Question 5: What does the and operator require to return True?

A. Both conditions must be True
B. Only one condition must be True
C. Both conditions must be False""",
                            "a",
                            """Question 6: What is a function in Python?

A. A data type
B. A comparison operator
C. A reusable block of code""",
                            "c",
                            """Question 7: Which keyword is used to define a function?

A. return
B. def
C. function""",
                            "b",
                            """Question 8: What does return do inside a function?

A. Sends a value back to where the function was called
B. Prints the function name
C. Repeats the function""",
                            "a",
                            """Question 9: What is an argument in a function call?

A. The function's name
B. The value returned by the function
C. A value passed to the function""",
                            "c",
                            """Question 10: What will this code display?

def add(a, b):
    return a + b

print(add(3, 4))

A. 34
B. 7
C. 1""",
                            "b",
                            """Question 11: Which loop is commonly used to repeat code while a condition is True?

A. while
B. if
C. elif""",
                            "a",
                            """Question 12: What does break do inside a loop?

A. Skips the current iteration
B. Restarts the loop
C. Ends the loop immediately""",
                            "c",
                            """Question 13: What does continue do inside a loop?

A. Ends the entire program
B. Skips the rest of the current iteration
C. Permanently stops the loop""",
                            "b",
                            """Question 14: What numbers does range(3) produce?

A. 0, 1, 2
B. 1, 2, 3
C. 0, 1, 2, 3""",
                            "a",
                            """Question 15: What is the purpose of try and except?

A. To create functions
B. To repeat code
C. To handle errors that may occur while a program runs""",
                            "c",
                        )
                        midterm_exams = midterm_exams + m2_score

                elif midterm_entry2 == "N":
                    print("Must finish classes (4,5,6) to enter 2nd Midterm exam")
                    break
                else:
                    print("Please enter Y or N")

            elif midterm_entry == 3:
                return
            else:
                print("please choose a number between 1-3")
        except ValueError:
            print("please choose a number between 1-3")


# Midterm system that runs midterm tab function
def midterm_system(
    selected_midterm,
    selected_midterm_score,
    selected_q1,
    correct_answer1,
    selected_q2,
    correct_answer2,
    selected_q3,
    correct_answer3,
    selected_q4,
    correct_answer4,
    selected_q5,
    correct_answer5,
    selected_q6,
    correct_answer6,
    selected_q7,
    correct_answer7,
    selected_q8,
    correct_answer8,
    selected_q9,
    correct_answer9,
    selected_q10,
    correct_answer10,
    selected_q11,
    correct_answer11,
    selected_q12,
    correct_answer12,
    selected_q13,
    correct_answer13,
    selected_q14,
    correct_answer14,
    selected_q15,
    correct_answer15,
):
    global m1_score, m2_score, midterm_exams
    while True:
        selected_midterm_score = selected_midterm_score + question(
            selected_q1, correct_answer1
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q2, correct_answer2
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q3, correct_answer3
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q4, correct_answer4
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q5, correct_answer5
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q6, correct_answer6
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q7, correct_answer7
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q8, correct_answer8
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q9, correct_answer9
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q10, correct_answer10
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q11, correct_answer11
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q12, correct_answer12
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q13, correct_answer13
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q14, correct_answer14
        )
        selected_midterm_score = selected_midterm_score + question(
            selected_q15, correct_answer15
        )
        print(f"Final score of {selected_midterm} is {selected_midterm_score} / 15")
        time.sleep(5)
        return selected_midterm_score


# Final exam main function (tab)
def final_exam_tab():
    while True:
        print("Welcome to final exam , Ready? Y or return to main menu? N")
        final_entry = input("Y/N")
        if final_entry == "Y":
            final_exam_system()
            if final_exam_score >= 20:
                return
        elif final_entry == "N":
            print("returning to main menu in 5 seconds")
            time.sleep(5)
            return
        else:
            print("Please choose Y or N")


# Final examsystem that runs the final exam tab function
def final_exam_system():

    global final_exam_score

    print("the system chooses randomly a model from 1 , 2 or 3")
    print("Please wait for the system to choose...")

    time.sleep(5)
    model = random.randint(1, 3)
    print(f"Model {model} chosen")
    time.sleep(5)
    print("Launching...")
    time.sleep(5)
    if model == 1:
        final_exam_score = final_exam_score + (
            question(
                """Question 1: What is programming?

A. Giving instructions to a computer
B. Designing computer hardware
C. Connecting computers to the internet""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 2: Which of these is a valid Python variable name?

A. 2name
B. student_name
C. student-name""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 3: What will this code display?

x = 10
y = 5
print(x + y)

A. 15
B. 105
C. 5""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 4: Which data type is used to store whole numbers?

A. String
B. Float
C. Integer""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 5: What will this code display?

print(10 / 2)

A. 5
B. 5.0
C. 10""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 6: What is the purpose of input()?

A. To display a message
B. To calculate a value
C. To receive information from the user""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 7: What type of value does input() normally return?

A. String
B. Integer
C. Boolean""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 8: What will this code display?

number = "10"
print(int(number) + 5)

A. 105
B. 15
C. "15" """,
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 9: Which operator gives the remainder after division?

A. /
B. *
C. %""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 10: What will this code display?

print(3 ** 2)

A. 9
B. 6
C. 5""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 11: Which function converts a value into a string?

A. int()
B. str()
C. float()""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 12: What is the result of 20 // 3?

A. 6.66
B. 3
C. 6""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 13: What happens when you use the = operator in Python?

A. It assigns a value to a variable
B. It compares two values
C. It checks whether two values are different""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 14: What will this code display?

name = "Python"
print(name[0])

A. Python
B. P
C. n""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 15: Why are comments useful in Python?

A. They make calculations faster
B. They replace variables
C. They help explain what the code does""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 16: What will this code display?

x = 7

if x > 5:
    print("Yes")
else:
    print("No")

A. No
B. Yes
C. Nothing""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 17: Which operator checks whether two values are equal?

A. =
B. !=
C. ==""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 18: What does the else block do?

A. Runs when the if condition is false
B. Runs before the if condition
C. Repeats the if condition""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 19: What is the purpose of try and except?

A. To create a loop
B. To handle errors that may happen while the program runs
C. To define a new variable""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 20: What is a function in Python?

A. A type of variable
B. A comparison operator
C. A reusable block of code""",
                "c",
            )
            * 2
        )
        time.sleep(5)
        print("Calculating your final Grade...")
        time.sleep(7)
        if final_exam_score < 20:
            print("You Failed")
            final_exam_score = 0
            time.sleep(5)
            print(
                "Returning to Exam tab , Please study harder and retake the exam soon"
            )
            return
        elif final_exam_score >= 20:
            print("Passed")
            time.sleep(5)
            print(f"your final exam score is {final_exam_score} / 40")
            print("Check you final score at stats (in the main menu)")
            time.sleep(5)
            return

    elif model == 2:
        final_exam_score = final_exam_score + (
            question(
                """Question 1: Which of these is a valid Python variable name?

A. student_age
B. student-age
C. 3student""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 2: What will this code display?

x = 6
y = 4
print(x * y)

A. 10
B. 24
C. 64""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 3: What does float() do?   

A. Converts a value into an integer
B. Converts a value into a string
C. Converts a value into a decimal number""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 4: What will this code display?

print(15 - 7)

A. 8
B. 22
C. 105""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 5: Which operator is used for powers in Python?

A. *
B. **
C. //""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 6: What will this code display?

name = "Python"
print(len(name))

A. 5
B. 7
C. 6""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 7: What does int() do?

A. Converts a suitable value into an integer
B. Converts a value into a string
C. Displays a number""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 8: What will this code display?

print("Hello" + " World")

A. HelloWorld
B. Hello World
C. Hello + World""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 9: Which symbol is used for multiplication in Python?

A. x
B. %
C. *""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 10: What will this code display?

x = 12
print(x % 5)

A. 2
B. 3
C. 5""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 11: Why do we use an if statement?

A. To repeat code
B. To make a decision based on a condition
C. To define a function""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 12: What will this code display?

x = 10

if x < 5:
    print("Small")
else:
    print("Large")

A. Small
B. Nothing
C. Large""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 13: Which keyword lets us check another condition?

A. elif
B. else if
C. repeat""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 14: What happens if an error occurs inside a try block and there is a matching except block?

A. The program always closes
B. The except block handles the error
C. The try block runs again automatically""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 15: What is an argument in a function call?

A. The function's name
B. The value returned by the function
C. A value passed to the function""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 16: What will this code display?

def multiply(a, b):
    return a * b

print(multiply(3, 4))

A. 12
B. 7
C. 34""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 17: What does a function return if it has no return statement?

A. Zero
B. None
C. True""",
                "b",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 18: What numbers does range(4) produce in a for loop?

A. 1, 2, 3, 4
B. 0, 1, 2, 3, 4
C. 0, 1, 2, 3""",
                "c",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 19: What does break do inside a loop?

A. Stops the loop immediately
B. Skips the current iteration
C. Restarts the loop""",
                "a",
            )
            * 2
        )

        final_exam_score = final_exam_score + (
            question(
                """Question 20: What does continue do inside a loop?

A. Ends the entire program
B. Skips the current iteration and moves to the next one
C. Stops the loop permanently""",
                "b",
            )
            * 2
        )
        time.sleep(5)
        print("Calculating your final Grade...")
        time.sleep(7)
        if final_exam_score < 20:
            print("You Failed")
            final_exam_score = 0
            time.sleep(5)
            print(
                "Returning to Exam tab , Please study harder and retake the exam soon"
            )
            return
        elif final_exam_score >= 20:
            print("Passed")
            time.sleep(5)
            print(f"your final exam score is {final_exam_score} / 40")
            print("Check you final score at stats (in the main menu)")
            time.sleep(5)
            return

    else:
        final_exam_score = final_exam_score + (
            question(
                """Question 1: What will print(type(4.5)) show?

A. Float
B. Integer
C. String
""",
                "a",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 2: What will this code display?

x = 4
x = x + 3
print(x)

A. 4
B. 7
C. 3

""",
                "b",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 3: What will this code display?

print("Py" + "thon")

A. Py thon
B. Py+thon
C. Python""",
                "c",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 4: What will print(9 // 2) display?

A. 4
B. 4.5
C. 5
""",
                "a",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 5: What will print(9 % 2) display?

A. 4
B. 1
C. 2""",
                "b",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 6: What type of value does input() return by default?

A. Integer
B. Float
C. String""",
                "c",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 7: What will int("12") produce?

A. The integer 12
B. The string "12"
C. The float 12.0""",
                "a",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 8: What symbol must be placed at the end of an if statement header?

A. Semicolon ;
B. Colon :
C. Comma ,
""",
                "b",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 9: What does the != operator mean?

A. Equal to
B. Greater than
C. Not equal to""",
                "c",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 10: When does the and operator return True?

A. When both conditions are True
B. When at least one condition is True
C. When both conditions are False""",
                "a",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 11: What happens when you call a function?

A. Python deletes the function
B. The function's code runs
C. The program automatically ends""",
                "b",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 12: What is an argument?

A. A variable created inside every loop
B. The name of a function
C. A value passed to a function when it is called""",
                "c",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 13: What does a function return if it has no return statement?

A. None
B. Zero
C. False""",
                "a",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 14: What numbers will this loop display?

for i in range(1, 4):
    print(i)

A. 0, 1, 2, 3
B. 1, 2, 3
C. 1, 2, 3, 4""",
                "b",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 15: When is the condition of a while loop checked?

A. Only after the loop finishes
B. Only once when the program starts
C. Before each iteration""",
                "c",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 16: What does break do inside a loop?

A. Exits the loop immediately
B. Skips only the current iteration
C. Restarts the loop""",
                "a",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 17: What does continue do inside a loop?

A. Ends the entire program
B. Skips the rest of the current iteration
C. Stops the loop permanently""",
                "b",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 18: What will this code display?

print("Hello")

A. Nothing
B. "print Hello"
C. Hello""",
                "c",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 19: What is the first index of a string in Python?

A. 0
B. 1
C. -1""",
                "a",
            )
            * 2
        )
        final_exam_score = final_exam_score + (
            question(
                """Question 20: Why do we use try and except?

A. To create a new function
B. To handle errors in a program
C. To repeat a block of code""",
                "b",
            )
            * 2
        )
        time.sleep(5)
        print("Calculating your final Grade...")
        time.sleep(7)
        if final_exam_score < 20:
            print("You Failed")
            final_exam_score = 0
            time.sleep(5)
            print(
                "Returning to Exam tab , Please study harder and retake the exam soon"
            )
            return
        elif final_exam_score >= 20:
            print("Passed")
            time.sleep(5)
            print(f"your final exam score is {final_exam_score} / 40")
            print("Check you final score at stats (in the main menu)")
            time.sleep(5)
            return


# The stats tab
def stats_tab():
    global a1_score, a2_score, a3_score, a4_score, q1_score, q2_score, m1_score, m2_score, final_exam_score
    while True:

        print("""Choose what stats you want to see
        1.Assignements
        2.Quizes
        3.Midterm
        4.Final exam score
        5.Your final total grade
        6.Return to main menu""")
        try:

            stats_entry = int(input("Choose a number between 1 and 6"))
            if stats_entry == 1:
                if a1_score == 0:
                    print(f"Assignment 1 not taken yet")
                elif a1_score > 0:
                    print(f"Assignement 1 score : {a1_score}")
                if a2_score == 0:
                    print("Asignement 2 not taken yet")
                elif a2_score > 0:
                    print(f"Assignment 2 score : {a2_score}")
                if a3_score == 0:
                    print(f"Assignment 3 not taken yet")
                elif a3_score > 0:
                    print(f"Assignement 3 score : {a3_score}")
                if a4_score == 0:
                    print("Asignement 4 not taken yet")
                elif a4_score > 0:
                    print(f"Assignment 4 score : {a4_score}")

            elif stats_entry == 2:
                if q1_score == 0:
                    print(f"Quiz 1 not taken yet")
                elif q1_score > 0:
                    print(f"Quiz 1 score : {q1_score}")
                if q2_score == 0:
                    print("Quiz 2 not taken yet")
                elif q2_score > 0:
                    print(f"Quiz 2 score : {q2_score}")

            elif stats_entry == 3:
                if m1_score == 0:
                    print(f"Midterm 1 not taken yet")
                elif m1_score > 0:
                    print(f"Midterm 1 score : {m1_score}")
                if m2_score == 0:
                    print("Midterm 2 not taken yet")
                elif m2_score > 0:
                    print(f"Midterm 2 score : {m2_score}")
            elif stats_entry == 4:
                if final_exam_score == 0:
                    print(f"Final exam not taken yet")
                elif final_exam_score > 0:
                    print(f"Final exam score : {final_exam_score}")

            elif stats_entry == 5:
                total_grade_calculation()

            elif stats_entry == 6:
                return
            else:
                print("Please enter a number between 1 and 6")

        except ValueError:
            print("Please enter a number from 1 - 6")


# Independent total grade calculation function
def total_grade_calculation():
    global assignements, quizes, midterm_exams, final_exam_score, totalgrade

    totalgrade = assignements + quizes + midterm_exams + final_exam_score

    if final_exam_score >= 20:
        print(f"Your total grade is :  {totalgrade }/ 100 ")
        time.sleep(10)
        return

    elif final_exam_score == 0:
        print(
            "You havent taken the final exam yet (or failed) , pass it to calculate total grade"
        )
        time.sleep(10)
        return


starting_menu()
