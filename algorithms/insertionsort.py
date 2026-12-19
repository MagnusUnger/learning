numbers_unsorted = [2, 7, 9, 5, 3, 1, 6, 8]


def insertion_sort(numbers: list) -> list:
    for i in range(1, len(numbers)):
        to_be_inserted_numba = numbers[i]
        j = i - 1

        while j >= 0 and numbers[j] > to_be_inserted_numba:
            numbers[j + 1] = numbers[j]
            j -= 1

        numbers[j + 1] = to_be_inserted_numba

    return numbers

