# 1. Take a number from the user and create lists of odd numbers
num = int(input("Enter a number: "))

# list of odd numbers under input value
odd_numbers = [i for i in range(1, num) if i % 2 != 0]

# list of even numbers under input value
even_numbers = [i for i in range(1, num) if i % 2 == 0]

print("Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)


# 2. Create a list of fruits and capitalize the first letter of each
fruits = ["apple", "banana", "cherry", "mango", "grapes"]

# capitalize first letter of each element
updated_fruits = [fruit.capitalize() for fruit in fruits]

print("Updated fruits list:", updated_fruits)
