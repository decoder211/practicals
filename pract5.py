import numpy as np
#ossing a fair coin 20 times and calculating the probabilities of heads and tails.
# Simulate 20 coin tosses
coin_tosses = np.random.choice(['H', 'T'], size=20)

# Count outcomes
heads = np.count_nonzero(coin_tosses == 'H')
tails = np.count_nonzero(coin_tosses == 'T')

# Probabilities
p_heads = heads / 20
p_tails = tails / 20

print("Coin Tosses:", coin_tosses)
print("Probability of Heads:", p_heads)
print("Probability of Tails:", p_tails)

# Simulate 20 die rolls
die_rolls = np.random.randint(1, 7, size=20)

# Experimental probability for each face
for i in range(1, 7):
    count = np.count_nonzero(die_rolls == i)
    prob = count / 20
    print(f"Probability of {i}: {prob}")

# Bag: 5 Red, 3 Pink
bag = ['Red'] * 5 + ['Pink'] * 3

# Simulate 20 draws with replacement
draws_with_replacement = np.random.choice(bag, size=20, replace=True)

# Probabilities
red_count = np.count_nonzero(draws_with_replacement == 'Red')
pink_count = np.count_nonzero(draws_with_replacement == 'Pink')

print("With Replacement:")
print("Probability of Red:", red_count / 20)
print("Probability of Pink:", pink_count / 20)


##
# Simulate 20 draws without replacement (repeat bag when exhausted)
draws_without_replacement = []
while len(draws_without_replacement) < 20:
    draws_without_replacement += list(np.random.choice(bag, size=len(bag), replace=False))

draws_without_replacement = draws_without_replacement[:20]

# Probabilities
red_count = draws_without_replacement.count('Red')
pink_count = draws_without_replacement.count('Pink')

print("Without Replacement:")
print("Probability of Red:", red_count / 20)
print("Probability of Pink:", pink_count / 20)