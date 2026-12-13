"""Run several NumPy random number experiments."""
import numpy as np
# A fixed seed makes the experiment repeatable.
np.random.seed(42)
dice = np.random.randint(1, 7, size=100)
counts = np.bincount(dice)[1:]
print("Counts:", counts)
print("Most frequent face:", counts.argmax() + 1)
print("Mean:", dice.mean())

random_values = np.random.random((4, 4)).round(2)
minimum = random_values.min()
maximum = random_values.max()
normalised = (random_values - minimum) / (maximum - minimum)
print("Random 4x4:")
print(random_values)
print("Min-max normalised:")
print(normalised)

names = ['Asha','Ravi','Meena','Kiran','Divya']
winners = np.random.choice(names, size=3, replace=False)
print("Winners:", winners)
