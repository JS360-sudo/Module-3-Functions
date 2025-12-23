print("\n============================")
print("   Lesson 4: Return Values   ")
print("============================\n")

print("Return values send data back from a function.\n")

input("Press Enter to continue.\n")

# Exercise 3.13
print("\n============================")
print("      Exercise 3.13         ")
print("============================\n")

print("Create a function that returns your favorite number.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def favorite_number():
    return 7

print(favorite_number())
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.14
print("\n============================")
print("      Exercise 3.14         ")
print("============================\n")

print("Create a function that returns the sum of two numbers.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def add(a, b):
    return a + b

result = add(5, 10)
print(result)
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.15
print("\n============================")
print("      Exercise 3.15         ")
print("============================\n")

print("Modify a function to return a value instead of printing it.\n")
input("Press Enter to see the solution.\n")

print("""SOLUTION:
def square(num):
    return num * num

print(square(4))
""")
input("Press Enter to continue to the next exercise.\n")

# Exercise 3.16
print("\n============================")
print("      Exercise 3.16         ")
print("============================\n")

print("Why are return values useful?\n")
input("Press Enter to see the answer.\n")

print("""ANSWER:
Return values allow data to be reused,
stored, and used in other parts of the program.
""")

next_lesson = input("\nProceed to the Mini Project? (yes/no): ").lower()
if next_lesson == "yes":
    import Lesson_5_Function_Mini_Project
else:
    print("Thank you for learning with us!")
    print("Goodbye!")