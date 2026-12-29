# age=int(input("Your age? "))
# print(age)

#with a net
# try:
#     age=int(input("Your age? "))
#     print(f"Congrats! you are {age} years old.")
# except ValueError:
#     print("That wasn't a whole number-enter digits.")
# finally:
#     print("Thanks for using the age tool.")

#FileNotFoundError
# with open("file1.txt","w") as f:
#     f.write("Hi there! I'm from file1.txt")

# try:
#     with open("file1.txt","r") as f:
#         line=f.readline()
#         print(line)
# except FileNotFoundError:
#     print("File not found!")
# finally:
#     print("Thanks for using the file reading tool.")

#KeyError
# student={"name":"Sadia",
#          "age": 21,
#          "course":"Python Learning"}
# try:
#     age=student["age"]
#     print(f"Age: {age}")
#     cgpa=student["cgpa"]
#     print(f"CGPA: {cgpa}")
# except KeyError:
#     print("Invalid key access.")
# finally:
#     print(f"Thanks {student["name"]} for using student info tool.")

#ZeroDivisionError
a=10 
b=0
try:
    div=a/b
    print(f"{a} divided by {b} is: {div}")
except ZeroDivisionError:
    print("Division by zero error!")
finally:
    print(f"Original values= a: {a} | b: {b}")