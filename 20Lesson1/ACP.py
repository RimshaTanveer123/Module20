def square_filter(start, end):
    squares = []

    # make squares list using append
    for n in range(start, end+1):
        squares.append(n * n)

    print("Squares:", squares)

    print("Even Squares:", end=" ")
    for sq in squares:
        if sq % 2 == 0:
            print(sq, end=" ")

    print("\nOdd Squares:", end=" ")
    for sq in squares:
        if sq % 2 != 0:
            print(sq, end=" ")


# Example
square_filter(1, 10)

