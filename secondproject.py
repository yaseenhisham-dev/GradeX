import time
import random

#Main variables of the GradeX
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


#Main functions of GradeX

def starting_menu(): #Starting Menu (The main function)
    
    while True :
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
                             assignments_tab()

                elif menu_input == 2:
                             quizes_tab()

                elif menu_input == 3:
                             midterm_tab()


                elif menu_input == 4:
                        if final_exam_score >=10 :
                                print("Final exam already taken")
                                continue

                        elif assignements >= 10 and quizes >= 5 and midterm_exams >= 15 :
                                final_exam_tab()

                        else :
                                print("Not ready yet , must get atleast 50%% score in each of Assignements , Quizes , Midterm exams")
                                continue

                
                elif menu_input == 5:
                        grade_calculation_system()

                elif menu_input == 6:
                        stats_tab()

                else :
                        print("PLease enter a number between 1 and 6")


        except ValueError :
                print("Please enter a number between 1 and 6")



#Grade Calculation system
def grade_calculation_system():
    
    global assignements , quizes , midterm_exams , final_exam_score

    while True :

        print('''Students guide : How total grade is calculated : 
    Assignements : 20%
    Quizes : 10%
    midterm_exam : 30%
    final_exam = 40%''')
        
        guide_entry = input("Return to main menu? (Y/N):  ")

        if guide_entry == "Y":
                return
        
        elif guide_entry == "N":
                continue

        else :
                print("Please choose Y or N")

#The assignment tab ( The main assignement function)
def assignments_tab():
    
    global a1_score , a2_score , a3_score , a4_score , assignements

    while True : 
            
        print("Welcome to assignements tab , #note : an assignement cant be retaken unless score = zero")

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
                            if a1_score > 0 :
                                    print("Already taken")
                                    continue
                            
                            elif a1_score == 0 :
                                      print("Assinment 1 Starts in 5 seconds")
                                      time.sleep(5)
                                      a1_score = assignemet_system("Assignment 1" ,a1_score , "" , "" , "", "" , "")
                                      assignements = assignements + a1_score
                            
                    elif a1_entry == "N":
                            print("Cant join Assignement 1 unless you finish class 1")
                            continue
                    
            elif assignement_input == 2:
                        a2_entry = input("Have yo finished class 2? (Y/N)")
                        if a2_entry == "Y" :

                                if a2_score > 0 :
                                    print("Already taken")
                                    continue

                                elif a2_score == 0 :
                                      print("Assinment 2 Starts in 5 seconds")
                                      time.sleep(5)
                                      a2_score = assignemet_system("Assignment 2" ,a2_score , "" , "" , "", "" , "")
                                      assignements = assignements + a2_score
                            
                        elif a2_entry == "N":
                            print("Cant join Assignement 2 unless you finish class 2")
                            continue
                
            elif assignement_input == 3 :
                  a3_entry = input("Have yo finished class 3? (Y/N)")
                  if a3_entry == "Y" :
                            if a3_score > 0 :
                                    print("Already taken")
                                    continue
                            
                            elif a3_score == 0 :
                                      print("Assinment 3 Starts in 5 seconds")
                                      time.sleep(5)
                                      a3_score = assignemet_system("Assignment 3" ,a3_score , "" , "" , "", "" , "")
                                      assignements = assignements + a3_score

                  elif a3_entry == "N":
                            print("Cant join Assignement 3 unless you finish class 4")
                            continue
                  
            elif assignement_input == 4:
                    a4_entry = input("Have yo finished class 4? (Y/N)")
                    if a4_entry == "Y" :
                            if a4_score > 0 :
                                    print("Already taken")
                                    continue
                            
                            elif a4_score == 0 :
                                      print("Assinment 4 Starts in 5 seconds")
                                      time.sleep(5)
                                      a4_score = assignemet_system("Assignment 4" ,a4_score , "" , "" , "", "" , "")
                                      assignements = assignements + a4_score

                    elif a4_entry == "N":
                            print("Cant join Assignement 4 unless you finish class 5")
                            continue    
                    
            elif assignement_input == 5:
                    break
            
            else:
                    print("Please enter a number between 1-5")


        except ValueError :
            print("Please enter a number between 1-5")


