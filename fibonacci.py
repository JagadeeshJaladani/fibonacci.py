def generate_fibonacci(n):
    if n <= 0:
        return "Please enter a positive integer."

    fibonacci_series = []
    a, b = 0, 1

    for _ in range(n):
        fibonacci_series.append(a)
        a, b = b, a + b

    return fibonacci_series


def main():
    try:
        terms = int(input("Enter the number of terms: "))
        result = generate_fibonacci(terms)

        if isinstance(result, list):
            print("Fibonacci Series:")
            print(result)
        else:
            print(result)

    except ValueError:
        print("Invalid input! Please enter a valid integer.")


if __name__ == "__main__":
    main()
