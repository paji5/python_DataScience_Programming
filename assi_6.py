import random  # To generate random numbers

# Generate 10 random numbers between 1 and 100
numbers = []
for i in range(10):
    num = random.randint(1, 100)
    numbers.append(num)

# Calculate the mean
mean = sum(numbers) / len(numbers)

# Print the numbers and the mean
print("Random numbers:", numbers)
print("Mean of the numbers:", mean)
