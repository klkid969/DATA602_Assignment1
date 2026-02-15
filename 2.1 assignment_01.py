# Q1
# This program gets three test scores and displays their average.
# It congratulates the user if the average is a high score.
# The HIGH_SCORE constant holds the value that is considered a high score.

HIGH_SCORE = 95

# Get the test scores from the user.
# input() always returns a string, so we must convert the values to integers.
test1 = int(input('Enter the score for test 1: '))
test2 = int(input('Enter the score for test 2: '))
test3 = int(input('Enter the score for test 3: '))

# Calculate the average test score.
# Parentheses are required so all three test scores are added before dividing by 3.
average = (test1 + test2 + test3) / 3

# Print the average.
print('The average score is', average)

# If the average is a high score, congratulate the user.
# Variable names are case-sensitive, so HIGH_SCORE must match exactly.
if average >= HIGH_SCORE:
    print('Congratulations!')
    print('That is a great average!')


# Q2
# This program calculates the area of two rectangles.

# Get dimensions for rectangle 1
length1 = float(input("Enter the length of rectangle 1: "))
width1 = float(input("Enter the width of rectangle 1: "))

# Calculate area of rectangle 1
area1 = length1 * width1

# Get dimensions for rectangle 2
length2 = float(input("Enter the length of rectangle 2: "))
width2 = float(input("Enter the width of rectangle 2: "))

# Calculate area of rectangle 2
area2 = length2 * width2

# Display the results
print("The area of rectangle 1 is:", area1)
print("The area of rectangle 2 is:", area2)


# Q3
# This program asks for a user's name and age, then prints a birthday message.

# Get the user's name
name = input("Enter your first name: ")

# Get the user's age and convert it to an integer
age = int(input("Enter your age: "))

# Print the birthday message
print("Happy birthday,", name + "!")
print("You are", age, "years old today!")
