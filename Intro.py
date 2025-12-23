# Intro_Module_3.py

print("\n===================================")
print("  CyberVets Python - Module 3 ")
print("  Functions & Code Organization ")
print("===================================\n")

print("In Module 3, you will learn:")
print("- What functions are and why we use them")
print("- How to create (define) a function")
print("- How to call a function")
print("- Using parameters and return values")
print("- Organizing your code to make it cleaner and reusable\n")

print("This module is self-paced. Take your time and experiment!\n")

print("Choose a lesson:")
print("1 - What is a Function?")
print("2 - Defining and Calling Functions")
print("3 - Parameters and Arguments")
print("4 - Return Values")
print("5 - Mini Project\n")

choice = input("Enter the number of the lesson you want to start with: ")

if choice == "1":
    import Lesson_1_What_Is_A_Function
elif choice == "2":
    import Lesson_2_Defining_Functions
elif choice == "3":
    import Lesson_3_Parameters
elif choice == "4":
    import Lesson_4_Return_Values
elif choice == "5":
    import Lesson_5_Function_Mini_Project
else:
    print("Invalid choice. Please run Intro_Module_3.py again.")
    exit()
