#student management project with function

def get_name():
    name = input("Enter your name: ")
    return name

def get_age():
    age = int(input("Enter your age: "))
    return age


# Main program

name =get_name()
age =get_age()

# Enter marks of 3 subjects

total = 0

for i in range(1, 4):
    while True:
        marks = int(input(f"Enter your marks {i}: "))

        if marks < 0 or marks > 100:
            print("Invalid marks, please enter between 0 to 100")
            continue

        break

    total = total + marks

# Calculate percentage

percentage = total / 300 * 100

# Final student report

print("Student Name:", name)
print("Student Age:", age)
print("Total Marks:", total)
print("Percentage:", percentage)

# Pass or Fail

if percentage < 40:
    print("You are FAIL")
else:
    print("You are PASS")

# Grade calculation

if percentage >= 90:
    print("GRADE A")
elif percentage >= 75:
    print("GRADE B")
elif percentage >= 60:
    print("GRADE C")
elif percentage >= 40:
    print("GRADE D")
else:
    print("GRADE FAIL")
