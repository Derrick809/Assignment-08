import random

print("------ Random number basics ------")

# random(): Gives a random float between 0 and 1
# Example: picking a random chance (like probability)
print("random() =", random.random())   # e.g. 0.72 means 72% chance

# randint(a, b): Random integer between a and b (inclusive)
# Example: rolling a dice (1–6)
print("randint(1, 6) =", random.randint(1, 6))

# randrange(start, stop, step): Pick a random number in a range
# Example: choosing a random even number between 0 and 10
print("randrange(0, 10, 2) =", random.randrange(0, 10, 2))

# uniform(a, b): Random float between a and b
# Example: picking a random decimal number between 1 and 10
print("uniform(1, 10) =", random.uniform(1, 10))


print("\n------ Random choices ------")

# choice(seq): Pick one random item from a list
# Example: picking a random color
colors = ["red", "blue", "green", "yellow"]
print("choice(colors) =", random.choice(colors))

# choices(seq, k=n): Pick n random items (with replacement)
# Example: picking 3 random fruits where repeats are allowed
fruits = ["apple", "banana", "mango", "orange"]
print("choices(fruits, k=3) =", random.choices(fruits, k=3))

# sample(seq, k=n): Pick n random items (without replacement)
# Example: picking 2 cards from a deck (no repeats)
cards = ["A", "K", "Q", "J", "10"]
print("sample(cards, k=2) =", random.sample(cards, k=2))


print("\n------ Shuffling ------")

# shuffle(seq): Mix the order of a list
# Example: shuffling cards before a game
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("shuffled numbers =", numbers)


print("\n------ Random distributions (used in math/statistics) ------")

# betavariate(alpha, beta): Random number between 0 and 1, shaped by alpha & beta
print("betavariate(2, 5) =", random.betavariate(2, 5))

# expovariate(lambd): Random number, average waiting time
# Example: simulating wait time (like time before a bus comes)
print("expovariate(1) =", random.expovariate(1))

# gammavariate(alpha, beta): Used in statistics
print("gammavariate(2, 3) =", random.gammavariate(2, 3))

# gauss(mu, sigma): Random number from normal distribution
# Example: student test scores (mean=50, std dev=10)
print("gauss(50, 10) =", random.gauss(50, 10))

# triangular(low, high, mode): Random number in range with most likely value
# Example: time to finish homework (between 1–3 hrs, usually 2 hrs)
print("triangular(1, 3, 2) =", random.triangular(1, 3, 2))

# vonmisesvariate(mu, kappa): Random angle in radians
print("vonmisesvariate(0, 1) =", random.vonmisesvariate(0, 1))

# paretovariate(alpha): Random number from Pareto distribution
print("paretovariate(3) =", random.paretovariate(3))

# weibullvariate(alpha, beta): Used in reliability/lifetime modeling
print("weibullvariate(1, 1.5) =", random.weibullvariate(1, 1.5))