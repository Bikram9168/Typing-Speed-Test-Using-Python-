# Typing-Speed-Test-Using-Python-
A simple typing speed calculator 
A simple Typing Speed Test application built using Python that calculates the user's typing speed and typing errors.
This project helps users improve typing accuracy and speed while practicing with randomly selected sentences.
Features:
========
Displays a random paragraph for typing practice
Calculates typing speed (words per second)
Counts typing errors by comparing original text and user input
Beginner-friendly logic using core Python concepts
Random test selection using the 'random' module
Technologies Used:
=================
Python
time module -> for time tracking
random module -> for selecting random text
How the Program Works:
=====================
A random paragraph is selected from a predefined list.
The paragraph is displayed on the screen.
The timer starts as soon as the text is shown.
The user types the text and presses Enter.
The timer stops after input is completed.
The program calculates:
  Typing speed
  Number of errors
Functions Explanation:
=====================
mistake(par_test, user_test)
Purpose:
Counts the number of typing errors by comparing the original text with the user’s input character by character.
How it works:
============
Iterates through each character of the original paragraph
Compares it with the user input
Counts mismatched or missing characters as errors
Returns:
Total number of errors

speed_time(time_s, time_e, user_input)
Purpose:
Calculates the typing speed of the user.
Returns:
Typing speed rounded to the nearest whole number
