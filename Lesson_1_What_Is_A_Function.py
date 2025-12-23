print("\n============================")
print("   Lesson 1: What is a Function?")
print("============================\n")

print("""In this lesson you will learn:
- What a function is
- Why functions are useful
- How functions reduce repeated code\n""")

# -----------------------------
# EXPLANATION
# -----------------------------

print("FUNCTION BASICS\n")

print("""A function is a reusable block of code.
You define it once and use it whenever needed.\n""")

print("""Example:

def greet():
    print("Hello!")

greet()
""")

input("\nPress Enter to continue to the exercises.\n")

# -----------------------------
# EXERCISES
# -----------------------------

# Exercise 3.1
print("\n============================")
print("      Exercise 3.1          ")
print("============================\n")

print("Create a function called greet() that prints a welcome message.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def greet():
    print("Welcome to CyberVets Python!")

greet()
""")

input("\nPress Enter to continue to the next exercise.\n")

# Exercise 3.2
print("\n============================")
print("      Exercise 3.2          ")
print("============================\n")

print("Create a function that prints your favorite programming language.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def favorite_language():
    print("Python is my favorite language!")

favorite_language()
""")

input("\nPress Enter to continue to the next exercise.\n")

# Exercise 3.3
print("\n============================")
print("      Exercise 3.3          ")
print("============================\n")

print("Write two different functions that print two different messages.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def message_one():
    print("Functions are powerful!")

def message_two():
    print("Functions save time!")

message_one()
message_two()
""")

input("\nPress Enter to continue to the next exercise.\n")

# Exercise 3.4
print("\n============================")
print("      Exercise 3.4          ")
print("============================\n")

print("Why would using a function be better than repeating code?\n")
input("Press Enter to see the answer.\n")

print("""ANSWER:
Functions reduce repetition, make code easier to read,
and allow you to reuse logic without rewriting it.
""")

print("\nEnd of Lesson 1.\n")

next_lesson = input("Proceed to Lesson 2 on Defining Functions? (yes/no): ").lower()
if next_lesson == "yes":
    import Lesson_2_Defining_Functions
else:
    print("Thank you for learning with CyberVets Python!")
    exit()
