# Take input from the user
start = int(input("Enter the first number: "))
end = int(input("Enter the second number: "))

# Find the smaller and larger number to handle any order of input
low = min(start, end)
high = max(start, end)

# Print numbers between the two (excluding the inputs themselves)
print("Numbers between", start, "and", end, "are:")
for i in range(low + 1, high):
    print(i)
