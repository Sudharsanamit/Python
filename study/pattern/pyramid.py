# Function to print full pyramid pattern
def full_pyramid(n):
    for i in range(1, n + 1):
        # Print leading spaces
        for j in range(n - i):
            print(" ", end="")

        # Print asterisks for the current row
        for k in range(1, 2 * i):
            print("*", end="")
        print()

full_pyramid(5)

n = 5  # number of rows

for i in range(n):
    # Print spaces first
    for j in range(n - i - 1):
        print(" ", end="")

    # Then print stars with a space after each
    for k in range(i + 1):
        print("*", end=" ")

    print()  # new line after each row
