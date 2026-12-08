#student major
Major = input(" Major: ")
# Restriction of majors: Majors only include Engineering, Economics, Business Adminstration, Computer Science, Law, and Management and Information Systems.
if (
    Major == "Engineering" 
    or Major == "Economics" 
    or Major == "Business Adminstration"
    or Major == "Computer Science" 
    or Major == "Law" 
    or Major == "Management and Information Systems"
     ):
  print(" Enter courses")

   # Course input
   Course_1 = input("Course: ")
   Score_1 = float(input("Score_1: "))
   Course_2 = input("Course:")
   Score_2 = float(input("Score_2: "))
   Course_3 = input("Course: ")
   Score_3 = float(input("Score_3: "))
   # Restriction of courses: courses only include Engineering Calculus, Intro to Engineering, Intro to Computing and Information Systems , Written and Oral Communication, FDE I, Calculus I and Leadership I
    if (
    Course_1 == "Engineering Calculus" 
    or Course_1 == "Intro to Engineering" 
    or Course_1 == "Intro to Computing and Information Systems" 
    or Course_1 == "Written and Oral Communication" 
    or Course_1 == "FDE I" 
    or  Course_1 == "Calculus I"
    or Course_1 == "Leadership I"
    ):
       print(" Enter Score")
    else:
       print(" Invalid Course")

    if (
       Course_2 == "Engineering Calculus" 
       or Course_2 == "Intro to Engineering" 
       or Course_2 == "Intro to Computing and Information Systems" 
       or Course_2 == "Written and Oral Communication"
       or Course_2 == "FDE I" 
       or  Course_2 == "Calculus I" 
       or Course_2 == "Leadership I"
       ):
        print(" Enter Score")
    else:
        print(" Invalid Course")

    if (
       Course_3 == "Engineering Calculus" 
       or Course_3 == "Intro to Engineering" 
       or Course_3 == "Intro to Computing and Information Systems" 
       or Course_3 == "Written and Oral Communication" 
       or Course_3 == "FDE I"
       or  Course_3 == "Calculus I" 
       or Course_3 == "Leadership I"
       ):
        print(" Enter Score")
    else:
        print(" Invalid Course")



    # Restriction of Score entry: Between 0 and 100
      while Score_1  < 0 or Score_1  > 100:
      print (" Score must be between 0 and 100")
      Score_1 = float(input("Score_1: "))
      while Score_2  < 0 or Score_2 > 100:
      print (" Score must be between 0 and 100")
      Score_2 = float(input("Score_2: "))
      while Score_3  < 0 or Score_3 > 100:
      print (" Score must be between 0 and 100" )
      Score_3 = float(input("Score_3: "))

    # Assignment of grades for Score_1
      if  Score_1  >=  80  and  Score_1  <=  100:
       print(" A, pass congratualtions.")
      elif  Score_1  >=  70  and  Score_1  < 80:
       print(" B, pass great job.")
      elif Score_1  >=  60  and  Score_1  <  70:
       print(" C, pass but keep pushing.")
      elif Score_1  >=  50 and  Score_1  <  60:
       print(" D, pass but keep pushing.")
      else:
       print(" F, fail")

    # Assignment of grades for Score_2
      if  Score_2  >=  80  and  Score_2  <=  100:
       print(" A, pass congratualtions.")
      elif  Score_2  >=  70  and  Score_2  <  80:
       print(" B, pass great job.")
      elif Score_2 >=  60  and  Score_2 <  70:
       print(" C, pass but keep pushing.")
      elif Score_2  >=  50 and  Score_2 <  60:
       print(" D, pass but keep pushing.")
      else:
       print(" F, fail")

    # Assignment of grades for Score_3
      if  Score_3  >=  80  and  Score_3 <=  100:
       print(" A, pass congratualtions.")
      elif  Score_3 >=  70  and  Score_3  <  80:
       print(" B, pass great job.")
      elif Score_3  >=  60  and  Score_3  < 70:
       print(" C, pass but keep pushing.")
      elif Score_3  >=  50 and  Score_3  <  60:
       print(" D, pass but keep pushing.")
      else:
       print(" F, fail")

      #Calculate average
       Average = ( Score_1 + Score_2 + Score_3)/3
       print (" Average Score:", Average)

      #Verdict
       if Average >= 80 and Average <= 100:
        print(" verdict: Pass with distinction. Congratualtions")
       elif Average >= 70 and Average < 80:
        print(" Verdict: Pass with merit.Congratulations")
       elif Average >= 60 and Average < 70:
        print(" Verdict: Pass with credit.Great job")
       elif Average >= 50 and Average < 60:
        print(" Verdict: Standard pass. Well done")
       else:
        print(" Verdict: Fail.")
 else:
  print(" Invalid Major")