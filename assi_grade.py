#write a program to find the grade of a student based on thier sbuject marks using if else statement also user can enter the number of subjects and every subject and the marks of each subject out 100 
# Program to calculate average marks and grade for 5 subjects

total = 0

for i in range(1, 6):
    marks = int(input(f"Enter marks for subject {i} (out of 100): "))
    total += marks

avg = total / 5

print(f"\nAverage Marks: {avg:.2f}")

if avg >= 90:
    print("Grade: A")
elif avg >= 75 and avg <= 89:
    print("Grade: B")
elif avg >= 60 and avg <= 74:
    print("Grade: C")
else:
    print("Grade: D")
