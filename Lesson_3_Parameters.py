print("\n============================")
print(" Lesson 3: Parameters & Arguments")
print("============================\n")

print("""Parameters allow data to be passed into a function.\n""")

input("Press Enter to continue.\n")

# Exercise 3.9
print("\n============================")
print("      Exercise 3.9          ")
print("============================\n")

print("Create a function that accepts a name and prints a greeting.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def greet(name):
    print("Hello", name)

greet("Alex")
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.10
print("\n============================")
print("      Exercise 3.10         ")
print("============================\n")

print("Create a function that accepts age and prints it.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def show_age(age):
    print("You are", age, "years old")

show_age(25)
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.11
print("\n============================")
print("      Exercise 3.11         ")
print("============================\n")

print("Create a function that accepts two numbers and prints their sum.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def add_numbers(a, b):
    print(a + b)

add_numbers(3, 4)
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.12
print("\n============================")
print("      Exercise 3.12         ")
print("============================\n")

print("What is the difference between a parameter and an argument?\n")
input("Press Enter to see the answer.\n")

print("""ANSWER:
Parameters are variables in the function definition.
Arguments are the values passed into the function.
""")

next_lesson = input("\nProceed to Lesson 4 on Return Values? (yes/no): ").lower()
if next_lesson == "yes":
    import Lesson_4_Return_Values
else:
    print("Thank you for learning with us!")
    exit()