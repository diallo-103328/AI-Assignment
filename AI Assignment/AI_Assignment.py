# Find the square root without built-in math functions

def square_root(number):
    if number < 0:
        return "Invalid input"

    if number == 0:
        return 0

    low = 0
    high = max(1, number)

    while high - low > 0.000001:
        mid = (low + high) / 2

        if mid * mid < number:
            low = mid
        else:
            high = mid

    return (low + high) / 2


number = float(input("Enter a number: "))
result = square_root(number)

print("Square root:", result)
