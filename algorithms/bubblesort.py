# Simple bublee-sort
def bublee_sort(array: list) -> list:
    for i in range(len(array)):
        was_swapped = False

        for j in range(len(array) - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                was_swapped = True

        # array is sorted when False
        if was_swapped is False:
            break

    return array
