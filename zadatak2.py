def fibonacci_recursive(n):
    if n < 2:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_sequence_recursive(n):
    return [fibonacci_recursive(i) for i in range(n)] if n > 0 else []

def fibonacci_sequence_iterative(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]

    fibo_sequence = [0, 1]
    fibo_sequence.extend(
        fibo_sequence[i - 1] + fibo_sequence[i - 2]
        for i in range(2, n)
    )
    return fibo_sequence


def zadatak2():
    n = int(input("How many elements of Fibonacci sequence to calculate: "))
    if n < 0:
        raise ValueError("Please enter a non-negative integer.")

    print("Recursive:")
    recursive_result = fibonacci_sequence_recursive(n)
    print(f"First {n} numbers: {recursive_result}")

    print("\nIterative:")
    iterative_result = fibonacci_sequence_iterative(n)
    print(f"First {n} numbers: {iterative_result}")


if __name__ == "__main__":
    zadatak2()
