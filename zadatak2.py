def fibonacci_recursive(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_iterative(n):
    fibo_sequence = [0, 1]
    for i in range(2, n):
        fibo_sequence.append(fibo_sequence[i - 1] + fibo_sequence[i - 2])
    return fibo_sequence


def zadatak2():
    n = int(input("How many elements of Fibonacci sequence to calculate: "))
    if n < 0:
        raise ValueError("Please enter a positive integer.")

    print("Recursive Fibonacci:")
    for i in range(n):
        print(f"F({i}) = {fibonacci_recursive(i)}")

    print("\nIterative Fibonacci:")
    print(fibonacci_iterative(n))

if __name__ == "__main__":
    zadatak2()