#Assignment systems (system that runs Assignments Tab)
def assignemet_system(selected_assigneent ,selected_score , selected_q1 , selected_q2 , slected_q3 , selected_q4 , slected_q5):
       
       while True :
        selected_score = selected_score + question(selected_q1)
        selected_score = selected_score + question(selected_q2)
        selected_score = selected_score + question(slected_q3)
        selected_score = selected_score + question(selected_q4)
        selected_score = selected_score + question(slected_q5)

        print(f"Final {selected_assigneent} score is : {selected_score} / 5")

        time.sleep(5)

        return selected_score


#Question function (The question system that the whole GradeX depends on)
def question(text_question , correct_answer):

        while True :
                 print(f'{text_question} choose answer (a/b/c)  : ')
                 student_answer = input("Q1 : (a/b/c)")

                 if student_answer == correct_answer :
                        print("Correct Answer")
                        return 1
                 
                 elif student_answer== "a" or student_answer == "b" or student_answer == "c" :
                        print("Wrong answer")
                        return 0 
                 
                 else:
                    print("Please choose between (a,b,c)")




#Quizes  Tab (The main quizes function)
def quizes_tab():

        global quizes , q1_score , q2_score

        while True :
                print("""welcome to the quizes menu , please choose you quiz
                1.Quiz 1
                2.Quiz 2
                3.Return to main menu""")

                try :
                        quizes_entry1 = int(input("please choose a number from 1 to 3"))

                        if quizes_entry1 == 1:
                                print("Have you finished you first revision class? (class3)  (Y/N)")
                                quizes_entry2 = input("Choose Y or N")

                                if quizes_entry2 == "Y":
                                        if q1_score > 0 :
                                          print("Already taken")
                                          continue

                                        elif q1_score == 0 :
                                                 print("Quiz 1 Starts in 5 seconds")
                                                 time.sleep(5)
                                                 q1_score = quizes_system("Quiz 1" ,q1_score , "" , "" , "", "" , "")
                                                 quizes = quizes + q1_score

                                elif quizes_entry2 == "N":
                                        print("Cant join Quiz 1 until you finish the first revison class")
                                        continue

                                else :
                                       print("Please choose Y or N")
                         
                        elif quizes_entry1== 2:
                                print("Have you finished you second revision class? (class6)  (Y/N)")
                                quizes_entry2 = input("Choose Y oor N")
                                if quizes_entry2 == "Y":
                                        if q2_score > 0 :
                                          print("Already taken")
                                          continue

                                        elif q2_score == 0 :
                                                 print("Quiz 2 Starts in 5 seconds")
                                                 time.sleep(5)
                                                 q2_score = quizes_system("Quiz 2" ,q2_score , "" , "" , "", "" , "")
                                                 quizes = quizes + q2_score

                                elif quizes_entry2 == "N":
                                        print("Cant join Quiz 2 until you finish the second revison class")
                                        continue

                                else :
                                       print("Please choose Y or N")

                        elif quizes_entry1 == 3:
                                print("Returining back to main menu in five seconds")
                                time.sleep(5)
                                return
                        
                        else :
                                print("Please enter a number between 1 and 3")
                except ValueError :
                        print("Please enter a number between 1 and 3")



#Quizes system ( the system that runs within quizes tab )
def quizes_system(selected_quiz , selected_quiz_score , selected_q1 , selected_q2 , selected_q3 , selected_q4 , selected_q5 ,
                  selected_q6 , selected_q7 , selected_q8 , selected_q9 , selected_q10):
        
        global quizes , q1_score , q2_score

        while True :
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)
           selected_quiz_score = selected_quiz_score +  (question("","")*0.5)

           print(f"Final score of {selected_quiz} is {selected_quiz_score} / 5")

           time.sleep(5)

           return selected_quiz_score



