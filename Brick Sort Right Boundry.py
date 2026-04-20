M1 = [97, 21, 63, 82, 81, 9, 11]
M2 = ['Tom', 'Damen', 'alice', 'Alice', 'alice', 'Jack', 'Mike', 'Ken']

# odd even sort ascending order
arrayA = [55, 69, 0, 52, 57, 5, 1, 39, 60, 53, 16, 88, 44, 38, 81, 67, 68, 96, 5, 56]
#student_id_norm: 10695381
#seed: 2058629366
#A_checksum: ad2b0de5
arrayB = [72, 63, 99, 81, 10, 15, 39, 15, 94, 95, 10, 99, 72, 94, 39, 69, 95, 63, 69, 81]
#B_checksum: dfb0cc37


def get_last_swapped(odd_swapped=None, even_swapped=None):
    if odd_swapped is None and even_swapped is None:
        return None
    elif odd_swapped is None:
        return even_swapped[1]
    elif even_swapped is None:
        return odd_swapped[1]
    else:
        return max(odd_swapped[1], even_swapped[1])


def brick_sort_int(arr, last_swapped=None):
    is_sorted = False

    while not is_sorted:
        odd_swapped = None
        even_swapped = None
        is_sorted = True

        if last_swapped is None:
            end_limit = len(arr) - 1
        else:
            # include the boundary pair at the edge of the affected region
            end_limit = min(len(arr) - 1, last_swapped)

        # Odd pass
        for odd in range(1, end_limit, 2):
            if arr[odd] > arr[odd + 1]:
                arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                is_sorted = False
                odd_swapped = [odd, odd + 1]

        # Even pass
        for even in range(0, end_limit, 2):
            if arr[even] > arr[even + 1]:
                arr[even], arr[even + 1] = arr[even + 1], arr[even]
                is_sorted = False
                even_swapped = [even, even + 1]

        last_swapped = get_last_swapped(odd_swapped, even_swapped)

    return arr


def brick_sort_names(arr, last_swapped=None):
    is_sorted = False

    while not is_sorted:
        odd_swapped = None
        even_swapped = None
        is_sorted = True

        if last_swapped is None:
            end_limit = len(arr) - 1
        else:
            end_limit = min(len(arr) - 1, last_swapped)

        # Odd pass
        for odd in range(1, end_limit, 2):
            if arr[odd].lower() > arr[odd + 1].lower():
                arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                is_sorted = False
                odd_swapped = [odd, odd + 1]

        # Even pass
        for even in range(0, end_limit, 2):
            if arr[even].lower() > arr[even + 1].lower():
                arr[even], arr[even + 1] = arr[even + 1], arr[even]
                is_sorted = False
                even_swapped = [even, even + 1]

        last_swapped = get_last_swapped(odd_swapped, even_swapped)

    return arr


def main():
    print("Task 1.2 - Improved Odd-Even Sort with Obs 1\n")

    print("M1 before:", M1)
    print("M1 after: ", brick_sort_int(M1.copy()))
    print()

    print("M2 before:", M2)
    print("M2 after: ", brick_sort_names(M2.copy()))
    print()

    print("arrayA before:", arrayA)
    print("arrayA after: ", brick_sort_int(arrayA.copy()))
    print()

    print("arrayB before:", arrayB)
    print("arrayB after: ", brick_sort_int(arrayB.copy()))


main()
