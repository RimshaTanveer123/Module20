# Function to calculate product of tuple elements
def product_of_tuple(tup):
    product = 1
    for num in tup:
        product *= num
    return product

# Given tuples
tup1 = (4, 3, 2, 2, -1, 18)
tup2 = (2, 4, 8, 8, 3, 2, 9)

# Printing results
print("Product of tup1:", product_of_tuple(tup1))
print("Product of tup2:", product_of_tuple(tup2))
