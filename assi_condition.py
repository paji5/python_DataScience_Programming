# wap a program in pyhton that takes student's marks us input and display the grade using condition -

#for marks >= 90
#grade 75 - 89
#grade 60 - 74
#grade for below 60

marks = int(input("Enter student's marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75 and marks <= 89:
    print("Grade: B")
elif marks >= 60 and marks <= 74:
    print("Grade: C")
else:
    print("Grade: D")