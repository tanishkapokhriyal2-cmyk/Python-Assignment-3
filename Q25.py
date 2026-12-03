"""Assignment 3 - Question 25: Check whether two strings are equal, ignoring their case."""

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if str1.lower() == str2.lower():
    print("The two strings are equal (ignoring case).")
else:
    print("The two strings are NOT equal.")
