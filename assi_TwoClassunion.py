#two class (A aand B) have students write a program to find 
#find common student in both class (intersection)
#all unqiue student in both class(union)

classA = {"Amit", "Rahul", "Sneha", "Priya", "Arjun"}
classB = {"Rahul", "Sneha", "Karan", "Meena", "Amit"}

common_students = classA.intersection(classB)
all_students = classA.union(classB)

print("\nCommon Students (Intersection):", common_students)
print("All Unique Students (Union):", all_students)