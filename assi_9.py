import math  # To use square root function

# Step 1: Data set
data = [50, 55, 60, 65, 70]

# Step 2: Calculate the mean
total = sum(data)
count = len(data)
mean = total / count

# Step 3: Calculate standard deviation
squared_differences = []
for num in data:
    diff = num - mean
    squared = diff ** 2
    squared_differences.append(squared)

variance = sum(squared_differences) / count
std_deviation = math.sqrt(variance)

# Step 4: Calculate Z-score for each value
print("Data:", data)
print("Mean:", mean)
print("Standard Deviation:", std_deviation)
print("\nZ-scores:")

for value in data:
    z_score = (value - mean) / std_deviation
    print(f"Z-score of {value} is {z_score}")
