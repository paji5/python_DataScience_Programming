import math  # Importing math to use square root function

# Data set
data = [5, 10, 15, 20, 25]

# Step 1: Find the mean (average)
n = len(data)
mean = sum(data) / n

# Step 2: Find the squared differences from the mean
squared_differences = []
for value in data:
    difference = value - mean
    squared = difference ** 2
    squared_differences.append(squared)

# Step 3: Calculate variance (average of squared differences)
variance = sum(squared_differences) / n

# Step 4: Calculate standard deviation (square root of variance)
standard_deviation = math.sqrt(variance)

# Print the results
print("Data set:", data)
print("Mean:", mean)
print("Variance:", variance)
print("Standard Deviation:", standard_deviation)
