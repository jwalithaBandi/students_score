
name = input("Enter student name: ")

maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

# Validate marks
if (maths < 0 or maths > 100) or (science < 0 or science > 100) or (english < 0 or english > 100):
    print("Invalid marks entered")
    exit()

# Calculations
total = maths + science + english
average = total / 3

# Determine Pass / Fail
if maths < 40 or science < 40 or english < 40:
    status = "FAIL"
    grade = None
else:
    status = "PASS"
    if average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 40:
        grade = "C"

# Display output
print("
Student Name:", name)
print("Total Marks:", total)
print("Percentage:", format(average, ".2f"))
print("Status:", status)

if status == "PASS":
    print("Grade:", grade)

