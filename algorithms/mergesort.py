def merge_sort(array: list) -> list:
    if len(array) <= 1:
        return array

    middle = len(array) // 2

    left_half = merge_sort(array[:middle])
    right_half = merge_sort(array[middle:])

    return merge(left_half, right_half)


def merge(left, right):
    new_array = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            new_array.append(left[i])
            i += 1

        else:
            new_array.append(right[j])
            j += 1

    new_array.extend(left[i:])
    new_array.extend(right[j:])

    return new_array


unsorted_array = [5, 10, 7, 2, 8, 0]
print(merge_sort(unsorted_array))
