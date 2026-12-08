Faith Zindaba Mubanga, Cohort C, Brief Chosen: Grade checker 

To run main.py specifically in VScode, first open the folder where main.py was stored and click it to open it in the editor. You can either run main.py by clicking the triangle symbol icon on the top right corner of the editor or press run at the top left corner of the editor and click run without debugging.

Live APP link: https://majorwise-grade-garden.lovable.app

TEST TABLE from APP
_____________________________________________________________________________________________________
TEST      |                  Inputs                   |   Outputs
#1        | Major(Law), Courses & Scores( FDE(80),    |  Average Score (71.66666666666667) Verdict:
          | WOC(60), Caculus(75))                     |   Pass with merit. Congratulations
_____________________________________________________________________________________________________
#2        | Major(ART)                                | Invalid major
_____________________________________________________________________________________________________
#3        | Major(Computer Science), Courses & Scores | Score must be between 0 and 100
          |  (FDE(105))                               |
_____________________________________________________________________________________________________
#4        | Major(Law), Courses & Scores( FDE(31),    |  Average Score (40.66666666666664) Verdict:
          |  WOC(42), Caculus(49))                    |  Fail. Keep pushing and try again
_____________________________________________________________________________________________________
#5        | Major( Business Adminstration), Courses   |  Average Score (91.0) Verdict:
          |  & Scores ( FDE(80), WOC(95), CS_111(98)) |    Pass with distinction. Congratulations
______________________________________________________________________________________________________

When a major that is not part of the majors the apps takes is entered it outputs "invalid major" and one cannot proceed until they put a valid one. If a score is above 100 or below 0 the output is "score must be between 0 and 100" and one cannot proceed to input another course until they put a valid score.


Reflection 
 1. Which parts of your Python code (calculations, conditions, input checks) can you still recognise in the app, and which disappeared or changed? 
    I can recognize the input for major and the courses, restrictions for majors and scores, assignment of grades, their prints, average and verdict prints. Parts that disappeared are the exact details for scores, average and how average is calculated. 

 2. Did the app ever give a different answer from your Python? What caused it, and how did you find out?
    The app did not give different answers from python.

 3. What did the AI add that you didn't ask for? Was any of it wrong or unnecessary? 
    The AI did not add anything. Changes made was a result of the prompts given, which where necessary for the app.
    
 4. Who could actually use this app, and what would you need to change before giving it to them?
    University students could use the app. I would need to add more majors because the app has limited majors and add specifics to majors e.g. electrical engineering instead of just engineering.

