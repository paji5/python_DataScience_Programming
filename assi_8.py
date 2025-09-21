import random  # to simulate random coin flips

# Empty list to store the results of each flip
results = []

# Simulate 20 coin flips
for i in range(20):
    flip = random.choice(['Heads', 'Tails'])  # randomly choose Heads or Tails
    results.append(flip)

# Count how many times 'Heads' occurred
heads_count = results.count('Heads')

# Calculate probability of getting Heads
probability_heads = heads_count / 20

# Print the results
print("Coin Flip Results:", results)
print("Number of Heads:", heads_count)
print("Probability of getting Heads:", probability_heads)
