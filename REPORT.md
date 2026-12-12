# Project Report: AI Personalized Learning Assistant
Neha Samudrala (DAS014297)

## Aim
To suggest what a student should study next, based on their scores.

## Working
1. A new student gives a name and picks a learning style.
2. Modules have a level (1-3) and an earlier module that must be passed (60 marks).
3. A score of 80 or more raises the student's level; below 40 lowers it.
4. Unlocked modules closest to the student's level are recommended.
5. Data is saved in a JSON file.
6. K-Means groups sample students by score and study hours.

## Limitations
The grouping uses sample data. The learning style is chosen by the student and does not change the recommendations.

## Future scope
A web page using Flask and quizzes for each module.

## What I learned
I learned how to run a Python program in Google Colab and give input to it. I saw how marks change the student level and the next suggested module, and how K-Means shows students in groups. I also learned to upload project files to GitHub with commit messages.

At first, giving inputs in Colab and uploading files to GitHub were new steps for me.
