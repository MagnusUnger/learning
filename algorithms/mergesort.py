def mergee_sort(array: list) -> list:
    if len(array) <= 1:
        return array

    middle = len(array) // 2

    left_half = mergee_sort(array[:middle])
    right_half = mergee_sort(array[middle:])

    return merge(left_half, right_half)


def merge(left, right):
    sorted = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted.append(left[i])
            i += 1

        else:
            sorted.append(right[j])
            j += 1

    sorted.extend(left[i:])
    sorted.extend(right[j:])

    return sorted
