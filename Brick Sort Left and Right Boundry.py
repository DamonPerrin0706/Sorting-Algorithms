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


def get_first_swapped(odd_swapped=None, even_swapped=None):
    if odd_swapped is None and even_swapped is None:
        return None
    elif odd_swapped is None:
        return even_swapped[0]
    elif even_swapped is None:
        return odd_swapped[0]
    else:
        return min(odd_swapped[0], even_swapped[0])


def brick_sort_int(arr, last_swapped=None, first_swapped=None):
    is_sorted = False

    while not is_sorted:
        odd_swapped = None
        even_swapped = None
        odd_swapped_first = None
        even_swapped_first = None
        is_sorted = True

        if first_swapped is None:
            odd_start = 1
            even_start = 0
        else:
            if first_swapped % 2 == 1:
                odd_start = first_swapped
            else:
                odd_start = first_swapped - 1

            if first_swapped % 2 == 0:
                even_start = first_swapped
            else:
                even_start = first_swapped - 1

            if odd_start < 1:
                odd_start = 1
            if even_start < 0:
                even_start = 0

        if last_swapped is None:
            end_limit = len(arr) - 1
        else:
            # include the right boundary pair in the next scan
            end_limit = min(len(arr) - 1, last_swapped + 1)

        # Odd pass
        for odd in range(odd_start, end_limit, 2):
            if arr[odd] > arr[odd + 1]:
                arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                is_sorted = False
                odd_swapped = [odd, odd + 1]
                if odd_swapped_first is None:
                    odd_swapped_first = [odd, odd + 1]

        # Even pass
        for even in range(even_start, end_limit, 2):
            if arr[even] > arr[even + 1]:
                arr[even], arr[even + 1] = arr[even + 1], arr[even]
                is_sorted = False
                even_swapped = [even, even + 1]
                if even_swapped_first is None:
                    even_swapped_first = [even, even + 1]

        last_swapped = get_last_swapped(odd_swapped, even_swapped)
        first_swapped = get_first_swapped(odd_swapped_first, even_swapped_first)

    return arr


def brick_sort_names(arr, last_swapped=None, first_swapped=None):
    is_sorted = False

    while not is_sorted:
        odd_swapped = None
        even_swapped = None
        odd_swapped_first = None
        even_swapped_first = None
        is_sorted = True

        if first_swapped is None:
            odd_start = 1
            even_start = 0
        else:
            if first_swapped % 2 == 1:
                odd_start = first_swapped
            else:
                odd_start = first_swapped - 1

            if first_swapped % 2 == 0:
                even_start = first_swapped
            else:
                even_start = first_swapped - 1

            if odd_start < 1:
                odd_start = 1
            if even_start < 0:
                even_start = 0

        if last_swapped is None:
            end_limit = len(arr) - 1
        else:
            end_limit = min(len(arr) - 1, last_swapped + 1)

        # Odd pass
        for odd in range(odd_start, end_limit, 2):
            if arr[odd].lower() > arr[odd + 1].lower():
                arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                is_sorted = False
                odd_swapped = [odd, odd + 1]
                if odd_swapped_first is None:
                    odd_swapped_first = [odd, odd + 1]

        # Even pass
        for even in range(even_start, end_limit, 2):
            if arr[even].lower() > arr[even + 1].lower():
                arr[even], arr[even + 1] = arr[even + 1], arr[even]
                is_sorted = False
                even_swapped = [even, even + 1]
                if even_swapped_first is None:
                    even_swapped_first = [even, even + 1]

        last_swapped = get_last_swapped(odd_swapped, even_swapped)
        first_swapped = get_first_swapped(odd_swapped_first, even_swapped_first)

    return arr


def main():
    print("Task 1.2 - Improved Odd-Even Sort with Obs 1 and Obs 2\n")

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
