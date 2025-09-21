# List of numbers
numbers = [2, 3, 2, 5, 3, 2, 4]

# Create an empty dictionary to store how many times each number appears
count_dict = {}

# Loop through each number in the list
for num in numbers:
    # If the number is already in the dictionary, add 1 to its count
    if num in count_dict:
        count_dict[num] += 1
    # If the number is not in the dictionary, add it with count 1
    else:
        count_dict[num] = 1

# Print how many times each number appears
for number, count in count_dict.items():
    print(f"{number} appears {count} times")
