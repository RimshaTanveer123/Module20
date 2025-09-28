# Test dictionary
test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

# Print dictionary
print("Test Dictionary:", test_dict)

# Take input from user
key = input("Enter the word you want to check frequency for: ")

# Check frequency
if key in test_dict:
    print(f"The frequency of '{key}' is:", test_dict[key])
else:
    print(f"'{key}' is not present in the dictionary.")