#Main midterm function
def midterm_tab():

        global midterm_exams , m1_score , m2_score
        
        print("""Welcome to the midterm exams : 
        1.1st Midterm 
        2.2nd Midterm 
        3.Return to main menu""")

        while True :
                        try :
                                midterm_entry = int(input("Choose 1 or 2 or 3"))
                                if midterm_entry == 1:
                                        print("Have you finished the first 3 classes ? (Y/N)")
                                        midterm_entry2 = input("Y or N")
                                        if midterm_entry2 == "Y":
                                                if m1_score > 0 :
                                                        print("Already taken")
                                                        continue

                                                elif m1_score == 0:

                                                                print("Midterm 1 Starts in 5 seconds")
                                                                time.sleep(5)
                                                                m1_score = midterm_system("Midterm 1" ,m1_score , "" , "" , "", "" , "")
                                                                midterm_exams = midterm_exams + m1_score

                                        elif midterm_entry2 == "N" :
                                                print("Must finish first 3 classes to enter 1st Midterm exam")
                                                break
                                        else :
                                                print("Please enter Y or N")


                                elif midterm_entry == 2:
                                        print("Have you classes(4,5,6) ? (Y/N)")
                                        midterm_entry2 = input("Y or N")
                                        if midterm_entry2 == "Y":
                                                if m2_score > 0 :
                                                        print("Already taken")
                                                        continue

                                                elif m2_score == 0 :
                                                        print("Midterm 2 Starts in 5 seconds")
                                                        time.sleep(5)
                                                        m2_score = midterm_system("Midterm 2" ,m2_score , "" , "" , "", "" , "")
                                                        midterm_exams = midterm_exams + m2_score
                                
                                        elif midterm_entry2 == "N" :
                                                                        print("Must finish classes (4,5,6) to enter 2nd Midterm exam")
                                                                        break
                                        else :
                                                                        print("Please enter Y or N")
                                
                               
                                elif midterm_entry == 3:
                                        return
                                else :
                                        print("please choose a number between 1-3")
                        except ValueError :
                                print("please choose a number between 1-3")



#Midterm system that runs midterm tab function
def midterm_system(selected_midterm , selected_midterm_score , selected_q1 , selected_q2 , selected_q3 , selected_q4 , selected_q5 ,
                  selected_q6 , selected_q7 , selected_q8 , selected_q9 , selected_q10 ,
                  selected_q11 , selected_q12 , selected_q13 , selected_q14 , selected_q15):
        global m1_score , m2_score , midterm_exams
        while True :
                        selected_midterm_score = selected_midterm_score + question(selected_q1 , "")
                        selected_midterm_score = selected_midterm_score+ question(selected_q2 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q3 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q4 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q5, "")
                        selected_midterm_score = selected_midterm_score + question(selected_q6 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q7 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q8 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q9, "")
                        selected_midterm_score = selected_midterm_score + question(selected_q10 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q11 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q12 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q13 , "")
                        selected_midterm_score = selected_midterm_score + question(selected_q14, "")
                        selected_midterm_score = selected_midterm_score + question(selected_q15 , "")
                        print(f"Final score of {selected_midterm} is {selected_midterm_score} / 15")
                        time.sleep(5)
                        return selected_midterm_score


#Final exam main function (tab)
def final_exam_tab():
        while True :
                print('Welcome to final exam , Ready? Y or return to main menu? N')
                final_entry = input("Y/N")
                if final_entry == "Y" :
                        final_exam_system()
                        if final_exam_score >= 20:
                                         return
                elif final_entry == "N" :
                        print("returning to main menu in 5 seconds")
                        time.sleep(5)
                        return
                else :
                        print("Please choose Y or N")


