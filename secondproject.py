import time

#Main variables
assignements = 0
quizes = 0
midterm_exam = 0
final_exam=0 
a1_score = 0
a2_score = 0
a3_score = 0
a4_score = 0


def starting_menu():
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
    """)
    try :
         menu_input =int(input("enter a number between 1-6"))
         if menu_input == 1 :
                             print
         elif menu_input == 2:
                             print
         elif menu_input == 3:
                             print
         elif menu_input == 4:
                print
         elif menu_input == 5:
                 print
         elif menu_input == 6:
                 print
         else :
                 print("PLease enter a number between 1 and 6")
    except ValueError :
            print("Please enter a number between 1 and 6")

#Grade Calculation system
def grade_calculation_system():
    global assignements , quizes , midterm_exam , final_exam
    print('''Students guide : How total grade is calculated : 
    Assignements : 20%
    Quizes : 10%
    midterm_exam : 30%
    final_exam = 40%''')
    total = 0.2(assignements)+0.1(quizes)+0.3(midterm_exam)+0.4(final_exam)

def assignments_tab():
    global a1_score , a2_score , a3_score , a4_score , assignements
    while True : 
            
        print("Welcome to assignements tab")
        time.sleep(3)
        print("""Choose yor assignement
        1.A1
        2.A2
        3.A3
        4.A4
        5.Return to main menu""")
        try :
            assignement_input = int(input("Choose a nu,ber from 1-5"))
            if assignement_input == 1 :
                    a1_entry = input("Have yo finished class 1? (Y/N)")
                    if a1_entry == "Y" :
                            print("Assinment 1 Starts in 5 seconds")
                            time.sleep(5)
                            assignemet_system("Assignment 1" ,a1_score , "" , "" , "", "" , "")
                            assignements = assignements +a1_score
                            
                    elif assignement_input == "N":
                            print("Cant join Assignement 1 unless you finish class 1")
                            continue
            elif assignement_input == 2:
                        a2_entry = input("Have yo finished class 2? (Y/N)")
                        if a2_entry == "Y" :
                            print("Assinment 2 Starts in 5 seconds")
                            time.sleep(5)
                            assignemet_system("Assignment 2" ,a2_score , "" , "" , "", "" , "")
                            assignements = assignements + a2_score
                            
                        elif assignement_input == "N":
                            print("Cant join Assignement 2 unless you finish class 2")
                            continue
                
            elif assignement_input == 3 :
                  a3_entry = input("Have yo finished class 3? (Y/N)")
                  if a3_entry == "Y" :
                            print("Assinment 3 Starts in 5 seconds")
                            time.sleep(5)
                            assignemet_system("Assignment 3" ,a3_score , "" , "" , "", "" , "")
                            assignements = assignements + a3_score
                            
                  elif assignement_input == "N":
                            print("Cant join Assignement 3 unless you finish class 4")
                            continue
            elif assignement_input == 4:
                    a4_entry = input("Have yo finished class 4? (Y/N)")
                    if a4_entry == "Y" :
                            print("Assinment 4 Starts in 5 seconds")
                            time.sleep(5)
                            assignemet_system("Assignment 4" ,a4_score , "" , "" , "", "" , "")
                            assignements = assignements + a4_score
                            
                    elif assignement_input == "N":
                            print("Cant join Assignement 4 unless you finish class 5")
                            continue    
            elif assignement_input == 5:
                    break
            else:
                    print("Please enter a number between 1-4")
        except ValueError :
            print("Please enter a number between 1-4")


def assignemet_system(selected_assigneent ,selected_score , selected_q1 , selected_q2 , slected_q3 , selected_q4 , slected_q5):
       while True :
        selected_score = selected_score + question(selected_q1)
        selected_score = selected_score + question(selected_q2)
        selected_score = selected_score + question(slected_q3)
        selected_score = selected_score + question(selected_q4)
        selected_score = selected_score + question(slected_q5)
        print(f"Final {selected_assigneent} score is : {selected_score} / 5")
        time.sleep(5)
        return

def question(selected_question):
        while True :
                 selected_question = input("Q1 : (a/b/c)")
                 if selected_question == "a" :
                        print("Correct Answer")
                        return 1
                 elif selected_question == "b" or selected_question == "c" :
                        print("Wrong answer")
                        return 0 
                 else:
                    ("Please choose between (a,b,c)")



