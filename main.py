# student major
Major = input(" Enter Major: ")
# Restriction of majors: Majors only include Engineering, Economics, Business Adminstration, Computer Science, Law, and Management and Information Systems.
while not (
    Major == "Engineering"
    or Major == "Economics"
    or Major == "Business Adminstration"
    or Major == "Computer Science"
    or Major == "Law"
    or Major == "Management and Information Systems"
):
  print(" Invalid Major")
  Major = input(" Enter Major: ")

# Course_1 input
Course_1 = input(" Enter Course 1: ")
Score_1 = float(input("Enter Score 1: "))

# Restriction of Score entry: Between 0 and 100
while Score_1 < 0 or Score_1 > 100:
  print(" Score must be between 0 and 100")
  Score_1 = float(input("Enter Score 1: "))

# Assignment of grades for Score_1
if Score_1 >= 80 and Score_1 <= 100:
  print(" A, pass congratualtions.")
elif Score_1 >= 70 and Score_1 < 80:
  print(" B, pass great job.")
elif Score_1 >= 60 and Score_1 < 70:
  print(" C, pass but keep pushing.")
elif Score_1 >= 50 and Score_1 < 60:
  print(" D, pass but keep pushing.")
else:
  print(" F, fail. Keep pushing and try again next time.")

# Course_2 input
Course_2 = input("Enter Course 2: ")
Score_2 = float(input("Enter Score 2: "))

# Restriction of Score entry for Score_2: Between 0 and 100
while Score_2 < 0 or Score_2 > 100:
  print(" Score must be between 0 and 100")
  Score_2 = float(input("Enter Score 2: "))

# Assignment of grades for Score_2
if Score_2 >= 80 and Score_2 <= 100:
  print(" A, pass congratualtions.")
elif Score_2 >= 70 and Score_2 < 80:
  print(" B, pass great job.")
elif Score_2 >= 60 and Score_2 < 70:
  print(" C, pass but keep pushing.")
elif Score_2 >= 50 and Score_2 < 60:
  print(" D, pass but keep pushing.")
else:
  print(" F, fail. Keep pushing and try again next time.")

# Course_3 input
Course_3 = input("Enter Course 3: ")
Score_3 = float(input("Enter Score 3: "))

# Restriction of Score entry for Score_3: Between 0 and 100
while Score_3 < 0 or Score_3 > 100:
  print(" Score must be between 0 and 100")
  Score_3 = float(input("Enter Score 3: "))

# Assignment of grades for Score_3
if Score_3 >= 80 and Score_3 <= 100:
  print(" A, pass congratualtions.")
elif Score_3 >= 70 and Score_3 < 80:
  print(" B, pass great job.")
elif Score_3 >= 60 and Score_3 < 70:
  print(" C, pass but keep pushing.")
elif Score_3 >= 50 and Score_3 < 60:
  print(" D, pass but keep pushing.")
else:
  print(" F, fail. Keep pushing and try again.")

# Calculate average
Average = (Score_1 + Score_2 + Score_3) / 3
print(" Average Score:", Average)

# Verdict
if Average >= 80 and Average <= 100:
  print(" verdict: Pass with distinction. Congratualtions")
elif Average >= 70 and Average < 80:
  print(" Verdict: Pass with merit.Congratulations")
elif Average >= 60 and Average < 70:
  print(" Verdict: Pass with credit. Great job")
elif Average >= 50 and Average < 60:
  print(" Verdict: Standard pass. Well done")
else:
  print(" Verdict: Fail. Keep pushing and try again.")