#Final examsystem that runs the final exam tab function
def final_exam_system():

        global final_exam_score

        print('the system chooses randomly a model from 1 , 2 or 3')
        print("Please wait for the system to choose...")

        time.sleep(5)
        model = random.randint(1, 3)
        print(f"Model {model} chosen")
        time.sleep(5)
        print("Launching...")
        time.sleep(5)
        if model == 1 :
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           time.sleep(5)
           print("Calculating your final Grade...")
           time.sleep(7)
           if final_exam_score <20 :
                   print("You Failed")
                   final_exam_score = 0
                   time.sleep(5)
                   print("Returning to Exam tab , Please study harder and retake the exam soon")
                   return
           elif final_exam_score >= 20 :
                   print('Passed')
                   time.sleep(5)
                   print(f"your final exam score is {final_exam_score} / 40")
                   print("Check you final score at stats (in the main menu)")
                   time.sleep(5)
                   return
           
        elif model ==2 :
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           time.sleep(5)
           print("Calculating your final Grade...")
           time.sleep(7)
           if final_exam_score <20 :
                   print("You Failed")
                   final_exam_score = 0
                   time.sleep(5)
                   print("Returning to Exam tab , Please study harder and retake the exam soon")
                   return
           elif final_exam_score >= 20 :
                   print('Passed')
                   time.sleep(5)
                   print(f"your final exam score is {final_exam_score} / 40")
                   print("Check you final score at stats (in the main menu)")
                   time.sleep(5)
                   return

        else :
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           final_exam_score = final_exam_score +  (question("","")*2)
           time.sleep(5)
           print("Calculating your final Grade...")
           time.sleep(7)
           if final_exam_score <20 :
                   print("You Failed")
                   final_exam_score = 0 
                   time.sleep(5)
                   print("Returning to Exam tab , Please study harder and retake the exam soon")
                   return
           elif final_exam_score >= 20 :
                   print('Passed')
                   time.sleep(5)
                   print(f"your final exam score is {final_exam_score} / 40")
                   print("Check you final score at stats (in the main menu)")
                   time.sleep(5)
                   return



#The stats tab
def stats_tab():
        global a1_score , a2_score , a3_score , a4_score , q1_score , q2_score , m1_score , m2_score , final_exam_score
        while True :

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
                                if a1_score == 0 :
                                        print(f"Assignment 1 not taken yet")
                                elif a1_score > 0 :
                                        print(f"Assignement 1 score : {a1_score}")
                                if a2_score == 0 :
                                         print("Asignement 2 not taken yet")
                                elif a2_score > 0:
                                        print(f"Assignment 2 score : {a2_score}")
                                if a3_score == 0 :
                                        print(f"Assignment 3 not taken yet")
                                elif a3_score > 0 :
                                        print(f"Assignement 3 score : {a3_score}")
                                if a4_score == 0 :
                                         print("Asignement 4 not taken yet")
                                elif a4_score > 0:
                                        print(f"Assignment 4 score : {a4_score}")


                                
                        elif stats_entry == 2 :
                                if q1_score == 0 :
                                        print(f"Quiz 1 not taken yet")
                                elif q1_score > 0 :
                                        print(f"Quiz 1 score : {q1_score}")
                                if q2_score == 0 :
                                        print("Quiz 2 not taken yet")
                                elif q2_score > 0:
                                        print(f"Quiz 2 score : {q2_score}")

                                        
                        elif stats_entry == 3:
                                if m1_score == 0 :
                                        print(f"Midterm 1 not taken yet")
                                elif m1_score > 0 :
                                        print(f"Midterm 1 score : {m1_score}")
                                if m2_score == 0 :
                                        print("Midterm 2 not taken yet")
                                elif m2_score > 0:
                                        print(f"Midterm 2 score : {m2_score}")
                        elif stats_entry == 4:
                                if final_exam_score == 0 :
                                        print(f"Final exam not taken yet")
                                elif final_exam_score > 0 :
                                        print(f"Final exam score : {final_exam_score}")

        
                        elif stats_entry == 5:
                                total_grade_calculation()

                        elif stats_entry == 6:
                                return
                        else :
                                print("Please enter a number between 1 and 6")

                except ValueError :
                        print("Please enter a number from 1 - 6")



#Independent total grade calculation function
def total_grade_calculation():
        global assignements , quizes , midterm_exams , final_exam_score , totalgrade

        totalgrade = assignements + quizes + midterm_exams + final_exam_score

        if final_exam_score >= 10 :
                print(f"Your total grade is :  {totalgrade }/ 100 ")
                time.sleep(10)
                return

        elif final_exam_score == 0 :
                print("You havent taken the final exam yet (or failed) , pass it to calculate total grade")
                time.sleep(10)
                return


starting_menu()