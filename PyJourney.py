
# Quick examples of random.sample() function.
import random

# Example 1: Generate random list using random.sample()
marks = [90,89,78,98,99]
print("List:", marks)
random_list = random.sample(marks, k=3)

# Example 2: Generate specified list of characters from string
# Initialize the string
string1 = "sparkby"
print("String:", string1)
random_list = random.sample(string1, k=3)

# Example 3: Pass counts param and generate specified length of sample
countries = ["USA", "UK", "China"]
random_list = random.sample(countries, counts=[10,20,15],k=12)

# Example 4: Pass Length of Sample Greater than Actual Sample
countries = ["USA", "UK", "China"]
print(random.sample(countries, counts=[10,20,15],k=50))
