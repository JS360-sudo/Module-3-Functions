print("\n============================")
print("  Lesson 2: Defining Functions")
print("============================\n")

print("""In this lesson you will learn:
- How to define a function
- How to call a function
- Naming best practices\n""")

print("Functions are defined using the def keyword.\n")

input("Press Enter to continue.\n")

# Exercise 3.5
print("\n============================")
print("      Exercise 3.5          ")
print("============================\n")

print("Define a function called say_hello() and call it.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def say_hello():
    print("Hello!")

say_hello()
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.6
print("\n============================")
print("      Exercise 3.6          ")
print("============================\n")

print("Create a function that prints today's task.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def todays_task():
    print("Practice Python functions")

todays_task()
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.7
print("\n============================")
print("      Exercise 3.7          ")
print("============================\n")

print("Create a function that prints your name.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def print_name():
    print("My name is Student")

print_name()
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.8
print("\n============================")
print("      Exercise 3.8          ")
print("============================\n")

print("What happens if you define a function but never call it?\n")
input("Press Enter to see the answer.\n")

print("""ANSWER:
The code inside the function will NOT run
until the function is called.
""")

next_lesson = input("\nProceed to Lesson 3 on Parameters? (yes/no): ").lower()
if next_lesson == "yes":
    print("\nProceeding to Lesson 3...")
else:
    print("\nThank you for learning with us. Goodbye!")
    exit()