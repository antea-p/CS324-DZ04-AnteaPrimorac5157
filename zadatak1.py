import random
from collections import Counter


def generate_array(ime: str, br_indeks: int) -> list:
    array_size = br_indeks
    is_name_length_even = len(ime) % 2 == 0

    array = []

    if is_name_length_even: # Alternativno rješenje: https://stackoverflow.com/a/37119784
        for i in range(array_size):
            array.append(random.randint(0, br_indeks))

    else:
        first_two_digits = br_indeks // 100
        last_two_digits = br_indeks % 100
        for i in range(array_size):
            array.append(random.uniform(-first_two_digits, last_two_digits))

    return array

def manually_sort(array: list) -> list:
    n = len(array)
    for i in range(n):
        for j in range(i + 1, n):
            if array[i] > array[j]:
                temp = array[i]
                array[i] = array[j]
                array[j] = temp
    return array

def main():
    name = input("Enter student's name: ")
    if not name.replace(" ", "").isalpha():
        raise ValueError("Name should only contain letters and spaces!")
    student_id = int(input("Enter student's index: "))

    if not (1000 <= student_id <= 9999):
        raise ValueError("Index must have 4 digits.")

    sorted_array = manually_sort(generate_array(name, student_id))
    print("Sorted array:", sorted_array)

if __name__ == "__main__":
    main()