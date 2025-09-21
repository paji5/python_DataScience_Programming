import statistics

# Define the data set
data = [12, 15, 20, 20, 25, 30, 30, 30]

# Calculate mean, median, and mode
mean = statistics.mean(data)
median = statistics.median(data)
mode = statistics.mode(data)

# Print the results
print("Data set:", data)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
